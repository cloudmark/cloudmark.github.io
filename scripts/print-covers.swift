// Makes the 300 dpi version of every post cover, for the PDFs: images/covers/x.jpg -> images/print/covers/x.jpg
//
//   swift scripts/print-covers.swift
//
// Skips covers which have an up-to-date one. The web page keeps using the small file. Uses Apple's on-device upscaling
// model (macOS 26 or later, Apple silicon), which macOS fetches the first time.
import CoreImage
import Foundation
import VideoToolbox

let drawn = 1376.0    // the width the covers were generated at; the file was enlarged to 1800 afterwards
let paper = 2480.0    // A4 is 210mm wide: 2480 pixels at 300 dpi
let web = URL(fileURLWithPath: "images/covers"), out = URL(fileURLWithPath: "images/print/covers")
let files = FileManager.default, context = CIContext(), sRGB = CGColorSpace(name: CGColorSpace.sRGB)!

func fail(_ why: String) -> Never { print(why); exit(1) }
func changed(_ f: URL) -> Date { (try? files.attributesOfItem(atPath: f.path)[.modificationDate] as? Date) ?? .distantPast }

func resized(_ image: CIImage, width: Double) -> CIImage {
  let scaled = image.clampedToExtent().applyingFilter("CILanczosScaleTransform", parameters: ["inputScale": width / image.extent.width])
  return scaled.cropped(to: CGRect(x: 0, y: 0, width: width, height: (image.extent.height * width / image.extent.width).rounded(.down)))
}

func buffer(_ attributes: [String: Any], _ width: Int, _ height: Int) -> CVPixelBuffer {
  let key = kCVPixelBufferPixelFormatTypeKey as String
  let format = (attributes[key] as? [OSType])?.first ?? (attributes[key] as? OSType) ?? kCVPixelFormatType_64RGBAHalf
  var made: CVPixelBuffer?
  CVPixelBufferCreate(nil, width, height, format, attributes.merging([kCVPixelBufferIOSurfacePropertiesKey as String: [:]]) { $1 } as CFDictionary, &made)
  return made!
}

func upscaled(_ image: CIImage) throws -> CIImage {
  let width = Int(image.extent.width), height = Int(image.extent.height)
  guard let setup = VTSuperResolutionScalerConfiguration(frameWidth: width, frameHeight: height, scaleFactor: 4, inputType: .image,
    usePrecomputedFlow: false, qualityPrioritization: .normal, revision: .revision1) else { fail("This Mac can't run the upscaling model.") }
  let wait = DispatchSemaphore(value: 0)
  var problem: Error?
  if setup.configurationModelStatus != .ready {
    print("Fetching the model from Apple...")
    setup.downloadConfigurationModel { problem = $0; wait.signal() }
    wait.wait()
    if let problem { throw problem }
  }
  let small = buffer(setup.sourcePixelBufferAttributes as [String: Any], width, height)
  let large = buffer(setup.destinationPixelBufferAttributes as [String: Any], width * 4, height * 4)
  context.render(image, to: small, bounds: image.extent, colorSpace: sRGB)
  let processor = VTFrameProcessor()
  try processor.startSession(configuration: setup)
  let time = CMTime(value: 0, timescale: 30)
  let job = VTSuperResolutionScalerParameters(sourceFrame: VTFrameProcessorFrame(buffer: small, presentationTimeStamp: time)!,
    previousFrame: nil, previousOutputFrame: nil, opticalFlow: nil, submissionMode: .random,
    destinationFrame: VTFrameProcessorFrame(buffer: large, presentationTimeStamp: time)!)!
  processor.process(parameters: job) { _, error in problem = error; wait.signal() }
  wait.wait()
  processor.endSession()
  if let problem { throw problem }
  return CIImage(cvPixelBuffer: large, options: [.colorSpace: sRGB])
}

try files.createDirectory(at: out, withIntermediateDirectories: true)
for cover in try files.contentsOfDirectory(at: web, includingPropertiesForKeys: nil).sorted(by: { $0.path < $1.path })
where cover.pathExtension == "jpg" && !cover.lastPathComponent.hasPrefix("theme-") {
  let target = out.appendingPathComponent(cover.lastPathComponent)
  if changed(target) > changed(cover) { continue }
  guard let image = CIImage(contentsOf: cover) else { fail("Can't read \(cover.path)") }
  let large = resized(try upscaled(resized(image, width: drawn)), width: paper)
  try context.writeJPEGRepresentation(of: large, to: target, colorSpace: sRGB, options: [kCGImageDestinationLossyCompressionQuality as CIImageRepresentationOption: 0.82])
  print(cover.lastPathComponent)
}
