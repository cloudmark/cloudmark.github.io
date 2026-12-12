#!/usr/bin/env python3
"""Make the offline edition behind each post's "Download PDF" button: a typeset chapter, designed in scripts/pdf/.

GitHub does this on every push (.github/workflows/publish.yml), so you never have to. To look at one on your own machine:

  python3 scripts/post-pdfs.py Closures             one published post (the last part of its address), into pdf/
  python3 scripts/post-pdfs.py                      every published post which changed since its last PDF
  python3 scripts/post-pdfs.py --drafts             drafts (`published: false`) instead, into pdf/drafts/
  python3 scripts/post-pdfs.py --site _site --live  what GitHub runs: use this built site, and put the PDFs inside it

--live takes unchanged PDFs from the live site instead of printing them again. The site publishes pdf/made.json, which says
what each PDF was made from, so nothing has to be kept anywhere else and nothing expires.

pdf/ is ignored by git. Needs Chrome and PyMuPDF (pip install pymupdf), and bundler unless you give --site.
"""
import argparse, contextlib, functools, hashlib, http.server, json, os, re, shutil, subprocess, tempfile, threading, urllib.request
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parent.parent
CHROME = os.environ.get("CHROME") or shutil.which("google-chrome") or "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PICTURE = re.compile(r"/images/[^\"'<>\s)]+\.(?:jpe?g|png|gif)")
FACES = ("SourceSerif", "AlbertSans")
FALLBACKS = ("Georgia", "Times", "Iowan")
# The text in static cuts, which a PDF can embed as real fonts (variable ones become bare outlines, heavier on some
# e-readers); the variable Newsreader stays for the titles, where its display cut matters.
FONTS = "".join(f'<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/{f}.css">' for f in (
    "source-serif-4@5/400", "source-serif-4@5/400-italic", "source-serif-4@5/600", "source-serif-4@5/600-italic",
    "albert-sans@5/400", "albert-sans@5/400-italic", "albert-sans@5/500", "albert-sans@5/600")) + (
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,500..700&family=Instrument+Serif:ital@1&display=block">')
SITE = "https://cloudmark.me"
BOOK = ROOT / "scripts/pdf"


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def posts(drafts):
    """The address of every post, as Jekyll makes it from the file name."""
    for path in sorted((ROOT / "_posts").glob("*.md")):
        front = path.read_text(encoding="utf-8").split("---", 2)[1]
        if bool(re.search(r"^published:\s*false\b", front, re.M)) == drafts:
            yield re.sub(r"\s+", "-", re.sub(r"^\d+-\d+-\d+-", "", path.stem))


def fingerprint(html, site):
    """Changes when the PDF would: the post itself, its pictures, the design, or this script."""
    body = html[html.index('<div class="cover-art"' if '<div class="cover-art"' in html else '<header class="a-head"'):html.index('<aside class="editor-note"')]
    body = re.sub(r'<(a|button) class="pdf-btn".*?</\1>|<nav class="next".*?</nav>', "", body, flags=re.S)
    body = re.sub(r"\?v=\d+", "", body)         # the build time on script links
    h = hashlib.sha256(body.encode())
    for picture in sorted(set(PICTURE.findall(body))):
        for p in (site / picture[1:], site / "images/print" / Path(picture).relative_to("/images")):
            if p.exists():
                h.update(p.read_bytes())
    for f in (BOOK / "book.css", BOOK / "book.js", ROOT / "_includes/meta.html", Path(__file__)):
        h.update(f.read_bytes())
    return h.hexdigest()[:16]


def edition(html, name, site, pages):
    """The built page plus the book design. Pictures with a print version (images/print/) use that instead."""
    def sharper(m):
        big = Path("images/print") / Path(m[0]).relative_to("/images")
        return f"/{big}" if (Path(site) / big).exists() else m[0]
    html = PICTURE.sub(sharper, html)
    html = re.sub(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2[^>]*>', FONTS, html)
    cover = re.search(r'<div class="cover-art"><img src="([^"]+)"', html)
    date = re.search(r'<time class="by"[^>]*>([^<]+)', html)[1]
    title = re.search(r'<h1 class="pt">(.*?)</h1>', html, re.S)[1].strip()
    running = re.sub(r"<[^>]+>", "", title).replace("&amp;", "&").replace("\\", "").replace('"', "\\22 ")
    book = json.dumps({"url": f"{SITE}/{name}/", "date": date, "cover": cover and cover[1], "pages": pages})
    head = (f'<script>window.BOOK = {book};\n{(BOOK / "book.js").read_text(encoding="utf-8")}</script>\n'
            f'<style>{(BOOK / "book.css").read_text(encoding="utf-8").replace("var(--running)", json.dumps(running, ensure_ascii=False))}</style>')
    return html.replace("</head>", head + "</head>", 1)


def live(path):
    """A file from the live site, or None."""
    try:
        with urllib.request.urlopen(f"{SITE}/pdf/{path}", timeout=60) as r:
            return r.read()
    except OSError:
        return None


def chrome_print(url, out):
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer", "--generate-pdf-document-outline",
                        f"--user-data-dir={profile}", "--virtual-time-budget=60000",
                        "--host-resolver-rules=MAP *.google-analytics.com 127.0.0.1, MAP *.googletagmanager.com 127.0.0.1",
                        f"--print-to-pdf={out}", url], check=True, capture_output=True, timeout=180)
    return fitz.open(out)


def make(name, site, port, out):
    page = Path(site) / name / "book.html"
    html = (Path(site) / name / "index.html").read_text(encoding="utf-8")
    url, pages = f"http://localhost:{port}/{name}/book.html", []
    ids = re.findall(r'<h2 id="', html[html.index('<div class="prose"'):])
    with tempfile.TemporaryDirectory() as tmp:
        for turn in (1, 2):                    # the second printing knows the page numbers for the contents
            page.write_text(edition(html, name, site, pages), encoding="utf-8")
            for attempt in range(3):           # the fonts come over the network; never publish a half-made page
                doc = chrome_print(url, Path(tmp) / f"{turn}-{attempt}.pdf")
                used = {f[3].replace(" ", "") for p in doc for f in p.get_fonts()}
                title = doc.metadata["title"] or ""
                missing = [] if title.endswith(" [finished]") else ["page not finished"]
                missing += [f for f in FACES if not any(f in u for u in used)] + [f"{f} used" for f in FALLBACKS if any(f in u for u in used)]
                if not missing:
                    break
            else:
                raise RuntimeError(f"{name}: not good enough to publish: {missing}")
            found = [p for level, text, p in doc.get_toc() if re.match(r"\d+\s*\S", text) and level == 2]
            if len(ids) < 4 or found[:len(ids)] == pages:
                break
            pages = found[:len(ids)]
        doc.set_toc([[level, re.sub(r"^(\d+)(?=\D)", r"\1  ", text) if level == 2 else text, p] for level, text, p in doc.get_toc()])
        doc.set_metadata({**doc.metadata, "title": title.removesuffix(" [finished]"), "author": "Mark Galea", "subject": f"{SITE}/{name}/"})
        out.parent.mkdir(parents=True, exist_ok=True)
        doc.save(out, garbage=4, deflate=True)
        return len(doc)


@contextlib.contextmanager
def built_site(given, drafts):
    if given:
        yield Path(given).resolve()
        return
    with tempfile.TemporaryDirectory() as site:
        subprocess.run(["bundle", "exec", "jekyll", "build", "--quiet", "--destination", site]
                       + (["--unpublished", "--future"] if drafts else []), cwd=ROOT, check=True)
        yield Path(site)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("posts", nargs="*")
    ap.add_argument("--drafts", action="store_true")
    ap.add_argument("--all", action="store_true", help="make them again even if nothing changed")
    ap.add_argument("--site", help="an already built site")
    ap.add_argument("--live", action="store_true", help="take unchanged PDFs from the live site")
    args = ap.parse_args()
    folder = ROOT / ("pdf/drafts" if args.drafts else "pdf")
    record = folder / ".made.json"             # what each PDF was made from
    made = json.loads(record.read_text()) if record.exists() else {}

    online = json.loads((args.live and live("made.json")) or "{}")

    with built_site(args.site, args.drafts) as site:
        # A post dated in the future has no page yet, so it gets no PDF either.
        names = [n for n in posts(args.drafts) if (site / n / "index.html").exists()]
        unknown = set(args.posts) - set(names)
        if unknown:
            ap.error(f"no such {'draft' if args.drafts else 'published post'}: {', '.join(sorted(unknown))}")
        server = http.server.ThreadingHTTPServer(("localhost", 0), functools.partial(Quiet, directory=str(site)))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        for name in args.posts or names:
            out = folder / f"{name}.pdf"
            mark = fingerprint((site / name / "index.html").read_text(encoding="utf-8"), site)
            if not args.all and not out.exists() and online.get(name) == mark and (pdf := live(out.name)):
                folder.mkdir(parents=True, exist_ok=True)
                out.write_bytes(pdf)
                made[name] = mark
                print(f"{name}.pdf: unchanged, from the live site", flush=True)
            if not (out.exists() and made.get(name) == mark) or args.all:
                pages = make(name, site, server.server_address[1], out)
                (site / name / "book.html").unlink()
                made[name] = mark
                record.write_text(json.dumps(made, indent=1, sort_keys=True) + "\n")
                print(f"{name}.pdf: {pages} pages, {out.stat().st_size / 1e6:.1f} MB", flush=True)
            if args.site:
                (site / "pdf").mkdir(exist_ok=True)
                shutil.copy(out, site / "pdf" / out.name)
        if args.site:
            (site / "pdf").mkdir(exist_ok=True)
            (site / "pdf/made.json").write_text(json.dumps(made, indent=1, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
