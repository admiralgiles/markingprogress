"""Builds the Air Adventure Skills Stage 3 master pack.

Output (in output/):
  Air-Adventure-Stage3-Pack.pdf   print-ready, 22 pages
  Air-Adventure-Stage3-Pack.docx  editable Word version of the same content

Run from this folder:  python3 build.py
Needs pandoc and Google Chrome (or Chromium).
Patrol names come from config/patrol-names.txt.
"""
import os
import re
import shutil
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "src", "pack.html")
OUT = os.path.join(HERE, "output")
CHROME = shutil.which("google-chrome") or shutil.which("chromium") or "/usr/bin/google-chrome"
PDF_NAME = "Air-Adventure-Stage3-Pack.pdf"
DOCX_NAME = "Air-Adventure-Stage3-Pack.docx"

# Station signs (pages 3 to 8). Each sign is one A4 landscape page with two faces.
# The top face is printed upside down on purpose, so both faces read upright once folded.
SIGNS = [
    (1, "NATO Codebreakers", "Work alone for 5 minutes. Then fill in the team box.", "abc"),
    (2, "Air Traffic Control", "Two radios. Keep your voice low.", "radio"),
    (3, "Aircraft Investigators", "Your own section first. Then the team.", "plane"),
    (4, "Airport Operations", "Your own section first. Then the team.", "runway"),
    (5, "Aviation Knowledge Challenge", "Listen. Discuss. Tick one box.", "quiz"),
    (6, "Flight Challenge", "One aeroplane in the air at a time.", "paper"),
]

ICONS = {
    "abc": '<path d="M10,20 H110 V80 H50 L30,102 L34,80 H10 Z" fill="#fff" stroke="#000" stroke-width="4"/>'
           '<text x="60" y="58" font-size="26" font-weight="bold" text-anchor="middle" font-family="Arial">A B C</text>',
    "radio": '<rect x="38" y="30" width="44" height="78" rx="8" fill="#fff" stroke="#000" stroke-width="4"/>'
             '<line x1="60" y1="30" x2="60" y2="8" stroke="#000" stroke-width="4"/>'
             '<path d="M22,40 Q12,60 22,80 M98,40 Q108,60 98,80" fill="none" stroke="#000" stroke-width="4"/>'
             '<rect x="46" y="44" width="28" height="12" fill="#000"/>',
    "plane": '<ellipse cx="60" cy="60" rx="46" ry="12" fill="#fff" stroke="#000" stroke-width="4"/>'
             '<polygon points="50,58 70,58 40,32 30,32" fill="#fff" stroke="#000" stroke-width="3"/>'
             '<polygon points="26,58 36,58 22,46 16,46" fill="#fff" stroke="#000" stroke-width="3"/>',
    "runway": '<rect x="6" y="36" width="108" height="48" fill="#4d4d4d"/>'
              '<line x1="10" y1="60" x2="110" y2="60" stroke="#fff" stroke-width="4" stroke-dasharray="10,8"/>',
    "quiz": '<circle cx="60" cy="60" r="50" fill="#fff" stroke="#000" stroke-width="4"/>'
            '<text x="60" y="84" font-size="80" font-weight="bold" text-anchor="middle" font-family="Arial">?</text>',
    "paper": '<polygon points="8,60 112,14 80,60 112,106" fill="#fff" stroke="#000" stroke-width="4" stroke-linejoin="round"/>'
             '<line x1="8" y1="60" x2="80" y2="60" stroke="#000" stroke-width="4"/>',
}

SIGN_CSS = """
.half { position: absolute; left: 0; width: 297mm; height: 105mm; display: flex; align-items: center;
        justify-content: space-between; padding: 0 20mm; font-family: Arial, Verdana, sans-serif; }
.half.top { top: 0; transform: rotate(180deg); }
.half.bottom { top: 105mm; }
.fold { position: absolute; left: 0; top: 105mm; width: 297mm; border-top: 0.25mm dashed #aaa; }
.sgn-num { font-size: 110pt; font-weight: bold; line-height: 1; min-width: 50mm; text-align: center; }
.sgn-name { font-size: 40pt; font-weight: bold; line-height: 1.1; flex: 1; padding: 0 8mm; }
.sgn-inst { font-size: 16pt; font-weight: normal; margin-top: 4mm; line-height: 1.3; }
.sgn-icon { width: 58mm; height: 58mm; flex: 0 0 58mm; }
"""


def sign_face(n, name, inst, icon, top):
    svg = ('<svg viewBox="0 0 120 120" width="100%" height="100%">' + ICONS[icon] + '</svg>')
    body = (f'<div class="sgn-icon">{svg}</div>'
            f'<div class="sgn-name">{name}<div class="sgn-inst">{inst}</div></div>'
            f'<div class="sgn-num">{n}</div>')
    if top:
        return f'<div class="half top">{body}</div>'
    return f'<div class="half bottom"><div class="sgn-num">{n}</div><div class="sgn-name">{name}<div class="sgn-inst">{inst}</div></div><div class="sgn-icon">{svg}</div></div>'


def signs_html():
    out = []
    for n, name, inst, icon in SIGNS:
        out.append('<section class="page land">'
                   '<div class="hdr" style="position:absolute;top:0;left:0;width:100%"></div>'
                   + sign_face(n, name, inst, icon, top=True)
                   + '<div class="fold"></div>'
                   + sign_face(n, name, inst, icon, top=False)
                   + '</section>')
    return '\n'.join(out)


def signs_docx_text():
    lines = []
    for n, name, inst, _ in SIGNS:
        lines.append(f'<h2>Station {n} sign: {name}</h2><p>{inst}</p>')
    return '\n'.join(lines)


def load_names():
    names = {}
    with open(os.path.join(HERE, "config", "patrol-names.txt"), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                names[k.strip()] = v.strip()
    return names


def svg_to_png(svg_path, work):
    """Rasterises a diagram with Chrome so Word can show it."""
    m = re.search(r'viewBox="0 0 (\d+) (\d+)"', open(svg_path, encoding="utf-8").read(2000))
    w, h = (int(m.group(1)), int(m.group(2))) if m else (1200, 850)
    name = os.path.basename(svg_path).replace(".svg", ".png")
    png = os.path.join(work, name)
    page = os.path.join(work, name + ".html")
    with open(page, "w", encoding="utf-8") as fh:
        fh.write(f"<html><body style='margin:0'><img src='file://{svg_path}' width='{w}' height='{h}'></body></html>")
    subprocess.run([CHROME, "--headless", "--no-sandbox", "--disable-gpu", f"--window-size={w},{h}",
                    f"--screenshot={png}", "file://" + page],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    return png


def main():
    os.makedirs(OUT, exist_ok=True)
    names = load_names()
    with open(SRC, encoding="utf-8") as fh:
        html = fh.read()
    for k, v in names.items():
        html = html.replace("{{" + k + "}}", v)
    html = html.replace("../diagrams/", "file://" + os.path.join(HERE, "diagrams") + "/")
    html = html.replace("<!--SIGNS-->", signs_html())
    html = html.replace("</style>", SIGN_CSS + "</style>", 1)

    work = tempfile.mkdtemp(prefix="airpack-")
    try:
        # PDF, straight from the HTML in Chrome
        pdf_html = os.path.join(work, "pack-print.html")
        with open(pdf_html, "w", encoding="utf-8") as fh:
            fh.write(html)
        pdf_path = os.path.join(OUT, PDF_NAME)
        subprocess.run([CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={pdf_path}", "file://" + pdf_html],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300, check=True)
        print("built", PDF_NAME)

        # DOCX: diagrams as PNG, signs as plain text (a folding sign does not survive Word)
        docx_html = re.sub(r'<section class="page land">.*?</section>\s*(?=<section|<!-- )', '', html, flags=re.S)
        docx_html = docx_html.replace("<body>", "<body>" + signs_docx_text(), 1)
        def swap(m):
            svg = os.path.normpath(os.path.join(HERE, "diagrams", os.path.basename(m.group(1))))
            return f'src="{svg_to_png(svg, work)}"'
        docx_html = re.sub(r'src="\.\./diagrams/([^"]+\.svg)"', lambda m: swap(m), docx_html)
        docx_in = os.path.join(work, "pack-word.html")
        with open(docx_in, "w", encoding="utf-8") as fh:
            fh.write(docx_html)
        subprocess.run(["pandoc", docx_in, "-f", "html", "-t", "docx", "-o", os.path.join(OUT, DOCX_NAME)],
                       check=True)
        print("built", DOCX_NAME)
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    main()
