"""Build the open-source Draw.io kit: libraries, SVGs, gallery, previews, repo files, and fit checks.

Usage:  python3 build.py [github-user/repo-name]
The optional repo slug is written into README links (one-click "open in draw.io" URLs).
"""
import base64, json, os, shutil, subprocess, sys, urllib.parse, zlib, io
from xml.sax.saxutils import escape, quoteattr
from xml.dom import minidom

from PIL import Image, ImageFont

import icons  # noqa: F401  (first batch registers itself)
import icons2
from icons import ICONS, P
from icons2 import CATS

REPO = sys.argv[1] if len(sys.argv) > 1 else "YOUR-GITHUB-USER/structural-dt-shm-drawio"
VERSION = "1.0.0"
ROOT = "out/structural-dt-shm-drawio"
ICON_PX = 56          # drop size in draw.io
LABEL_W = 100         # label box width under an icon (px)
LABEL_FS = 9          # label font size in draw.io (px)
FONT_FILE = "/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyreheros-regular.otf"  # Helvetica metrics
SLUG = {"infra": "01-structures-infrastructure", "components": "02-components-materials",
        "sensors": "03-shm-sensors-hardware", "remote": "04-remote-sensing-robotics-ndt",
        "twin": "05-digital-twin-data-platforms", "ai": "06-ai-analytics-uncertainty",
        "hazards": "07-actions-hazards-deterioration", "mechanics": "08-mechanics-lab-testing"}
KIT_SLUG = "09-figure-kit"
PROBLEMS = []


# ------------------------------------------------------------------ text fit
_fonts = {}


def text_w(txt, size, bold=False):
    f = _fonts.get(size) or ImageFont.truetype(FONT_FILE, size)
    _fonts[size] = f
    w = f.getlength(txt)
    return w * (1.06 if bold else 1.0)


def wrap(txt, size, width):
    words, lines, cur = txt.split(" "), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if text_w(t, size) <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def check_text(where, txt, size, width, height=None, bold=False, line_h=1.2):
    lines = wrap(txt, size, width)
    widest = max(text_w(l, size, bold) for l in lines)
    if widest > width:
        PROBLEMS.append(f"text too wide: {where}: '{txt}' ({widest:.0f}px > {width}px)")
    if height is not None and len(lines) * size * line_h > height:
        PROBLEMS.append(f"text too tall: {where}: '{txt}' ({len(lines)} lines in {height}px)")
    return lines


# ------------------------------------------------------------------ glyph fit
def check_glyph_bounds(ic):
    """Render on a padded canvas; any ink outside the 64x64 frame is reported."""
    body = ic["fn"]()
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-16 -16 96 96" width="192" height="192">'
           + body + "</svg>")
    png = subprocess.run(["rsvg-convert", "-f", "png"], input=svg.encode(), capture_output=True, check=True).stdout
    a = Image.open(io.BytesIO(png)).convert("RGBA").split()[-1]
    lo, hi = 32 - 1, 160 + 1  # frame in px (2 px per unit) with 0.5-unit tolerance
    outside = 0
    px = a.load()
    for y in range(192):
        for x in range(192):
            if px[x, y] > 40 and not (lo <= x < hi and lo <= y < hi):
                outside += 1
    if outside:
        PROBLEMS.append(f"glyph outside frame: {ic['cat']}/{ic['key']} ({outside} px)")


# ------------------------------------------------------------------ drawio xml
def svg_doc(body, size=64):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="{size}" height="{size}">{body}</svg>')


def drawio_compress(xml):
    enc = urllib.parse.quote(xml, safe="~()*!.'-_")
    co = zlib.compressobj(9, zlib.DEFLATED, -15)
    return base64.b64encode(co.compress(enc.encode()) + co.flush()).decode()


def drawio_decompress(data):
    return urllib.parse.unquote(zlib.decompress(base64.b64decode(data), -15).decode())


def model(cells):
    return ('<mxGraphModel><root><mxCell id="0"/><mxCell id="1" parent="0"/>' + "".join(cells) + "</root></mxGraphModel>")


def vertex(id_, value, style, x, y, w, h, parent="1"):
    return (f'<mxCell id="{id_}" value={quoteattr(value)} style={quoteattr(style)} vertex="1" parent="{parent}">'
            f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')


def edge(id_, value, style, x1, y1, x2, y2, pts=()):
    arr = ('<Array as="points">' + "".join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in pts) + "</Array>") if pts else ""
    return (f'<mxCell id="{id_}" value={quoteattr(value)} style={quoteattr(style)} edge="1" parent="1">'
            f'<mxGeometry relative="1" as="geometry"><mxPoint x="{x1}" y="{y1}" as="sourcePoint"/>'
            f'<mxPoint x="{x2}" y="{y2}" as="targetPoint"/>{arr}</mxGeometry></mxCell>')


def image_style(svg):
    b64 = base64.b64encode(svg.encode()).decode()
    return ("shape=image;html=1;aspect=fixed;imageAspect=0;verticalLabelPosition=bottom;verticalAlign=top;"
            f"labelPosition=center;align=center;whiteSpace=wrap;labelWidth={LABEL_W};spacingTop=-2;"
            f"labelBackgroundColor=none;fontFamily=Helvetica;fontSize={LABEL_FS};fontColor={P['ink']};"
            f"image=data:image/svg+xml,{b64};")


def lib_entry(cells, w, h, title, aspect="fixed"):
    return dict(xml=drawio_compress(model(cells)), w=w, h=h, aspect=aspect, title=title)


def write_library(path, entries):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("<mxlibrary>" + escape(json.dumps(entries, ensure_ascii=False)) + "</mxlibrary>")


# ------------------------------------------------------------------ figure kit
def figure_kit():
    ink, mute = P["ink"], P["mute"]
    font = f"fontFamily=Helvetica;fontColor={ink};html=1;whiteSpace=wrap;"
    E = []

    def tv(where, id_, value, style, x, y, w, h, fs, bold=False, pad=10):
        check_text(f"kit/{where}", value, fs, w - pad, h - 2, bold)
        return vertex(id_, value, style, x, y, w, h)

    for name, t, m in (("navy", P["navyT"], "#F7F9FC"), ("teal", P["tealT"], "#F4FAF8"), ("amber", P["amberT"], "#FEFAF3")):
        st = (f"rounded=1;arcSize=5;fillColor={t};gradientColor={m};gradientDirection=south;strokeColor=none;"
              f"{font}verticalAlign=top;align=left;spacingLeft=10;spacingTop=6;fontSize=11;fontStyle=1;")
        E.append(lib_entry([tv("zone", 2, f"Zone ({name})", st, 0, 0, 260, 170, 11, True, 24)], 260, 170, f"Zone panel - {name}", "variable"))
    for name, col in (("navy", P["navyM"]), ("teal", P["tealM"]), ("amber", P["amberM"]), ("rust", P["rustM"])):
        st = f"rounded=1;arcSize=10;fillColor=#FFFFFF;strokeColor={col};strokeWidth=1.2;shadow=1;{font}fontSize=10;spacing=6;"
        E.append(lib_entry([tv("card", 2, "Card text", st, 0, 0, 120, 44, 10, pad=14)], 120, 44, f"Card - {name}", "variable"))
    for i, (name, col) in enumerate((("navy", P["navy"]), ("teal", P["teal"]), ("amber", P["amber"]), ("rust", P["rust"])), 1):
        st = f"ellipse;fillColor={col};strokeColor=none;fontColor=#FFFFFF;fontStyle=1;fontSize=11;fontFamily=Helvetica;html=1;aspect=fixed;"
        E.append(lib_entry([vertex(2, str(i), st, 0, 0, 22, 22)], 22, 22, f"Badge {i} - {name}"))
    ab = "html=1;rounded=1;endFill=1;endSize=7;fontFamily=Helvetica;fontSize=9;labelBackgroundColor=#FFFFFF;"
    E.append(lib_entry([edge(2, "", ab + f"endArrow=classicThin;strokeColor={P['navy']};strokeWidth=2;", 0, 20, 120, 20)], 120, 40, "Arrow - execution (solid navy)"))
    E.append(lib_entry([edge(2, "", ab + f"endArrow=classicThin;strokeColor={P['amber']};strokeWidth=1.6;dashed=1;dashPattern=5 3;", 0, 20, 120, 20)], 120, 40, "Arrow - feedback (dashed amber)"))
    E.append(lib_entry([edge(2, "", ab + f"endArrow=classicThin;strokeColor={P['teal']};strokeWidth=1.6;dashed=1;dashPattern=5 3;curved=1;", 0, 50, 120, 50, [(60, 0)])], 120, 60, "Arrow - update loop (curved teal)"))
    E.append(lib_entry([edge(2, "", ab + f"endArrow=classicThin;startArrow=classicThin;startFill=1;strokeColor={mute};strokeWidth=1.4;", 0, 20, 120, 20)], 120, 40, "Arrow - two-way (grey)"))
    E.append(lib_entry([edge(2, "label", ab + f"endArrow=classicThin;strokeColor={P['navy']};strokeWidth=1.6;fontColor={P['navy']};", 0, 20, 140, 20)], 140, 40, "Arrow with label"))
    E.append(lib_entry([edge(2, "", ab + f"endArrow=classicThin;strokeColor={P['navy']};strokeWidth=1.6;edgeStyle=orthogonalEdgeStyle;", 0, 0, 120, 50, [(60, 0), (60, 50)])], 120, 50, "Arrow - orthogonal"))
    E.append(lib_entry([tv("title", 2, "Figure title", f"text;{font}fontSize=14;fontStyle=1;align=left;verticalAlign=middle;", 0, 0, 220, 26, 14, True)], 220, 26, "Title text", "variable"))
    E.append(lib_entry([tv("subtitle", 2, "Subtitle with the headline number", f"text;{font}fontSize=10;fontColor={mute};align=left;verticalAlign=middle;", 0, 0, 260, 20, 10)], 260, 20, "Subtitle text", "variable"))
    E.append(lib_entry([tv("body", 2, "Body text in 9 px Helvetica. Resize the box and the text wraps inside it.", f"text;{font}fontSize=9;align=left;verticalAlign=top;", 0, 0, 200, 40, 9)], 200, 40, "Body text (wrapping)", "variable"))
    for name, t, col in (("teal", P["tealT"], P["teal"]), ("amber", P["amberT"], P["amber"]), ("navy", P["navyT"], P["navy"]), ("rust", P["rustT"], P["rust"])):
        st = f"rounded=1;arcSize=50;fillColor={t};strokeColor=none;fontColor={col};fontSize=9;fontStyle=1;fontFamily=Helvetica;html=1;whiteSpace=wrap;"
        E.append(lib_entry([tv("pill", 2, "label", st, 0, 0, 64, 18, 9, True)], 64, 18, f"Label pill - {name}", "variable"))
    cells = [vertex(2, "1", f"ellipse;fillColor={P['navy']};strokeColor=none;fontColor=#FFFFFF;fontStyle=1;fontSize=10;fontFamily=Helvetica;html=1;", 0, 4, 18, 18),
             tv("numbered", 3, "Requirement or conclusion in one line", f"text;{font}fontSize=10;align=left;verticalAlign=middle;", 24, 0, 230, 26, 10)]
    E.append(lib_entry(cells, 254, 26, "Numbered item", "variable"))
    roles = (("navy", "Structure / execution"), ("teal", "Decision / check"), ("amber", "Sensing / feedback"), ("rust", "Damage / critical"))
    cells, idn = [], 2
    for k, (col, txt) in enumerate(roles):
        y = k * 18
        cells.append(vertex(idn, "", f"rounded=1;arcSize=20;fillColor={P[col]};strokeColor=none;", 0, y + 3, 12, 12)); idn += 1
        cells.append(tv("legend", idn, txt, f"text;{font}fontSize=9;align=left;verticalAlign=middle;", 18, y, 140, 18, 9)); idn += 1
    E.append(lib_entry(cells, 158, 72, "Legend - colour roles", "variable"))
    band = [vertex(2, "", f"rounded=1;arcSize=8;fillColor=#FFFFFF;strokeColor={P['line']};strokeWidth=1;shadow=1;", 0, 0, 660, 48)]
    idn = 3
    for k, col in enumerate(("navy", "teal", "amber", "rust")):
        x = 12 + k * 162
        band.append(vertex(idn, str(k + 1), f"ellipse;fillColor={P[col]};strokeColor=none;fontColor=#FFFFFF;fontStyle=1;fontSize=10;fontFamily=Helvetica;html=1;", x, 15, 18, 18)); idn += 1
        band.append(tv("band", idn, "Short statement, up to two lines", f"text;{font}fontSize=9;align=left;verticalAlign=middle;", x + 24, 6, 132, 36, 9)); idn += 1
    E.append(lib_entry(band, 660, 48, "Conclusion band (4 items)", "variable"))
    # new layout helpers
    E.append(lib_entry([tv("group", 2, "Group", f"rounded=1;arcSize=4;fillColor=none;strokeColor={P['line']};dashed=1;dashPattern=4 3;strokeWidth=1.2;{font}fontSize=9;fontColor={mute};verticalAlign=top;align=left;spacingLeft=8;spacingTop=2;", 0, 0, 200, 120, 9, pad=16)], 200, 120, "Dashed group frame", "variable"))
    E.append(lib_entry([tv("callout", 2, "Note or annotation", f"shape=callout;rounded=1;arcSize=12;position=0.2;position2=0.1;base=12;size=10;perimeter=calloutPerimeter;fillColor={P['amberT']};strokeColor={P['amberM']};{font}fontSize=9;spacing=6;", 0, 0, 130, 50, 9, pad=16)], 130, 50, "Callout note", "variable"))
    for k, (col, t) in enumerate((("navy", P["navyT"]), ("teal", P["tealT"]), ("amber", P["amberT"]))):
        st = f"shape=step;perimeter=stepPerimeter;fixedSize=1;size=10;fillColor={t};strokeColor={P[col]};strokeWidth=1.2;{font}fontSize=9;fontStyle=1;fontColor={P[col]};spacingLeft=8;"
        E.append(lib_entry([tv("step", 2, f"Step {k + 1}", st, 0, 0, 100, 30, 9, True, 30)], 100, 30, f"Process step - {col}", "variable"))
    lanes = [vertex(2, "Process", f"swimlane;horizontal=0;startSize=22;fillColor={P['navyT']};strokeColor={P['navyM']};{font}fontSize=10;fontStyle=1;", 0, 0, 480, 240)]
    for k, (nm, t) in enumerate((("Physical asset", P["concT"]), ("Data layer", P["amberT"]), ("Virtual model", P["tealT"]))):
        lanes.append(f'<mxCell id="{3 + k}" value={quoteattr(nm)} style={quoteattr(f"swimlane;horizontal=0;startSize=22;fillColor={t};strokeColor={P['line']};{font}fontSize=9;fontStyle=1;")} vertex="1" parent="2"><mxGeometry x="22" y="{k * 80}" width="458" height="80" as="geometry"/></mxCell>')
        check_text("kit/swimlane", nm, 9, 76, None, True)
    E.append(lib_entry(lanes, 480, 240, "Swimlanes - asset / data / model", "variable"))
    tl = [vertex(2, "", f"line;strokeWidth=2;strokeColor={P['navy']};html=1;", 0, 20, 400, 10)]
    for k, (nm, col) in enumerate((("Design", "navy"), ("Construction", "navy"), ("Operation", "teal"), ("Retrofit", "amber"))):
        x = 20 + k * 120
        tl.append(vertex(3 + 2 * k, "", f"ellipse;fillColor={P[col]};strokeColor=#FFFFFF;strokeWidth=2;html=1;", x - 7, 18, 14, 14))
        tl.append(tv("timeline", 4 + 2 * k, nm, f"text;{font}fontSize=9;align=center;verticalAlign=top;", x - 45, 36, 90, 18, 9))
    E.append(lib_entry(tl, 400, 56, "Timeline (4 stages)", "variable"))
    sb = [vertex(2, "", f"rounded=0;fillColor={P['ink']};strokeColor={P['ink']};", 0, 0, 40, 4), vertex(3, "", f"rounded=0;fillColor=#FFFFFF;strokeColor={P['ink']};", 40, 0, 40, 4),
          tv("scale", 4, "0", f"text;{font}fontSize=8;align=center;", -10, 6, 20, 14, 8, pad=4), tv("scale", 5, "5 m", f"text;{font}fontSize=8;align=center;", 64, 6, 32, 14, 8, pad=4)]
    E.append(lib_entry(sb, 96, 20, "Scale bar", "variable"))
    return E


# ------------------------------------------------------------------ build
def main():
    if os.path.exists("out"):
        shutil.rmtree("out")
    for d in ("libraries", "svg", "gallery", "docs/preview", "source"):
        os.makedirs(os.path.join(ROOT, d))
    order = list(CATS)
    by_cat = {k: [] for k in order}
    for ic in ICONS:
        ic["svg"] = svg_doc(ic["fn"]())
        by_cat[ic["cat"]].append(ic)
        os.makedirs(os.path.join(ROOT, "svg", SLUG[ic["cat"]]), exist_ok=True)
        with open(os.path.join(ROOT, "svg", SLUG[ic["cat"]], ic["key"] + ".svg"), "w") as fh:
            fh.write(ic["svg"])
        check_glyph_bounds(ic)
        check_text(f"drawio label {ic['key']}", ic["title"], LABEL_FS, LABEL_W, 2 * LABEL_FS * 1.25 + 1)

    for cat in order:
        entries = [lib_entry([vertex(2, ic["title"], image_style(ic["svg"]), 0, 0, ICON_PX, ICON_PX)], ICON_PX, ICON_PX, ic["title"])
                   for ic in by_cat[cat]]
        write_library(os.path.join(ROOT, "libraries", SLUG[cat] + ".xml"), entries)
    kit = figure_kit()
    write_library(os.path.join(ROOT, "libraries", KIT_SLUG + ".xml"), kit)

    # ---- gallery .drawio: one page per category
    pages = []
    for n, cat in enumerate(order, 1):
        cells, idn = [], 2
        cells.append(vertex(idn, f"{n}. {CATS[cat]}", f"text;html=1;fontFamily=Helvetica;fontSize=16;fontStyle=1;fontColor={P['navy']};align=left;", 20, 16, 600, 26)); idn += 1
        cols, cw, chh = 8, 112, 118
        for i, ic in enumerate(by_cat[cat]):
            x = 20 + (i % cols) * cw
            y = 60 + (i // cols) * chh
            cells.append(vertex(idn, ic["title"], image_style(ic["svg"]), x + (cw - ICON_PX) / 2, y, ICON_PX, ICON_PX)); idn += 1
        pages.append(f'<diagram id="p{n}" name="{escape(CATS[cat])}"><mxGraphModel grid="0" page="0" math="0" shadow="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>'
                     + "".join(cells) + "</root></mxGraphModel></diagram>")
    with open(os.path.join(ROOT, "gallery", "icon-gallery.drawio"), "w") as fh:
        fh.write('<mxfile host="drawio">' + "".join(pages) + "</mxfile>")

    # ---- preview sheets (full + one per category)
    def sheet(cats, title, fname, cols=10):
        cw, ch, fs = 132, 124, 10.5
        parts, y = [], 54
        parts.append(f'<text x="24" y="34" font-family="Helvetica, Arial, sans-serif" font-size="20" font-weight="bold" fill="{P["ink"]}">{escape(title)}</text>')
        for cat in cats:
            if len(cats) > 1:
                parts.append(f'<text x="24" y="{y + 22}" font-family="Helvetica, Arial, sans-serif" font-size="15" font-weight="bold" fill="{P["navy"]}">{escape(CATS[cat])} ({len(by_cat[cat])})</text>')
                y += 34
            for i, ic in enumerate(by_cat[cat]):
                x = 24 + (i % cols) * cw
                yy = y + (i // cols) * ch
                b64 = base64.b64encode(ic["svg"].encode()).decode()
                parts.append(f'<rect x="{x}" y="{yy}" width="{cw - 10}" height="{ch - 10}" rx="6" fill="#FFFFFF" stroke="#E3E7EA"/>')
                parts.append(f'<image x="{x + (cw - 10 - 68) / 2}" y="{yy + 7}" width="68" height="68" href="data:image/svg+xml;base64,{b64}"/>')
                lines = check_text(f"preview {ic['key']}", ic["title"], fs, cw - 10 - 12, 2 * fs * 1.2 + 1)
                for k, ln in enumerate(lines):
                    ty = yy + 90 + k * fs * 1.2 + (6 if len(lines) == 1 else 0)
                    parts.append(f'<text x="{x + (cw - 10) / 2}" y="{ty:.1f}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="{fs}" fill="{P["ink"]}">{escape(ln)}</text>')
            y += ((len(by_cat[cat]) - 1) // cols + 1) * ch + 10
        W, H = 48 + cols * cw, y + 10
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#F7F8F9"/>'
               + "".join(parts) + "</svg>")
        with open("/tmp/sheet.svg", "w") as fh:
            fh.write(svg)
        subprocess.run(["rsvg-convert", "-z", "1.5", "-o", fname, "/tmp/sheet.svg"], check=True)

    sheet(order, f"Structural digital twin / SHM / remote sensing icons for draw.io ({len(ICONS)} icons)",
          os.path.join(ROOT, "docs", "preview", "all-icons.png"))
    for cat in order:
        sheet([cat], f"{CATS[cat]} ({len(by_cat[cat])} icons)", os.path.join(ROOT, "docs", "preview", SLUG[cat] + ".png"))

    # ---- verify every library entry decodes
    n = 0
    for fn in sorted(os.listdir(os.path.join(ROOT, "libraries"))):
        txt = open(os.path.join(ROOT, "libraries", fn), encoding="utf-8").read()
        entries = json.loads(minidom.parseString(txt).documentElement.firstChild.data)
        for e in entries:
            minidom.parseString(drawio_decompress(e["xml"]))
            n += 1
    for f in ("icons.py", "icons2.py", "build.py"):
        shutil.copy(f, os.path.join(ROOT, "source", f))
    write_repo_files(order, by_cat, len(kit))
    print(f"{len(ICONS)} icons + {len(kit)} figure-kit items; {n} library entries decoded OK")
    for cat in order:
        print(f"  {SLUG[cat]}: {len(by_cat[cat])}")
    print("PROBLEMS:", len(PROBLEMS))
    for p in PROBLEMS:
        print("  ", p)


# ------------------------------------------------------------------ repo files
def write_repo_files(order, by_cat, nkit):
    raw = f"https://raw.githubusercontent.com/{REPO}/main/libraries/"
    def open_link(slugs):
        enc = ";".join("U" + urllib.parse.quote(raw + s + ".xml", safe="") for s in slugs)
        return f"https://app.diagrams.net/?splash=0&clibs={enc}"
    all_slugs = [SLUG[c] for c in order] + [KIT_SLUG]
    rows = "\n".join(f"| {i}. {CATS[c]} | {len(by_cat[c])} | [open]({open_link([SLUG[c]])}) | `libraries/{SLUG[c]}.xml` |"
                     for i, c in enumerate(order, 1))
    rows += f"\n| 9. Figure kit (native shapes) | {nkit} | [open]({open_link([KIT_SLUG])}) | `libraries/{KIT_SLUG}.xml` |"
    total = sum(len(v) for v in by_cat.values())
    readme = f"""# Structural digital twin, SHM and remote-sensing icons for draw.io

![Preview](docs/preview/all-icons.png)

An open library of **{total} vector icons** and **{nkit} figure-layout shapes** for diagrams of
structural health monitoring (SHM), digital twins, remote sensing, NDT, AI/ML analytics,
structural reliability and laboratory testing. Every glyph is original artwork drawn in a single
restrained palette, so figures built from it look like one system.

**[Open all libraries in draw.io]({open_link(all_slugs)})**

## Libraries

| Library | Items | One click | File |
|---|---|---|---|
{rows}

## Use

* **Online:** click a link above (it opens app.diagrams.net with the library in the left panel).
* **Desktop / offline:** *File > Open Library from > Device...* and choose a file in `libraries/`.
* **By URL:** *File > Open Library from > URL...* and paste the raw GitHub URL of a library file.
* Icons drop at 56 x 56 px with their name underneath (9 px Helvetica, wraps within 100 px).
  Delete or edit the label as needed. `svg/` has each icon as a standalone SVG for Inkscape,
  PowerPoint, Word or LaTeX.
* `gallery/icon-gallery.drawio` shows every icon, one page per library.

## Colour roles

| Colour | Hex | Meaning |
|---|---|---|
| Navy | `#2B5683` | structure, execution path |
| Teal | `#23806F` | deciding element, check, model |
| Amber | `#C47A16` | sensing, feedback, loading |
| Rust | `#A9463A` | damage, failure, critical |

## Rebuild or re-colour

```bash
pip install pillow          # rsvg-convert (librsvg) is also needed for previews and checks
python3 source/build.py {REPO}
```

Edit the palette `P` at the top of `source/icons.py` to re-colour everything. The build also
checks that no glyph leaves its 64 x 64 frame and that every label fits its box.

## Licence

* Icons, libraries, previews and documentation: **[CC BY 4.0](LICENSE)**. Use, adapt and
  redistribute, including commercially, with attribution.
* Build scripts in `source/`: **[MIT](LICENSE-CODE)**.

Suggested attribution: *"Icons: Structural DT/SHM icon library for draw.io (CC BY 4.0)"*,
or cite it using [CITATION.cff](CITATION.cff).

## Contributing

Issues and pull requests are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md).

*draw.io is a trademark of JGraph Ltd. This project is independent and not endorsed by JGraph.*
"""
    open(os.path.join(ROOT, "README.md"), "w").write(readme)

    cc = """Creative Commons Attribution 4.0 International (CC BY 4.0)

Copyright (c) 2026 Amirhossein Mohammadi

The icons, draw.io libraries, previews and documentation in this repository are licensed
under the Creative Commons Attribution 4.0 International licence.

You are free to share (copy and redistribute the material in any medium or format) and to
adapt (remix, transform and build upon the material) for any purpose, even commercially,
under the following term: you must give appropriate credit, provide a link to the licence,
and indicate if changes were made.

Full legal code: https://creativecommons.org/licenses/by/4.0/legalcode
"""
    open(os.path.join(ROOT, "LICENSE"), "w").write(cc)
    mit = """MIT License

Copyright (c) 2026 Amirhossein Mohammadi

Permission is hereby granted, free of charge, to any person obtaining a copy of this software
and associated documentation files (the "Software"), to deal in the Software without
restriction, including without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the
Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or
substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING
BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM,
DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
"""
    open(os.path.join(ROOT, "LICENSE-CODE"), "w").write(mit)
    cff = f"""cff-version: 1.2.0
message: "If you use these icons in a publication, please cite them as below."
title: "Structural digital twin, SHM and remote-sensing icons for draw.io"
version: {VERSION}
date-released: 2026-12-03
license: CC-BY-4.0
type: dataset
authors:
  - given-names: "Amirhossein"
    family-names: "Mohammadi"
    # orcid: "https://orcid.org/0000-0000-0000-0000"
repository-code: "https://github.com/{REPO}"
keywords:
  - structural health monitoring
  - digital twin
  - remote sensing
  - draw.io
  - icons
  - structural engineering
"""
    open(os.path.join(ROOT, "CITATION.cff"), "w").write(cff)
    zen = {"title": "Structural digital twin, SHM and remote-sensing icons for draw.io", "upload_type": "image", "image_type": "diagram",
           "description": f"{total} original vector icons and {nkit} figure-layout shapes for draw.io covering structures, components, SHM sensors, remote sensing and NDT, digital-twin platforms, AI analytics, hazards and laboratory testing.",
           "creators": [{"name": "Mohammadi, Amirhossein"}],
           "license": "cc-by-4.0", "keywords": ["structural health monitoring", "digital twin", "remote sensing", "draw.io", "icons"],
           "version": VERSION}
    open(os.path.join(ROOT, ".zenodo.json"), "w").write(json.dumps(zen, indent=2))
    contrib = """# Contributing

* **Request an icon:** open an issue describing the object and where it is used.
* **Add or fix an icon:** add a function decorated with `@icon("<category>", "<Title>")` in
  `source/icons2.py` (64 x 64 viewBox, palette colours only, no text inside glyphs), then run
  `python3 source/build.py` and check that it reports `PROBLEMS: 0`.
* Keep the house style: 1.2-2.6 px strokes, round joins, navy/teal/amber/rust roles, tints
  for fills, no logos or third-party artwork.
* Labels must fit in two lines of 9 px Helvetica within 100 px.
"""
    open(os.path.join(ROOT, "CONTRIBUTING.md"), "w").write(contrib)
    open(os.path.join(ROOT, "CHANGELOG.md"), "w").write(f"# Changelog\n\n## {VERSION} - 2026-12-03\n\n* First public release: {total} icons in 8 libraries plus a {nkit}-item figure kit.\n")
    open(os.path.join(ROOT, ".gitignore"), "w").write("__pycache__/\n*.pyc\n.DS_Store\n")


if __name__ == "__main__":
    main()
