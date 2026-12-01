"""Writes the SVG diagrams used in the pack. Run: python3 make_diagrams.py

Every diagram here is drawn from simple shapes so the same code produces the
Scout copy (numbers only) and the Scouter copy (numbers plus names).
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
HEAD = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        'font-family="Arial, Verdana, sans-serif">'
        '<defs><marker id="ah" markerWidth="12" markerHeight="12" refX="10" refY="6" '
        'orient="auto"><path d="M0,0 L12,6 L0,12 z" fill="#000"/></marker></defs>'
        '<rect width="{w}" height="{h}" fill="#fff"/>')


def arrow(x1, y1, x2, y2, colour="#000"):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{colour}" '
            f'stroke-width="4" marker-end="url(#ah)"/>')


def badge(x, y, n):
    return (f'<circle cx="{x}" cy="{y}" r="24" fill="#fff" stroke="#000" stroke-width="3"/>'
            f'<text x="{x}" y="{y + 10}" font-size="30" font-weight="bold" '
            f'text-anchor="middle" fill="#000">{n}</text>')


def numbered(n, lx, ly, tx, ty):
    return arrow(lx, ly, tx, ty) + badge(lx, ly, n)


def airframe():
    """Side profile of a small jet-powered aircraft, nose to the right."""
    return (
        # wing (behind fuselage in the drawing, so drawn first)
        '<polygon points="620,428 700,428 470,600 420,600" fill="#d9d9d9" stroke="#000" stroke-width="3"/>'
        # tailplane
        '<polygon points="175,370 55,440 80,452 240,410" fill="#d9d9d9" stroke="#000" stroke-width="3"/>'
        # fin
        '<polygon points="230,295 330,295 215,90 165,90" fill="#d9d9d9" stroke="#000" stroke-width="3"/>'
        # engine nacelle under wing
        '<rect x="500" y="520" width="110" height="55" rx="27" fill="#bfbfbf" stroke="#000" stroke-width="3"/>'
        # landing gear legs and wheels
        '<line x1="820" y1="430" x2="820" y2="560" stroke="#000" stroke-width="6"/>'
        '<ellipse cx="820" cy="578" rx="22" ry="22" fill="#404040" stroke="#000" stroke-width="3"/>'
        '<line x1="1000" y1="430" x2="1000" y2="560" stroke="#000" stroke-width="6"/>'
        '<ellipse cx="1000" cy="578" rx="22" ry="22" fill="#404040" stroke="#000" stroke-width="3"/>'
        # fuselage
        '<path d="M150,360 C150,300 230,290 300,290 L900,290 C990,290 1060,320 1080,360 '
        'C1060,400 990,430 900,430 L300,430 C230,430 150,420 150,360 Z" fill="#f2f2f2" stroke="#000" stroke-width="3"/>'
        # cockpit windows
        '<path d="M1000,318 Q1040,320 1058,345 L1000,345 Z" fill="#7f9fbf" stroke="#000" stroke-width="2"/>'
    )


def aircraft_components():
    """A3 Station 3 diagram: numbers only, Scout 1 uses 1-7, Scout 2 uses 8-11."""
    parts = [
        numbered(1, 560, 150, 560, 292),   # fuselage
        numbered(2, 1000, 120, 1020, 325),  # cockpit
        numbered(3, 760, 700, 620, 480),    # wing
        numbered(4, 440, 690, 500, 548),    # engine
        numbered(5, 420, 130, 262, 225),    # vertical tail (fin)
        numbered(6, 250, 540, 170, 410),    # horizontal tail
        numbered(7, 860, 700, 820, 585),    # landing gear
        numbered(8, 280, 740, 455, 575),    # aileron
        numbered(9, 60, 560, 70, 446),      # elevator
        numbered(10, 110, 110, 198, 200),   # rudder
        numbered(11, 760, 470, 600, 452),   # flaps
    ]
    body = HEAD.format(w=1200, h=850) + airframe() + ''.join(parts)
    body += ('<text x="40" y="830" font-size="22" fill="#000">'
             'Numbers 1 to 7: Scout 1.  Numbers 8 to 11: Scout 2.</text></svg>')
    return body


def aircraft_components_marked():
    """Scouter copy: the same drawing, with the legend printed under it."""
    names = {1: "Fuselage", 2: "Cockpit", 3: "Wing", 4: "Engine", 5: "Vertical tail (fin)",
             6: "Horizontal tail (tailplane)", 7: "Landing gear", 8: "Aileron",
             9: "Elevator", 10: "Rudder", 11: "Flaps"}
    svg = aircraft_components().replace('height="850"', 'height="1100"', 1)
    svg = svg.replace('viewBox="0 0 1200 850"', 'viewBox="0 0 1200 1100"', 1)
    svg = svg.replace('<rect width="1200" height="850"', '<rect width="1200" height="1100"', 1)
    svg = re.sub(r'<text x="40" y="830"[^<]*</text>', '', svg)
    legend = ''
    for i in range(11):
        col, row = divmod(i, 6)
        x, y = 40 + col * 560, 890 + row * 34
        legend += f'<text x="{x}" y="{y}" font-size="24" fill="#000">{i + 1}  {names[i + 1]}</text>'
    return svg.replace('</svg>', legend + '</svg>')


def forces():
    """Scout 3 diagram: four unlabelled forces with numbered arrows."""
    parts = [
        numbered(1, 580, 400, 580, 150),        # lift: badge at the wing, arrow points up
        numbered(2, 940, 330, 940, 660),        # weight: badge in the body, arrow points down
        numbered(3, 640, 548, 880, 548),        # thrust: from the engine, arrow points forward (right)
        numbered(4, 1000, 230, 790, 230),       # drag: arrow points back (left)
    ]
    body = HEAD.format(w=1200, h=850) + airframe() + ''.join(parts)
    return body + ('<text x="40" y="830" font-size="22">'
                   'Arrows 1 to 4: name each force and its direction.</text></svg>')


def forces_marked():
    base = forces()
    legend = ''.join(f'<text x="{40 + c * 560}" y="{890 + r * 34}" font-size="24">{t}</text>' for c, r, t in [
        (0, 0, '1  Lift: pushes the aircraft up'), (0, 1, '2  Weight: pulls the aircraft down'),
        (0, 2, '3  Thrust: pushes the aircraft forward'), (0, 3, '4  Drag: holds the aircraft back')])
    base = base.replace('height="850"', 'height="1100"', 1).replace('viewBox="0 0 1200 850"', 'viewBox="0 0 1200 1100"', 1)
    base = base.replace('<rect width="1200" height="850"', '<rect width="1200" height="1100"', 1)
    base = re.sub(r'<text x="40" y="830"[^<]*</text>', '', base)
    return base.replace('</svg>', legend + '</svg>')


def airport_plan(markers):
    """Airport plan: landside (left), terminal, airside (right), runway at the bottom."""
    s = HEAD.format(w=1200, h=800)
    # ground
    s += '<rect x="0" y="0" width="1200" height="800" fill="#f7f7f7"/>'
    # landside: road and car park
    s += '<rect x="0" y="0" width="360" height="800" fill="#e6e6e6"/>'
    s += '<rect x="30" y="60" width="300" height="250" fill="#cfcfcf" stroke="#000" stroke-width="2"/>'  # car park
    s += '<rect x="0" y="560" width="360" height="60" fill="#8c8c8c"/>'  # public road
    # terminal building
    s += '<rect x="380" y="60" width="240" height="420" fill="#b8c9dc" stroke="#000" stroke-width="3"/>'
    # security line (dashed) between landside and airside
    s += '<line x1="640" y1="60" x2="640" y2="480" stroke="#c00000" stroke-width="5" stroke-dasharray="18,12"/>'
    # airside apron
    s += '<rect x="660" y="60" width="520" height="300" fill="#dfe9d8" stroke="#000" stroke-width="2"/>'
    # aircraft on apron (simple shape)
    s += '<rect x="780" y="150" width="280" height="50" rx="25" fill="#fff" stroke="#000" stroke-width="3"/>'
    s += '<polygon points="850,150 900,150 930,80 900,80" fill="#fff" stroke="#000" stroke-width="3"/>'
    # taxiway
    s += '<rect x="380" y="500" width="800" height="60" fill="#4d4d4d"/>'
    s += ('<line x1="380" y1="530" x2="1180" y2="530" stroke="#ffd000" stroke-width="4" '
          'stroke-dasharray="24,16"/>')
    # runway
    s += '<rect x="0" y="650" width="1200" height="110" fill="#333"/>'
    s += '<line x1="0" y1="705" x2="1200" y2="705" stroke="#fff" stroke-width="6" stroke-dasharray="40,30"/>'
    s += markers
    return s + '</svg>'


def landside_airside_plan():
    """Station 4 Scout 1: numbered zones 1 to 6 for landside or airside."""
    markers = ''.join(badge(x, y, n) for n, x, y in [
        (1, 160, 190), (2, 510, 260), (3, 640, 330), (4, 900, 260), (5, 950, 530), (6, 700, 690)])
    markers = markers.replace('</svg>', '')
    return airport_plan(markers + '')


def hazards_plan():
    """Station 4 Scout 2: hazard marker letters A to E."""
    markers = ''.join(badge(x, y, n) for n, x, y in [
        ("A", 540, 680), ("B", 240, 760), ("C", 880, 230), ("D", 1040, 470), ("E", 470, 120)])
    return airport_plan(markers)


CELL = 260
GAP = 20


def _frame(i, label):
    """Returns (open group, close group) for cell i, with a square frame and a number badge."""
    x = GAP + i * (CELL + GAP)
    open_g = (f'<g transform="translate({x},{GAP})">'
              f'<rect x="0" y="0" width="{CELL}" height="{CELL}" fill="#fff" stroke="#000" stroke-width="3"/>')
    badge_svg = (f'<circle cx="30" cy="30" r="22" fill="#fff" stroke="#000" stroke-width="3"/>'
                 f'<text x="30" y="40" font-size="28" font-weight="bold" text-anchor="middle">{label}</text>')
    return open_g, badge_svg + '</g>'


def hazard_icons():
    """Station 4 Scout 2: five picture cells, A to E, with no words."""
    width = 5 * CELL + 6 * GAP
    s = HEAD.format(w=width, h=CELL + 2 * GAP)
    pics = []
    # A: foreign object debris on a runway patch
    pics.append('<rect x="0" y="0" width="260" height="260" fill="#4d4d4d"/>' + ''.join(
        f'<rect x="{x}" y="{y}" width="{w}" height="{w}" fill="#e6e6e6" transform="rotate(20 {x} {y})"/>'
        for x, y, w in [(70, 110, 18), (140, 80, 14), (110, 170, 16), (180, 150, 12), (50, 190, 10)]))
    # B: bird in flight
    pics.append('<ellipse cx="130" cy="130" rx="40" ry="26" fill="#000"/>'
                '<path d="M100,120 Q70,80 40,100 Q80,105 100,130 Z" fill="#000"/>'
                '<path d="M160,120 Q190,80 220,100 Q180,105 160,130 Z" fill="#000"/>'
                '<circle cx="168" cy="120" r="6" fill="#fff"/>')
    # C: fuel or oil spill on concrete
    pics.append('<rect x="0" y="0" width="260" height="260" fill="#d9d9d9"/>'
                '<ellipse cx="130" cy="130" rx="100" ry="55" fill="#1a1a1a"/>'
                '<ellipse cx="100" cy="115" rx="30" ry="10" fill="#7f7f7f"/>')
    # D: poor visibility, fog across the runway
    pics.append('<rect x="0" y="0" width="260" height="260" fill="#bfbfbf"/>'
                '<rect x="0" y="60" width="260" height="20" fill="#f2f2f2"/>'
                '<rect x="0" y="120" width="260" height="20" fill="#e6e6e6"/>'
                '<rect x="0" y="180" width="260" height="20" fill="#f2f2f2"/>')
    # E: adverse weather, heavy rain
    pics.append('<rect x="0" y="0" width="260" height="260" fill="#dce9f5"/>'
                '<ellipse cx="140" cy="80" rx="80" ry="38" fill="#7f7f7f"/>'
                '<ellipse cx="100" cy="85" rx="50" ry="30" fill="#7f7f7f"/>'
                '<line x1="90" y1="140" x2="78" y2="200" stroke="#1f4e79" stroke-width="6"/>'
                '<line x1="140" y1="140" x2="128" y2="200" stroke="#1f4e79" stroke-width="6"/>'
                '<line x1="190" y1="140" x2="178" y2="200" stroke="#1f4e79" stroke-width="6"/>')
    for i, (pic, label) in enumerate(zip(pics, "ABCDE")):
        open_g, close_g = _frame(i, label)
        s += open_g + f'<g transform="translate(0,0)">{pic}</g>' + close_g
    return s + '</svg>'


def sign_panels():
    """Station 4 Scout 3: five airport-style sign panels, numbered 1 to 5, with no words."""
    width = 5 * CELL + 6 * GAP
    s = HEAD.format(w=width, h=CELL + 2 * GAP)
    pics = [
        # 1: red panel with white bar (mandatory: stop, do not go further)
        '<rect x="30" y="90" width="200" height="110" fill="#c00000" stroke="#000" stroke-width="2"/>'
        '<rect x="60" y="130" width="140" height="22" fill="#fff"/>',
        # 2: yellow panel with black box (location)
        '<rect x="30" y="90" width="200" height="110" fill="#ffd000" stroke="#000" stroke-width="2"/>'
        '<rect x="100" y="105" width="60" height="80" fill="#000"/>',
        # 3: black panel with yellow arrow (direction)
        '<rect x="30" y="90" width="200" height="110" fill="#000" stroke="#000" stroke-width="2"/>'
        '<polygon points="55,135 150,135 150,118 200,145 150,172 150,155 55,155" fill="#ffd000"/>',
        # 4: yellow triangle with black mark (warning, hazard ahead)
        '<polygon points="130,40 230,215 30,215" fill="#ffd000" stroke="#000" stroke-width="4"/>'
        '<rect x="120" y="90" width="20" height="70" fill="#000"/><circle cx="130" cy="180" r="10" fill="#000"/>',
        # 5: red ring with red bar (prohibited)
        '<circle cx="130" cy="130" r="85" fill="#fff" stroke="#c00000" stroke-width="16"/>'
        '<line x1="70" y1="195" x2="190" y2="65" stroke="#c00000" stroke-width="16"/>',
    ]
    for i, (pic, label) in enumerate(zip(pics, "12345")):
        open_g, close_g = _frame(i, label)
        s += open_g + pic + close_g
    return s + '</svg>'


def _with_legend(svg, lines, height):
    """Adds a text legend under a diagram and makes the canvas taller to hold it."""
    m = re.search(r'viewBox="0 0 (\d+) (\d+)"', svg)
    width = m.group(1)
    svg = svg.replace(m.group(0), f'viewBox="0 0 {width} {height}"', 1)
    svg = re.sub(r'<rect width="(\d+)" height="(\d+)" fill="#fff"/>',
                 lambda r: f'<rect width="{r.group(1)}" height="{height}" fill="#fff"/>', svg, count=1)
    body = ''.join(f'<text x="30" y="{y}" font-size="26" fill="#000">{t}</text>' for y, t in lines)
    return svg.replace('</svg>', body + '</svg>')


def airport_plan_scouter():
    """Scouter copy of the airport plan with every numbered area named."""
    names = [(1, 160, 190, "Car park: landside"), (2, 510, 260, "Terminal public hall: landside"),
             (3, 640, 330, "Security line: the airside boundary"), (4, 900, 260, "Aircraft on the apron: airside"),
             (5, 950, 530, "Taxiway: airside"), (6, 700, 690, "Runway: airside")]
    markers = ''.join(badge(x, y, n) for n, x, y, _ in names)
    base = airport_plan(markers)
    lines = [(860 + i * 36, f"{n}  {label}") for i, (n, _, _, label) in enumerate(names)]
    return _with_legend(base, lines, 1100)


def hazard_icons_scouter():
    """Scouter copy of the hazard pictures with a caption under each."""
    base = hazard_icons()
    caps = ["A  Foreign object debris (FOD)", "B  Wildlife (bird)", "C  Fuel or oil spill",
            "D  Poor visibility (fog)", "E  Adverse weather (heavy rain)"]
    lines = [(340 + i * 36, t) for i, t in enumerate(caps)]
    return _with_legend(base, lines, 540)


def sign_panels_scouter():
    """Scouter copy of the sign panels with the matching meaning under each."""
    base = sign_panels()
    caps = ["1  A: stop and wait here, do not go further",
            "2  B: shows where you are on the airfield",
            "3  C: points the way to another area",
            "4  D: warns of a hazard ahead",
            "5  E: something that is not allowed"]
    lines = [(340 + i * 36, t) for i, t in enumerate(caps)]
    return _with_legend(base, lines, 540)


def target_layout():
    """Station 6: top-down view of the lane, launch line and the three scoring rings."""
    w, h = 600, 420
    s = HEAD.format(w=w, h=h)
    # lane (4 m wide, 10 m long) drawn at 40 px per metre, with the wall on the left
    s += '<rect x="60" y="20" width="160" height="380" fill="#f2f2f2" stroke="#000" stroke-width="3"/>'
    s += '<rect x="40" y="20" width="20" height="380" fill="#7f7f7f"/>'
    # target centre 6 m from the launch line (launch line at y=380, centre at y=140)
    cx, cy = 140, 140
    for r, col in [(60, "#ffffff"), (40, "#ffffff"), (20, "#ffffff")]:
        pass
    s += f'<circle cx="{cx}" cy="{cy}" r="60" fill="#fff" stroke="#000" stroke-width="3"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="40" fill="#fff" stroke="#000" stroke-width="3"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="20" fill="#000" stroke="#000" stroke-width="3"/>'
    # launch line and dimension
    s += '<line x1="60" y1="380" x2="220" y2="380" stroke="#000" stroke-width="6"/>'
    s += '<line x1="250" y1="140" x2="250" y2="380" stroke="#000" stroke-width="2"/>'
    s += '<text x="262" y="265" font-size="20">6 m</text>'
    s += '<text x="240" y="402" font-size="20">Launch line</text>'
    s += '<text x="262" y="150" font-size="20">Target</text>'
    s += '<text x="240" y="40" font-size="20">Wall (left)</text>'
    s += '<text x="330" y="250" font-size="24" font-weight="bold">Centre circle: 5 points</text>'
    s += '<text x="330" y="285" font-size="24" font-weight="bold">Middle ring: 3 points</text>'
    s += '<text x="330" y="320" font-size="24" font-weight="bold">Outer ring: 1 point</text>'
    return s + '</svg>'


if __name__ == "__main__":
    files = {
        "aircraft-components.svg": aircraft_components(),
        "forces.svg": forces(),
        "airport-landside-airside.svg": landside_airside_plan(),
        "hazard-icons.svg": hazard_icons(),
        "sign-panels.svg": sign_panels(),
        "target-layout.svg": target_layout(),
    }
    for name, content in files.items():
        with open(os.path.join(HERE, name), "w", encoding="utf-8") as fh:
            fh.write(content)
        print("wrote", name)
