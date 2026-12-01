"""Builds the Air Adventure Skills Stage 3 pack into output/.

Requirements (all already present on the build machine):
  - pandoc (Markdown to HTML and to Word)
  - google-chrome or chromium (HTML to PDF, and SVG to PNG for Word)

Run from this folder:  python3 build.py
Output:  output/<pack>/<name>.pdf and .docx for each Markdown source.
         The table-tent signs are PDF only (see src/pack2/station-signs.html).
"""
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "src")
OUT = os.path.join(HERE, "output")
CHROME = shutil.which("google-chrome") or shutil.which("chromium") or "/usr/bin/google-chrome"

# (source file relative to src/, output pack folder, output base name)
DOCUMENTS = [
    ("pack1/01-programme-overview-and-briefing.md", "pack1", "01-programme-overview-and-briefing"),
    ("pack1/02-equipment-and-printing-checklist.md", "pack1", "02-equipment-and-printing-checklist"),
    ("pack1/03-staffing-and-responsibilities.md", "pack1", "03-staffing-and-responsibilities"),
    ("pack1/04-master-rotation-schedule.md", "pack1", "04-master-rotation-schedule"),
    ("pack1/05-scoreboard.md", "pack1", "05-scoreboard"),
    ("pack1/06-competency-mapping.md", "pack1", "06-competency-mapping"),
    ("pack2/01-station-1-nato-codebreakers.md", "pack2", "station-01-nato-codebreakers"),
    ("pack2/02-station-2-air-traffic-control.md", "pack2", "station-02-air-traffic-control"),
    ("pack2/03-station-3-aircraft-investigators.md", "pack2", "station-03-aircraft-investigators"),
    ("pack2/04-station-4-airport-operations.md", "pack2", "station-04-airport-operations"),
    ("pack2/05-station-5-quiz-answer-sheet.md", "pack2", "station-05-quiz-answer-sheet"),
    ("pack2/06-station-6-flight-challenge.md", "pack2", "station-06-flight-challenge"),
    ("pack2/team-rotation-cards.md", "pack2", "team-rotation-cards"),
    ("pack3/marking-guides.md", "pack3", "marking-guides"),
    ("pack3/quizmaster-booklet.md", "pack3", "quizmaster-booklet"),
    ("pack3/quiz-answer-key.md", "pack3", "quiz-answer-key"),
    ("pack3/flight-scoring-sheet.md", "pack3", "flight-scoring-sheet"),
]

CSS = """
@page { size: A4; margin: 12mm 14mm 12mm 14mm; }
* { box-sizing: border-box; }
body { font-family: Arial, Verdana, sans-serif; font-size: 14pt; line-height: 1.4;
       color: #000; background: #fff; margin: 0; }
h1 { font-size: 24pt; margin: 0 0 6mm 0; }
h2 { font-size: 18pt; margin: 4mm 0 3mm 0; break-before: page; }
h2.first { break-before: auto; }
h3 { font-size: 16pt; margin: 6mm 0 3mm 0; }
p, li { margin: 0 0 3mm 0; }
table { border-collapse: collapse; width: 100%; margin: 3mm 0 5mm 0; font-size: 13pt; }
th, td { border: 1.2px solid #000; padding: 2mm 2mm; text-align: left; vertical-align: top; }
th { background: #e8eef6; }
blockquote { border-left: 3px solid #888; margin: 3mm 0; padding: 1mm 4mm; color: #111; }
hr { border: none; border-top: 1px dashed #888; margin: 6mm 0; }
img { max-width: 100%; height: auto; display: block; margin: 4mm auto; }
code, pre { font-family: "Courier New", monospace; font-size: 12pt; }
"""


def replace_tokens(text, names):
    for key, value in names.items():
        text = text.replace("{{" + key + "}}", value)
    return text


def load_names():
    names = {}
    path = os.path.join(HERE, "config", "patrol-names.txt")
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            names[key.strip()] = value.strip()
    return names


def svg_size(path):
    with open(path, encoding="utf-8") as fh:
        m = re.search(r'viewBox="0 0 (\d+) (\d+)"', fh.read(2000))
    return (int(m.group(1)), int(m.group(2))) if m else (1200, 850)


def to_png(svg_path, workdir):
    """Rasterises an SVG with Chrome so Word can show it."""
    name = os.path.splitext(os.path.basename(svg_path))[0] + ".png"
    png = os.path.join(workdir, name)
    w, h = svg_size(svg_path)
    page = os.path.join(workdir, name + ".html")
    with open(page, "w", encoding="utf-8") as fh:
        fh.write(f"<html><body style='margin:0'><img src='file://{svg_path}' width='{w}' height='{h}'></body></html>")
    subprocess.run([CHROME, "--headless", "--no-sandbox", "--disable-gpu", f"--window-size={w},{h}",
                    f"--screenshot={png}", "file://" + page],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120, check=False)
    return png if os.path.exists(png) else None


def pandoc_html(md_text, base_dir):
    """Markdown to an HTML body fragment. Image paths are made absolute."""
    proc = subprocess.run(["pandoc", "-f", "markdown", "-t", "html5", "--wrap=none"],
                          input=md_text.encode("utf-8"), capture_output=True, check=True)
    body = proc.stdout.decode("utf-8")
    body = re.sub(r'<hr\s*/?>', '', body)  # horizontal rules cause blank pages when they fall at a page end
    body = re.sub(r'<img src="([^"]+)"',
                  lambda m: f'<img src="file://{os.path.normpath(os.path.join(base_dir, m.group(1)))}"',
                  body)
    # the first h2 needs no leading page break
    body = body.replace("<h2", '<h2 class="first"', 1) if body.count("<h2") == 1 else body
    return body


def write_pdf(html_path, pdf_path):
    subprocess.run([CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf_path}", "file://" + html_path],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=240, check=True)


def svg_to_png_markdown(md, base_dir, work):
    """Replaces each ![alt](file.svg) with a PNG rendered by Chrome, for the Word version."""
    def repl(m):
        alt, path = m.group(1), m.group(2)
        png = to_png(os.path.normpath(os.path.join(base_dir, path)), work)
        return f"![{alt}]({png})" if png else m.group(0)
    return re.sub(r"!\[([^\]]*)\]\(([^)]+\.svg)\)", repl, md)


def build_document(rel, pack, base, names, work):
    src_path = os.path.join(SRC, rel)
    base_dir = os.path.dirname(src_path)
    with open(src_path, encoding="utf-8") as fh:
        md = replace_tokens(fh.read(), names)
    out_dir = os.path.join(OUT, pack)
    os.makedirs(out_dir, exist_ok=True)

    # PDF: Markdown to HTML to Chrome
    body = pandoc_html(md, base_dir)
    doc = (f"<!doctype html><html lang='en-IE'><head><meta charset='utf-8'>"
           f"<title>{html.escape(base)}</title><style>{CSS}</style></head><body>{body}</body></html>")
    html_path = os.path.join(work, base + ".html")
    with open(html_path, "w", encoding="utf-8") as fh:
        fh.write(doc)
    write_pdf(html_path, os.path.join(out_dir, base + ".pdf"))

    # DOCX: Word does not reliably show SVG here, so each SVG is rasterised to PNG first
    md_docx = svg_to_png_markdown(md, base_dir, work)
    md_path = os.path.join(work, base + ".md")
    with open(md_path, "w", encoding="utf-8") as fh:
        fh.write(md_docx)
    subprocess.run(["pandoc", md_path, "-o", os.path.join(out_dir, base + ".docx"),
                    "--resource-path", work], check=True)
    print("built", pack, base)


def build_a3_aircraft(work):
    """The Station 3 aircraft diagram, printed on A4 landscape (fits any normal printer)."""
    svg = os.path.join(HERE, "diagrams", "aircraft-components.svg")
    page = os.path.join(work, "a3-aircraft.html")
    with open(page, "w", encoding="utf-8") as fh:
        fh.write("<!doctype html><html><head><meta charset='utf-8'><style>"
                 "@page { size: A4 landscape; margin: 6mm; } body { margin: 0; }"
                 "img { height: 196mm; width: auto; display: block; margin: 0 auto; }"
                 f"</style></head><body><img src='file://{svg}'></body></html>")
    out_dir = os.path.join(OUT, "pack2")
    os.makedirs(out_dir, exist_ok=True)
    write_pdf(page, os.path.join(out_dir, "station-03-aircraft-diagram.pdf"))
    print("built pack2 station-03-a3-aircraft-diagram")


def build_tent_signs(names, work):
    """Table-tent station signs: a single PDF from the HTML file."""
    src_path = os.path.join(SRC, "pack2", "station-signs.html")
    out_dir = os.path.join(OUT, "pack2")
    os.makedirs(out_dir, exist_ok=True)
    write_pdf(src_path, os.path.join(out_dir, "station-signs.pdf"))
    print("built pack2 station-signs")


def main():
    names = load_names()
    os.makedirs(OUT, exist_ok=True)
    work = tempfile.mkdtemp(prefix="airpack-")
    try:
        build_tent_signs(names, work)
        build_a3_aircraft(work)
        for rel, pack, base in DOCUMENTS:
            build_document(rel, pack, base, names, work)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    print("done. Output is in", OUT)


if __name__ == "__main__":
    sys.exit(main())
