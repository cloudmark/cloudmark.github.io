# Illustration prompts

Every cover and theme image on the site was generated in Google Gemini from the prompts below. To make a new one, pick a style and a palette, write a one-line scene for the post, and fill in the template. Keep the scene concrete (a big visual metaphor plus a few small figures acting it out) and never ask for text: the template forbids letters, numbers and logos because generators garble them.

## Template

Styles B to G use this, with `{style}`, `{palette}` and `{scene}` filled in:

```text
Generate an image. {style} Palette: {palette}; use only these colours. Landscape 16:9. No text, no letters, no numbers, no logos. Scene: {scene}
```

Style A has its own template, coloured from the post's theme (see *Theme colours*):

```text
Generate an image. Editorial magazine illustration in a hand-made textured style: gouache and coloured-pencil look with visible grain and dry-brush edges, soft flat shapes with no hard outlines, gentle white highlights and a few small sparkles. Bright, clear and confident colour, not washed out: a very limited palette of three or four colours, with a bright clear {bg} background, a saturated {c} as the main colour, plus one or two accents (a warm pink and a sunny yellow). One large central object as a simple visual metaphor, with two to four small people interacting with it, calm, friendly and gently humorous, with lots of empty background around it. No clutter, no gears, no wrenches, no ladders, no confetti. Landscape 16:9. No text, no letters, no numbers, no logos. Scene: {s}
```

## Styles

Rotate them so neighbouring cards on the home page differ. F and G were added from reference images (an abstract swirling print, and a pencil-on-paper handshake scene).

### A · Textured gouache

```text
Editorial magazine illustration in a hand-made textured style: gouache and coloured-pencil look with visible grain and dry-brush edges, soft flat shapes with no hard outlines, gentle white highlights and a few small sparkles. One large central object as a simple visual metaphor, with two to four small people interacting with it, calm and gently humorous, lots of empty background.
```

### B · Ink-line isometric

```text
Editorial magazine illustration in a detailed ink-line style: an isometric bird's-eye view, crisp even black outlines, flat muted fills, subtle film grain, like a busy architectural diorama. Many tiny people at work on a large structure, each doing something small and funny. Muted, dusty colours.
```

### C · Painted storybook

```text
Editorial magazine illustration painted like a storybook: layered gouache with soft atmospheric light and depth, painterly brush texture, rich but gentle colour, a quiet cinematic scene with a clear focal point glowing softly; few or no people, objects with a little personality.
```

### D · Bold flat graphic

```text
Editorial magazine illustration in a bold flat graphic style: crisp vector shapes, large solid colour fields, oversized stylised hands and simple geometric objects, a little halftone texture, playful and confident, like a modern poster.
```

### E · Retro risograph

```text
Editorial magazine illustration in a retro risograph print style: two or three overlapping spot inks with visible misregistration, halftone dots and grainy paper texture, simple stylised figures and objects, mid-century charm.
```

### F · Swirling screen print

```text
Editorial magazine illustration in an abstract maximalist screen-print style: big swirling ribbon shapes and sweeping brush-like curls, flat overlapping translucent colour layers that darken where they cross, crisp geometric triangles and circles, dry-brush grain and speckle texture, energetic diagonal movement that fills the whole frame. The scene's objects are abstracted into bold simple shapes riding the swirls; people, if any, are tiny.
```

### G · Coloured pencil on cream paper

```text
Editorial magazine illustration hand-drawn in coloured pencil and crayon on warm cream textured paper: thin red-brown ink outlines, flat muted fills with visible pencil grain, characterful people with simple rounded features, rosy cheeks and patterned clothes, bold jagged zigzag shapes in the background with little dash marks, and soft grey shadow silhouettes of figures behind them. Warm, gentle and human.
```

## Palettes

Referenced by number in the image list (`B4` means style B with palette 4).

| # | Palette |
|---|---|
| 0 | sky blue background with bubblegum pink, cobalt blue and a sunflower yellow accent |
| 1 | dusty mauve and slate teal with a marigold orange highlight |
| 2 | deep navy background with coral and cream |
| 3 | mustard yellow background with plum and mint green |
| 4 | forest green with peach and ivory |
| 5 | lavender background with tomato red and butter yellow |
| 6 | midnight teal with pearl white and soft rose |
| 7 | burnt orange with slate blue and sand |
| 8 | pale pink background with emerald green and black |
| 9 | cream background with fire-engine red and royal blue |
| 10 | cyan blue, mustard and olive yellow, emerald green, tangerine orange, cream white and a near-black |
| 11 | brick red, ochre and mustard, sage khaki, aubergine brown and cream paper |

## Theme colours (style A only)

| Theme | Background | Main colour |
|---|---|---|
| events | aqua | teal #1f9e8e |
| actors | apricot | orange #f07f1f |
| fp | lavender | violet #6c5ce7 |
| infra | sky blue | cobalt blue #3c84d6 |
| ml | fresh mint green | olive green #6f9a2c |
| web | soft coral pink | coral red #e4475a |

## Making and filing an image

1. In Gemini, send the filled-in prompt and download the full-size image. Or call the model through Vertex AI with your `gcloud` login (Gemini returns 1376x768 for 16:9):
   `POST https://aiplatform.googleapis.com/v1/projects/memy-staging/locations/global/publishers/google/models/gemini-nano-banana-2.1:generateContent` with `{"contents":[{"role":"user","parts":[{"text":"<prompt>"}]}],"generationConfig":{"responseModalities":["IMAGE"],"imageConfig":{"aspectRatio":"16:9"}}}` and `Authorization: Bearer $(gcloud auth print-access-token)`; the image is base64 in `candidates[0].content.parts[].inlineData.data`.
2. Resize to 1800px wide and save as JPEG (quality about 82) in `images/covers/`, named after the post file, lower-case, spaces as hyphens: `2016-8-20-decision-trees.jpg`. Theme images are `theme-<key>.jpg`.
   `sips -Z 1800 -s format jpeg -s formatOptions 82 in.jpeg --out images/covers/<name>.jpg`
3. In the post's front matter add `cover: /images/covers/<name>.jpg` and a `cover_alt:` describing the picture. Theme images go in `_data/themes.yml` as `cover:`.
4. Make the 300 dpi version which the PDFs use: `swift scripts/print-covers.swift`.

## Every image

Style column: style letter plus palette number (A has no palette number; it uses the theme colours).

| Image | Theme | Style | Scene |
|---|---|---|---|
| `2016-1-2-closures.jpg` | fp | A | two giant hands arranging a recursive gallery of square picture frames, each frame holding a smaller copy of the same little waving figure, nested inside one another; small people rearranging the frames |
| `2016-1-5-higher-order-functions.jpg` | fp | B1 | a giant hand feeding a small machine into a bigger machine, which then stamps out shapes on a conveyor; machines that take machines as parts, small figures operating levers |
| `2016-1-16-higher-order-functions-on-arrays.jpg` | fp | C6 | a street of small colourful houses on a conveyor belt; one figure sifts some houses through a giant sieve, another repaints each house as it passes, and a third gathers them all into one big house |
| `2016-1-30-hubot.jpg` | web | D3 | a friendly round robot sitting inside a huge chat speech bubble, passing paper messages between a group of people and a giant filing cabinet full of code scrolls |
| `2016-2-14-modules.jpg` | web | E9 | three small builders each building a little house from a different material (straw bundles, wooden planks, bricks), while one giant universal crane lifts and connects all three houses together |
| `2016-3-6-kubernetes.jpg` | infra | C2 | a big ship's helm steering a fleet of stacked shipping containers across a stylised sea; small figures repack a crate on deck and launch it in a loop |
| `2016-3-26-language-detection.jpg` | ml | G11 | a giant hand holding a magnifying glass over a sentence made of coloured beads strung on a thread; small figures sort the beads into jars with different patterned lids |
| `2016-4-09-language-detection-implemenation.jpg` | ml | G11 | small figures pouring beads from piles of open books into tall stacks of patterned jars, then another figure weighing a single bead necklace on a giant balance scale against the jars |
| `2016-5-14-angular-digests.jpg` | web | C4 | a crowded looping conveyor of identical cards whirling round and round like a carousel, with a small figure holding a giant stopwatch pulling a lever to slow it down (palette written as "a pale ivory background lit by soft daylight, with forest green and peach … Bright and airy, not dark", since C otherwise paints it dark) |
| `2016-6-5-json-mapping.jpg` | web | E8 | loose floating curly-brace shaped clouds of data being poured by giant hands into neat moulds, which turn out tidy little statues of different shapes |
| `2016-8-20-decision-trees.jpg` | ml | A | a giant tree whose branches split at little signposts showing weather symbols (sun, cloud, wind, rain drop); at the end of the branches hang tennis rackets and tennis balls, small figures climbing the tree |
| `2016-10-19-functions-as-data.jpg` | fp | F3 | a giant hand swinging a glowing lasso; small figures step inside the loop and light up, others stand outside it; the lasso itself is the only container |
| `2016-12-11-crawl-in-akka.jpg` | actors | C7 | a swarm of small identical workers each carrying a single envelope, climbing across a giant spider web of strings that links many little floating pages, delivering them to a central desk |
| `2017-04-04-multilingual-routing.jpg` | web | D0 | a playful city crossroads where signposts rotate and rearrange themselves as figures speaking with different coloured speech bubbles walk through |
| `2017-06-24-fsm.jpg` | actors | F7 | a small figure walking through a row of distinct coloured rooms connected by one-way doors, each door with a mailbox; a single glowing letter being delivered once |
| `2017-12-13-acf-fields.jpg` | web | B8 | small figures feeding piles of form cards into a fast pneumatic tube system that shoots neat bundles out the other side, beside an old heavy cabinet being dismantled |
| `2018-03-05-lambda-calculus.jpg` | fp | B9 | small figures building a tall tower and a bridge entirely out of identical small arch-shaped blocks, the tower spiralling up into the sky and repeating itself |
| `2019-02-03-computational-context.jpg` | fp | C2 | a tightrope walker crossing between two cliffs, balancing a long pole with a different little box world hanging from each end: a small cloud, an empty box, a stack of cards |
| `2019-04-19-google-cloud-event.jpg` | infra | D5 | a speaker on a small stage in front of an audience, while behind them giant cranes lift stacked containers up into a big soft cloud |
| `2019-05-18-a-journey-to-zio.jpg` | fp | E8 | a sleek fast train made of clean modular carriages racing through a busy warehouse of parcels, small figures loading orders in perfect order |
| `2019-06-28-node-management-in-gke.jpg` | infra | A | a greenhouse of server racks growing like plants, tended by small gardeners; one plant wilts and a gentle robotic arm replants a fresh one by itself |
| `2021-9-6-functional-programming-to-the-max.jpg` | fp | B4 | a tangled messy workshop on the left gradually turning into a tidy modular workshop on the right, as small figures carry pieces across one step at a time |
| `2024-6-14-cats-actors.jpg` | actors | C7 | a giant circuit board landscape where every logic gate is a little house with a figure inside, passing glowing signals out of the windows along the copper roads |
| `2024-6-27-cats-actors-in-the-wild.jpg` | actors | D0 | two figures in two small wallet-shaped houses exchanging glowing coins through mail slots, letters and coins flying between them |
| `2026-4-3-cats-actors-native-and-js.jpg` | actors | G9 | one small figure carrying the same suitcase stepping through three different doorways: a big engine room, a tiny compact capsule, and a frame shaped like a browser window |
| `2026-9-1-cats-actors-controlling-time.jpg` | actors | E4 | a figure holding the hands of a giant clock still, while sand timers and alarm clocks around them freeze in mid-air |
| `2026-10-13-eventstore-introducing.jpg` | events | F10 | one long ordered ribbon of tickets flowing out of a single typewriter operated by one writer, while many small figures read along the ribbon from both sides |
| `2026-11-10-eventstore-reading.jpg` | events | C2 | a long ribbon of tickets that splits into several parallel lanes; some figures pull tickets towards them with ropes, while a fountain pushes tickets out to others |
| `2026-11-18-eventstore-projections-and-production.jpg` | events | D5 | small figures folding a long ribbon of tickets into a neat little building, which then glows lit up inside a busy city at night |
| `2026-11-27-the-detector-was-not-impressed.jpg` | ml | G1 | a stern oversized inspector with a giant magnifying glass examining a page held up by a nervous small figure, a rubber stamp in the inspector's other hand |
| `2026-11-27-i-did-not-write-this-post.jpg` | ml | A | a person relaxing in an armchair while a paper cut-out double of them types on a typewriter that is fed by stacks of their old letters |
| `2026-11-27-80000-words-of-me.jpg` | ml | F10 | a long ribbon of pages pouring from a person's hands into a small glowing machine, which grows a sprout shaped like the person's own silhouette |
| `2026-12-06-how-sure-are-we.jpg` | ml | C7 | a person reaching into a huge glass jar full of round marbles, pulling out a handful, while behind them a long ruler-like bar shows a highlighted band; another small figure sits on the bar holding one marble to the light |
| `theme-events.jpg` | events | D0 | an endless ordered ribbon of tickets winding through a landscape like a river, with small figures reading, folding and carrying pieces of it |
| `theme-actors.jpg` | actors | E3 | a busy little town of mailboxes and houses where small figures send letters to each other, each figure inside its own house with its own mailbox |
| `theme-fp.jpg` | fp | D0 | small figures building with clean geometric blocks and arches that snap together perfectly into bigger shapes, inside a giant pair of hands |
| `theme-infra.jpg` | infra | B9 | a harbour of stacked shipping containers lifted by cranes into soft clouds, small figures directing the cranes |
| `theme-ml.jpg` | ml | C2 | a giant hand holding a small glowing model like a lantern, surrounded by little figures feeding it beads of data and measuring it with rulers |
| `theme-web.jpg` | web | D5 | giant browser-window shaped frames floating like kites, connected by strings, with small figures building and painting them |
| `skill-or-state-machine.jpg` | ml | E8 | two big hands: one holds an open hand-written recipe notebook that a small person strolls across freely; the other lays a neat loop of stepping stones that a second small person follows towards a small glowing model on a pedestal |
