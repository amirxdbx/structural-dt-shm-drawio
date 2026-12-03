"""Structural digital-twin / SHM / remote-sensing icon set.

Original glyphs, 64 x 64 viewBox, palette shared with the ERC-style TikZ figures.
Edit P to re-colour the whole set, then re-run build.py.
"""
import math, random

P = dict(
    ink="#22303A", mute="#66737D", line="#A7B1B8",
    navy="#2B5683", navyM="#9DB4CC", navyT="#EDF2F7",
    teal="#23806F", tealM="#8FC4B9", tealT="#E6F3F0",
    amber="#C47A16", amberM="#E7BE80", amberT="#FCF4E6",
    rust="#A9463A", rustM="#D9A29B", rustT="#F6E8E6",
    conc="#DCE1E5", concT="#F1F3F5", soil="#EFE5D3", soilL="#B9A27E",
    water="#D6E6F2", waterL="#7FA6C6", white="#FFFFFF",
)
c = P  # short alias

ICONS = []
CATS = {
    "structures": "Structures & components",
    "sensors": "SHM sensors",
    "remote": "Remote sensing & NDT",
    "twin": "Digital twin - data & AI",
    "hazards": "Actions, hazards & damage",
    "mechanics": "Mechanics & testing symbols",
}


def icon(cat, title):
    def deco(f):
        ICONS.append(dict(cat=cat, title=title, key=f.__name__, fn=f))
        return f
    return deco


# ---------------------------------------------------------------- primitives
def f2(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def path(d, stroke="none", w=2, fill="none", dash=None, op=None, join="round"):
    s = f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="{join}"'
    if dash:
        s += f' stroke-dasharray="{dash}"'
    if op is not None:
        s += f' opacity="{op}"'
    return s + "/>"


def poly(pts, stroke="none", w=2, fill="none", close=False, dash=None, op=None):
    d = "M" + " L".join(f"{f2(x)} {f2(y)}" for x, y in pts) + (" Z" if close else "")
    return path(d, stroke, w, fill, dash, op)


def rect(x, y, w, h, fill="none", stroke="none", sw=2, rx=0, op=None, dash=None):
    s = f'<rect x="{f2(x)}" y="{f2(y)}" width="{f2(w)}" height="{f2(h)}" rx="{f2(rx)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"'
    if op is not None:
        s += f' opacity="{op}"'
    if dash:
        s += f' stroke-dasharray="{dash}"'
    return s + "/>"


def circ(cx, cy, r, fill="none", stroke="none", sw=2, op=None):
    s = f'<circle cx="{f2(cx)}" cy="{f2(cy)}" r="{f2(r)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"'
    if op is not None:
        s += f' opacity="{op}"'
    return s + "/>"


def ell(cx, cy, rx, ry, fill="none", stroke="none", sw=2, op=None, dash=None):
    s = f'<ellipse cx="{f2(cx)}" cy="{f2(cy)}" rx="{f2(rx)}" ry="{f2(ry)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"'
    if op is not None:
        s += f' opacity="{op}"'
    if dash:
        s += f' stroke-dasharray="{dash}"'
    return s + "/>"


def head(x1, y1, x2, y2, col, size=5):
    """Filled Stealth-like arrowhead with tip at (x2, y2)."""
    dx, dy = x2 - x1, y2 - y1
    n = math.hypot(dx, dy) or 1
    ux, uy = dx / n, dy / n
    px, py = -uy, ux
    b = (x2 - ux * size, y2 - uy * size)
    m = (x2 - ux * size * 0.7, y2 - uy * size * 0.7)
    p1 = (b[0] + px * size * 0.48, b[1] + py * size * 0.48)
    p2 = (b[0] - px * size * 0.48, b[1] - py * size * 0.48)
    return poly([(x2, y2), p1, m, p2], fill=col, close=True)


def arrow(x1, y1, x2, y2, col, w=2, size=5, dash=None, both=False):
    dx, dy = x2 - x1, y2 - y1
    n = math.hypot(dx, dy) or 1
    ux, uy = dx / n, dy / n
    ex, ey = x2 - ux * size * 0.6, y2 - uy * size * 0.6
    sx, sy = (x1 + ux * size * 0.6, y1 + uy * size * 0.6) if both else (x1, y1)
    s = poly([(sx, sy), (ex, ey)], col, w, dash=dash) + head(x1, y1, x2, y2, col, size)
    if both:
        s += head(x2, y2, x1, y1, col, size)
    return s


def ground(x1, x2, y, col=None, step=5, h=3.2):
    col = col or c["mute"]
    s = poly([(x1, y), (x2, y)], c["ink"], 1.8)
    x = x1 + 1.5
    while x < x2 - 1:
        s += poly([(x, y + h), (x + h, y)], col, 1.1)
        x += step
    return s


def iso(x, y, z, ox=32, oy=40, s=1.0):
    return (ox + (x - y) * 0.866 * s, oy + (x + y) * 0.5 * s - z * s)


def wave_path(x0, x1, y, amp, n, damp=0.0, pts=80):
    out = []
    for i in range(pts + 1):
        t = i / pts
        x = x0 + (x1 - x0) * t
        out.append((x, y - amp * math.exp(-damp * t) * math.sin(2 * math.pi * n * t)))
    return out


def axes(x0=10, y0=54, x1=58, y1=8, col=None):
    col = col or c["ink"]
    return arrow(x0, y0, x1, y0, col, 1.8, 4.5) + arrow(x0, y0, x0, y1, col, 1.8, 4.5)


def sensor_dot(x, y, r=2.6):
    return circ(x, y, r, c["amber"], c["white"], 1.1)


def arcs(x, y, r0, n, a0, a1, col, w=1.6, gap=4.5, op_step=0.22):
    """Concentric signal arcs centred on (x, y) between angles a0..a1 (deg, SVG y-down)."""
    s = ""
    for i in range(n):
        r = r0 + i * gap
        p0 = (x + r * math.cos(math.radians(a0)), y + r * math.sin(math.radians(a0)))
        p1 = (x + r * math.cos(math.radians(a1)), y + r * math.sin(math.radians(a1)))
        large = 1 if (a1 - a0) % 360 > 180 else 0
        s += path(f"M{f2(p0[0])} {f2(p0[1])} A{f2(r)} {f2(r)} 0 {large} 1 {f2(p1[0])} {f2(p1[1])}",
                  col, w, op=max(0.35, 1 - i * op_step))
    return s


def mini_building(x, y, w, h, floors=3, fill=None, stroke=None):
    fill = fill or c["navyT"]
    stroke = stroke or c["navy"]
    s = rect(x, y, w, h, fill, stroke, 1.8, 1)
    for k in range(1, floors):
        yy = y + h * k / floors
        s += poly([(x, yy), (x + w, yy)], stroke, 1.2)
    return s


def mini_satellite(x, y, s=1.0, col=None):
    col = col or c["navy"]
    out = rect(x - 3 * s, y - 3 * s, 6 * s, 6 * s, c["white"], c["ink"], 1.3, 0.8)
    out += rect(x - 11 * s, y - 2.2 * s, 7 * s, 4.4 * s, col, "none", 0)
    out += rect(x + 4 * s, y - 2.2 * s, 7 * s, 4.4 * s, col, "none", 0)
    return out


# ======================================================== STRUCTURES (navy)
@icon("structures", "Frame building")
def frame_building():
    s = rect(10, 11, 44, 45, c["navyT"])
    s += poly([(12, 56), (12, 12)], c["navy"], 3.2) + poly([(32, 56), (32, 12)], c["navy"], 3.2)
    s += poly([(52, 56), (52, 12)], c["navy"], 3.2)
    for y in (12, 27, 42):
        s += poly([(9, y), (55, y)], c["navy"], 3.4)
    s += ground(4, 60, 57.5)
    return s


@icon("structures", "High-rise building")
def high_rise():
    s = rect(20, 6, 24, 51, c["navyT"], c["navy"], 2, 1.5)
    for i in range(7):
        for j in range(3):
            s += rect(23.5 + j * 6.4, 10 + i * 6.4, 3.8, 3.6, c["navyM"])
    s += rect(29, 51, 6, 6, c["navy"])
    s += ground(4, 60, 57.5)
    return s


@icon("structures", "Isometric building")
def iso_building():
    W, D, H = 18, 14, 30
    o = dict(ox=30, oy=40)
    top = [iso(0, 0, H, **o), iso(W, 0, H, **o), iso(W, D, H, **o), iso(0, D, H, **o)]
    left = [iso(0, D, 0, **o), iso(W, D, 0, **o), iso(W, D, H, **o), iso(0, D, H, **o)]
    right = [iso(W, 0, 0, **o), iso(W, D, 0, **o), iso(W, D, H, **o), iso(W, 0, H, **o)]
    s = poly(left, c["navy"], 1.8, c["navyT"], True) + poly(right, c["navy"], 1.8, c["navyM"], True)
    s += poly(top, c["navy"], 1.8, c["white"], True)
    for z in (10, 20):
        s += poly([iso(0, D, z, **o), iso(W, D, z, **o), iso(W, 0, z, **o)], c["navy"], 1.2)
    for x in (6, 12):
        s += poly([iso(x, D, 0, **o), iso(x, D, H, **o)], c["navy"], 0.9, op=0.6)
    for y in (5, 9.5):
        s += poly([iso(W, y, 0, **o), iso(W, y, H, **o)], c["white"], 0.9, op=0.8)
    return s


@icon("structures", "Girder bridge")
def girder_bridge():
    s = rect(10, 46, 44, 12, c["water"])
    s += path("M12 50 q4 -2 8 0 t8 0 t8 0 t8 0 t8 0", c["waterL"], 1.2)
    s += poly([(2, 30), (10, 30), (12, 58), (2, 58)], c["mute"], 1.5, c["conc"], True)
    s += poly([(62, 30), (54, 30), (52, 58), (62, 58)], c["mute"], 1.5, c["conc"], True)
    for x in (24, 40):
        s += rect(x - 2.5, 33, 5, 25, c["navyM"], c["navy"], 1.5)
        s += rect(x - 5, 31, 10, 3, c["navy"])
    s += rect(3, 24, 58, 7, c["navy"], rx=1)
    s += poly([(3, 23), (61, 23)], c["ink"], 1.2)
    return s


@icon("structures", "Cable-stayed bridge")
def cable_stayed():
    s = rect(2, 48, 60, 10, c["water"])
    s += path("M4 52 q4 -2 8 0 t8 0 t8 0 t8 0 t8 0 t8 0 t8 0", c["waterL"], 1.2)
    for top, xs in ((12, (8, 56)), (15.5, (14, 50)), (19, (20, 44))):
        for x in xs:
            s += poly([(32, top), (x, 39)], c["navyM"], 1.3)
    s += poly([(32, 6), (32, 56)], c["navy"], 4)
    s += rect(2, 38, 60, 5, c["navy"], rx=1)
    return s


@icon("structures", "Arch bridge")
def arch_bridge():
    s = rect(10, 50, 44, 8, c["water"])
    s += poly([(2, 27), (10, 27), (10, 58), (2, 58)], c["mute"], 1.5, c["conc"], True)
    s += poly([(62, 27), (54, 27), (54, 58), (62, 58)], c["mute"], 1.5, c["conc"], True)
    for x in (14, 20, 26, 38, 44, 50):
        t = (x - 8) / 48
        y = 52 * (1 - 2 * t + 2 * t * t)
        s += poly([(x, y), (x, 27)], c["navyM"], 1.8)
    s += path("M8 52 Q32 0 56 52", c["navy"], 3.6)
    s += rect(3, 21, 58, 6, c["navy"], rx=1)
    return s


@icon("structures", "Wind turbine")
def wind_turbine():
    s = poly([(29.5, 58), (34.5, 58), (33, 25), (31, 25)], c["navy"], 1.5, c["navyT"], True)
    s += rect(28, 19.5, 11, 6, c["white"], c["navy"], 1.6, 1.5)
    blade = "M0 0 C3.4 -6 3.2 -15 0.4 -21 C-1.6 -14 -1.8 -6 0 0 Z"
    for a in (0, 120, 240):
        s += f'<g transform="translate(29 22.5) rotate({a})">' + path(blade, c["navy"], 1.4, c["white"]) + "</g>"
    s += circ(29, 22.5, 2.4, c["navy"])
    s += ground(14, 50, 58.5)
    return s


@icon("structures", "Tunnel")
def tunnel():
    s = rect(4, 8, 56, 50, c["soil"], rx=2)
    rnd = random.Random(3)
    for _ in range(26):
        x, y = rnd.uniform(7, 57), rnd.uniform(11, 55)
        if math.hypot(x - 32, y - 36) > 22:
            s += circ(x, y, 0.9, c["soilL"])
    s += path("M14 58 V36 A18 18 0 0 1 50 36 V58", c["navy"], 4, c["white"])
    s += path("M18 58 V37 A14 14 0 0 1 46 37 V58", c["navyM"], 1.2, dash="2 2")
    s += poly([(14, 52), (50, 52)], c["mute"], 1.4)
    return s


@icon("structures", "Gravity dam")
def gravity_dam():
    s = rect(3, 18, 19, 38, c["water"])
    s += path("M4 22 q3 -2 6 0 t6 0 t5 0", c["waterL"], 1.2)
    s += path("M4 30 q3 -2 6 0 t6 0 t5 0", c["waterL"], 1.0, op=0.7)
    s += poly([(21, 8), (30, 8), (52, 56), (21, 56)], c["navy"], 2, c["conc"], True)
    s += poly([(24, 20), (24, 50)], c["navyM"], 1.2, dash="2 2")
    s += rect(54, 49, 8, 7, c["water"])
    s += ground(2, 62, 57)
    return s


@icon("structures", "Offshore jacket")
def offshore_jacket():
    s = rect(2, 26, 60, 32, c["water"], op=0.85)
    s += path("M2 26 q4 -2 8 0 t8 0 t8 0 t8 0 t8 0 t8 0 t8 0 t4 0", c["waterL"], 1.3)
    lx = lambda y: 26 - (y - 18) * 6 / 40
    rx = lambda y: 38 + (y - 18) * 6 / 40
    lv = (18, 31, 44, 58)
    for a, b in zip(lv[:-1], lv[1:]):
        s += poly([(lx(a), a), (rx(b), b)], c["navyM"], 1.4) + poly([(rx(a), a), (lx(b), b)], c["navyM"], 1.4)
        s += poly([(lx(b), b), (rx(b), b)], c["navyM"], 1.2)
    s += poly([(26, 18), (20, 58)], c["navy"], 2.6) + poly([(38, 18), (44, 58)], c["navy"], 2.6)
    s += rect(16, 12, 32, 6, c["navy"], rx=1)
    s += rect(20, 5, 12, 7, c["white"], c["navy"], 1.5) + poly([(42, 12), (42, 4)], c["navy"], 1.6)
    s += poly([(2, 58), (62, 58)], c["soilL"], 1.8)
    return s


@icon("structures", "RC beam cross-section")
def rc_section():
    s = rect(18, 7, 28, 50, c["conc"], c["ink"], 2, 1)
    s += rect(22, 11, 20, 42, "none", c["navy"], 1.5, 3)
    for x in (25.5, 32, 38.5):
        s += circ(x, 49, 2.8, c["navy"])
    for x in (25.5, 38.5):
        s += circ(x, 15, 2.2, c["navy"])
    return s


@icon("structures", "Reinforced beam (elevation)")
def rc_beam_elev():
    s = rect(4, 20, 56, 22, c["conc"], c["ink"], 2, 1)
    for x in range(10, 58, 5):
        s += poly([(x, 23), (x, 39)], c["navyM"], 1.2)
    s += poly([(6, 37.5), (58, 37.5)], c["navy"], 2.6) + poly([(6, 24.5), (58, 24.5)], c["navy"], 1.8)
    s += poly([(10, 42), (6, 49), (14, 49)], c["ink"], 1.6, c["white"], True)
    s += poly([(54, 42), (50, 47.5), (58, 47.5)], c["ink"], 1.6, c["white"], True)
    s += circ(51.5, 49.5, 1.6, c["white"], c["ink"], 1.2) + circ(56.5, 49.5, 1.6, c["white"], c["ink"], 1.2)
    s += ground(3, 17, 51.5, step=4, h=2.5) + ground(47, 61, 51.5, step=4, h=2.5)
    return s


@icon("structures", "Steel I-section")
def i_section():
    d = "M14 10 H50 V17 H35.5 V47 H50 V54 H14 V47 H28.5 V17 H14 Z"
    return path(d, c["navy"], 2, c["navyT"], join="miter")


@icon("structures", "Truss")
def truss():
    xb = [6, 19, 32, 45, 58]
    xt = [19, 32, 45]
    s = ""
    for x in xt:
        s += poly([(x, 22), (x, 44)], c["navyM"], 1.6)
    s += poly([(19, 22), (32, 44)], c["navyM"], 1.6) + poly([(45, 22), (32, 44)], c["navyM"], 1.6)
    s += poly([(6, 44), (19, 22), (45, 22), (58, 44)], c["navy"], 2.6)
    s += poly([(6, 44), (58, 44)], c["navy"], 2.6)
    for x in xb:
        s += circ(x, 44, 1.6, c["white"], c["navy"], 1.2)
    for x in xt:
        s += circ(x, 22, 1.6, c["white"], c["navy"], 1.2)
    s += poly([(6, 45.5), (2.5, 51), (9.5, 51)], c["ink"], 1.4, c["white"], True)
    s += poly([(58, 45.5), (54.5, 50), (61.5, 50)], c["ink"], 1.4, c["white"], True)
    s += circ(56, 51.5, 1.3, c["white"], c["ink"], 1) + circ(60, 51.5, 1.3, c["white"], c["ink"], 1)
    return s


@icon("structures", "Pile foundation")
def pile_foundation():
    s = rect(2, 30, 60, 13, c["soil"]) + rect(2, 43, 60, 17, "#E6D8BF")
    s += poly([(2, 43), (62, 43)], c["soilL"], 1, dash="3 2")
    s += rect(21, 33, 5, 25, c["conc"], c["navy"], 1.6) + rect(38, 33, 5, 25, c["conc"], c["navy"], 1.6)
    s += rect(16, 25, 32, 9, c["conc"], c["navy"], 1.8, 1)
    s += rect(28, 6, 8, 19, c["navyT"], c["navy"], 1.8)
    s += poly([(2, 30), (62, 30)], c["ink"], 1.8)
    return s


@icon("structures", "Sandwich panel")
def sandwich_panel():
    s = poly([(6, 22), (16, 14), (58, 14), (48, 22)], c["navy"], 1.4, c["navyT"], True)
    s += poly([(48, 22), (58, 14), (58, 17), (48, 25)], c["navy"], 1.2, c["navyM"], True)
    s += poly([(48, 25), (58, 17), (58, 29), (48, 37)], c["amber"], 1.2, c["amberM"], True)
    s += poly([(48, 37), (58, 29), (58, 32), (48, 40)], c["navy"], 1.2, c["navyM"], True)
    s += rect(6, 22, 42, 3, c["navy"]) + rect(6, 37, 42, 3, c["navy"])
    s += rect(6, 25, 42, 12, c["amberT"], c["amber"], 1.2)
    for x in range(10, 48, 4):
        s += poly([(x, 25.5), (x, 36.5)], c["amber"], 0.9, op=0.7)
    s += poly([(6, 40), (48, 40)], c["navy"], 1.2)
    return s


@icon("structures", "Reinforcing bars")
def rebars():
    s = ""
    for dy, fill, rib in ((-8, c["navy"], c["navyM"]), (8, c["teal"], c["tealM"])):
        g = f'<g transform="translate(32 {32 + dy}) rotate(-24)">'
        g += rect(-27, -3.6, 54, 7.2, fill, rx=3.6)
        for x in range(-23, 25, 4):
            g += poly([(x, -3.6), (x + 2, 3.6)], rib, 1.2)
        s += g + "</g>"
    return s


@icon("structures", "SFRC specimen")
def sfrc_specimen():
    s = rect(16, 12, 32, 42, c["conc"])
    s += ell(32, 54, 16, 5, c["conc"], c["ink"], 2)
    s += rect(16, 12, 32, 42, c["conc"])
    s += poly([(16, 12), (16, 54)], c["ink"], 2) + poly([(48, 12), (48, 54)], c["ink"], 2)
    rnd = random.Random(7)
    for _ in range(16):
        x, y, a = rnd.uniform(21, 43), rnd.uniform(20, 52), rnd.uniform(0, math.pi)
        s += poly([(x - 3 * math.cos(a), y - 3 * math.sin(a)), (x + 3 * math.cos(a), y + 3 * math.sin(a))], c["ink"], 1.1)
    s += ell(32, 12, 16, 5, c["concT"], c["ink"], 2)
    return s


@icon("structures", "Masonry wall")
def masonry_wall():
    s = ""
    for r in range(6):
        y = 10 + r * 7.5
        off = 0 if r % 2 == 0 else -7
        x = 6 + off
        while x < 58:
            x0, x1 = max(x, 6), min(x + 13, 58)
            s += rect(x0 + 0.6, y + 0.6, x1 - x0 - 1.2, 6.3, c["rustT"], c["rust"], 1.1, 0.8)
            x += 14
    s += ground(3, 61, 56)
    return s


# =========================================================== SHM SENSORS
@icon("sensors", "Accelerometer")
def accelerometer():
    s = rect(13, 50, 30, 4, c["mute"], rx=1)
    s += rect(16, 27, 24, 23, c["amberT"], c["amber"], 2, 3)
    s += circ(28, 38.5, 5, c["amber"])
    s += path("M40 36 C50 36 48 50 60 50", c["ink"], 2)
    s += arrow(18, 16, 38, 16, c["ink"], 1.6, 4.5, both=True)
    return s


@icon("sensors", "Foil strain gauge")
def strain_gauge():
    s = rect(10, 10, 44, 36, c["amberT"], c["amber"], 1.6, 2)
    d = "M18 38"
    x, up = 18, True
    while x < 46:
        d += f" V{16 if up else 38} H{x + 4}"
        x += 4
        up = not up
    d += " V38"
    s += path(d, c["amber"], 1.5)
    s += rect(19, 39, 9, 5, c["amber"], rx=1) + rect(36, 39, 9, 5, c["amber"], rx=1)
    s += poly([(23.5, 44), (23.5, 58)], c["ink"], 1.6) + poly([(40.5, 44), (40.5, 58)], c["ink"], 1.6)
    return s


@icon("sensors", "Optical fibre (FBG)")
def fbg():
    s = rect(4, 30, 56, 9, c["concT"], c["mute"], 1.4, 4.5)
    s += poly([(5, 34.5), (59, 34.5)], c["amber"], 1.6)
    for x in range(26, 39, 2):
        s += poly([(x, 31.5), (x, 37.5)], c["ink"], 1.1)
    s += poly(wave_path(6, 22, 22, 3, 2.5), c["amber"], 1.5) + head(20, 22, 26, 22, c["amber"], 4.5)
    s += arrow(30, 47, 14, 47, c["amber"], 1.5, 4.5, dash="2.6 1.6")
    s += path("M38 22 H42 Q43.5 22 44 14 Q44.5 22 46 22 H50", c["amber"], 1.5)
    return s


@icon("sensors", "LVDT (displacement)")
def lvdt():
    s = rect(5, 24, 34, 15, c["amberT"], c["amber"], 2, 2)
    for x in range(10, 36, 3):
        s += poly([(x, 26.5), (x, 36.5)], c["amber"], 1, op=0.75)
    s += rect(39, 29, 15, 5, c["mute"], rx=1) + circ(56, 31.5, 2.8, c["ink"])
    s += path("M5 31.5 C1 31.5 2 46 8 46", c["ink"], 1.8)
    s += arrow(40, 48, 60, 48, c["ink"], 1.5, 4.5, both=True)
    return s


@icon("sensors", "Tiltmeter / inclinometer")
def tiltmeter():
    s = rect(10, 50, 44, 5, c["mute"], rx=1)
    s += path("M12 46 A20 20 0 0 1 52 46 Z", c["amber"], 2, c["amberT"])
    for a in range(200, 341, 20):
        r1, r2 = 17, 20
        s += poly([(32 + r1 * math.cos(math.radians(a)), 46 + r1 * math.sin(math.radians(a))),
                   (32 + r2 * math.cos(math.radians(a)), 46 + r2 * math.sin(math.radians(a)))], c["amber"], 1.2)
    s += poly([(18, 46), (46, 46)], c["mute"], 1.2, dash="2 2")
    a = math.radians(-28)
    s += poly([(32, 46), (32 + 17 * math.cos(a), 46 + 17 * math.sin(a))], c["ink"], 2.2)
    s += path("M42 46 A10 10 0 0 0 40.8 41.3", c["rust"], 1.4)
    s += circ(32, 46, 2.4, c["ink"])
    return s


@icon("sensors", "Temperature sensor")
def thermometer():
    s = rect(26, 7, 12, 40, c["white"], c["ink"], 2, 6)
    s += circ(32, 50, 8.5, c["amber"], c["ink"], 2)
    s += rect(29.5, 22, 5, 26, c["amber"], rx=2.5)
    for y in range(13, 44, 5):
        s += poly([(40, y), (44, y)], c["mute"], 1.3)
    return s


@icon("sensors", "Acoustic emission sensor")
def acoustic_emission():
    s = rect(4, 40, 56, 19, c["conc"], rx=1) + poly([(4, 40), (60, 40)], c["ink"], 1.6)
    s += path("M40 59 L42 54 L38.5 50 L41.5 46", c["ink"], 1.6)
    s += arcs(41.5, 46, 4, 3, 200, 270, c["amber"], 1.4, 4.5)
    s += rect(14, 28, 14, 12, c["amber"], rx=2)
    s += rect(13, 38.5, 16, 2, c["ink"], rx=0.8)
    s += path("M21 28 C21 18 30 16 34 8", c["ink"], 1.8)
    return s


@icon("sensors", "Crack meter")
def crack_meter():
    s = rect(4, 14, 56, 38, c["conc"], rx=1.5)
    s += path("M33 14 L31 22 L34 28 L30.5 36 L33 44 L31 52", c["ink"], 2)
    s += circ(15, 33, 3, c["ink"]) + circ(49, 33, 3, c["ink"])
    s += rect(15, 29.5, 34, 7, c["amberT"], c["amber"], 1.5, 1)
    for x in range(19, 47, 3):
        s += poly([(x, 29.5), (x, 32 if x % 2 else 33.5)], c["amber"], 1)
    return s


@icon("sensors", "Load cell")
def load_cell():
    s = rect(14, 27, 36, 20, c["amberT"])
    s += ell(32, 47, 18, 5, c["amberT"], c["amber"], 2)
    s += rect(14, 27, 36, 20, c["amberT"])
    s += poly([(14, 27), (14, 47)], c["amber"], 2) + poly([(50, 27), (50, 47)], c["amber"], 2)
    s += ell(32, 27, 18, 5, c["white"], c["amber"], 2) + ell(32, 27, 5, 1.6, c["amber"])
    s += path("M50 40 C56 40 56 52 62 52", c["ink"], 1.8)
    s += arrow(32, 4, 32, 21, c["amber"], 2.4, 6)
    return s


@icon("sensors", "Wireless sensor node")
def wireless_node():
    s = rect(15, 30, 30, 24, c["amberT"], c["amber"], 2, 3)
    s += circ(22, 37, 2, c["teal"]) + rect(20, 44, 20, 5, c["white"], c["amber"], 1, 1)
    s += poly([(38, 30), (38, 16)], c["ink"], 2) + circ(38, 14.5, 2.2, c["ink"])
    s += arcs(38, 14.5, 6, 3, -60, 0, c["amber"], 1.6, 4.5)
    s += arcs(38, 14.5, 6, 3, 180, 240, c["amber"], 1.6, 4.5)
    return s


@icon("sensors", "Data logger / DAQ")
def daq():
    s = rect(6, 14, 52, 34, c["white"], c["ink"], 2, 3)
    s += rect(11, 19, 26, 16, c["navyT"], rx=1.5)
    s += poly(wave_path(13, 35, 27, 5, 2.5, 1.5), c["navy"], 1.4)
    for i in range(5):
        x = 13 + i * 6
        s += circ(x, 41.5, 2, c["white"], c["ink"], 1.3)
        s += path(f"M{x} 43.5 C{x} 50 {x + 1} 52 {x + 1} 60", c["mute"], 1.1)
    s += circ(47, 23, 2.2, c["teal"]) + rect(42, 30, 11, 3, c["mute"], rx=1) + rect(42, 37, 11, 3, c["mute"], rx=1)
    return s


@icon("sensors", "Camera (vision / DIC)")
def camera_dic():
    s = rect(44, 16, 16, 34, c["white"], c["mute"], 1.2)
    rnd = random.Random(11)
    for _ in range(40):
        s += circ(rnd.uniform(46, 58), rnd.uniform(18, 48), rnd.uniform(0.5, 1.3), c["ink"])
    s += poly([(28, 28), (44, 17)], c["amber"], 1, dash="2 2") + poly([(28, 40), (44, 49)], c["amber"], 1, dash="2 2")
    s += rect(4, 24, 24, 20, c["white"], c["ink"], 2, 3) + rect(8, 20, 8, 4, c["ink"], rx=1)
    s += circ(17, 34, 7, c["navyT"], c["ink"], 2) + circ(17, 34, 3, c["navy"])
    return s


@icon("sensors", "PZT patch (guided waves)")
def pzt_patch():
    s = poly([(4, 40), (22, 26), (60, 26), (42, 40)], c["ink"], 1.6, c["conc"], True)
    s += poly([(4, 40), (42, 40), (42, 44), (4, 44)], c["ink"], 1.4, c["concT"], True)
    s += poly([(42, 40), (60, 26), (60, 30), (42, 44)], c["ink"], 1.4, c["line"], True)
    for i, (rx, ry) in enumerate(((9, 3.6), (14, 5.6), (19, 7.6))):
        s += ell(32, 33, rx, ry, "none", c["amber"], 1.3, op=1 - i * 0.25)
    s += poly([(28, 34.5), (31.5, 31.5), (36, 31.5), (32.5, 34.5)], c["ink"], 1, c["amber"], True)
    s += path("M34 31.5 C36 22 30 16 36 8", c["ink"], 1.6)
    return s


@icon("sensors", "Ultrasonic pulse velocity")
def upv():
    s = rect(18, 12, 28, 40, c["conc"], c["ink"], 2, 1)
    rnd = random.Random(5)
    for _ in range(14):
        s += circ(rnd.uniform(21, 43), rnd.uniform(15, 49), rnd.uniform(0.8, 1.8), c["line"])
    s += rect(8, 25, 10, 14, c["amber"], rx=2) + rect(46, 25, 10, 14, c["amber"], rx=2)
    s += arrow(20, 32, 44, 32, c["ink"], 1.5, 4.5, dash="2.6 1.6")
    s += path("M8 32 C3 32 4 46 2 52", c["ink"], 1.6) + path("M56 32 C61 32 60 46 62 52", c["ink"], 1.6)
    return s


@icon("sensors", "Anemometer")
def anemometer():
    s = poly([(32, 24), (32, 58)], c["ink"], 2.2) + rect(26, 56, 12, 3, c["mute"], rx=1)
    for x2, y2 in ((12, 22), (52, 22), (32, 13)):
        s += poly([(32, 21), (x2, y2)], c["ink"], 1.6)
    s += path("M6.5 22 A5.5 5.5 0 0 0 17.5 22 Z", c["amber"], 1.4, c["amberT"])
    s += path("M46.5 22 A5.5 5.5 0 0 1 57.5 22 Z", c["amber"], 1.4, c["amberT"])
    s += path("M28.5 13 A3.5 3.5 0 0 0 35.5 13 Z", c["amber"], 1.2, c["amberT"])
    s += circ(32, 21, 2.6, c["ink"])
    return s


@icon("sensors", "Embedded sensor")
def embedded_sensor():
    s = rect(6, 18, 52, 38, c["conc"], c["ink"], 2, 1)
    for x in (16, 32, 48):
        s += circ(x, 46, 3.2, c["navy"])
    s += rect(22, 28, 18, 7, c["amber"], rx=3.5)
    s += path("M40 31.5 C48 31.5 46 18 52 10", c["ink"], 1.8)
    s += circ(52, 10, 1.8, c["ink"])
    return s


@icon("sensors", "Instrumented building")
def instrumented_building():
    s = rect(14, 18, 28, 39, c["navyT"], c["navy"], 1.8, 1)
    for y in (31, 44):
        s += poly([(14, y), (42, y)], c["navy"], 1.4)
    for x, y in ((14, 18), (42, 18), (14, 31), (42, 31), (14, 44), (42, 44), (28, 57)):
        s += sensor_dot(x, y)
    s += arcs(42, 18, 5, 3, -80, -10, c["amber"], 1.5, 4.5)
    s += ground(4, 60, 57.5)
    return s


@icon("sensors", "Instrumented bridge")
def instrumented_bridge():
    s = rect(2, 46, 60, 12, c["water"])
    for x in (22, 42):
        s += rect(x - 2.5, 34, 5, 24, c["navyM"], c["navy"], 1.4)
    s += rect(2, 28, 60, 6, c["navy"], rx=1)
    for x in (8, 15, 32, 49, 56):
        s += sensor_dot(x, 31)
    s += arcs(32, 24, 4, 3, 210, 330, c["amber"], 1.5, 4.5)
    return s


@icon("sensors", "Weigh-in-motion")
def weigh_in_motion():
    s = rect(2, 44, 60, 6, c["conc"], rx=1)
    s += rect(24, 44, 16, 3, c["amber"])
    s += rect(8, 22, 30, 16, c["navyT"], c["navy"], 1.6, 1.5)
    s += path("M38 38 V27 H47 L53 32 V38 Z", c["navy"], 1.6, c["navy"])
    s += rect(41.5, 29, 5, 4, c["white"])
    for x in (15, 30, 47):
        s += circ(x, 40, 4, c["ink"]) + circ(x, 40, 1.5, c["white"])
    s += arrow(30, 52, 30, 60, c["amber"], 1.8, 4.5)
    return s


# =================================================== REMOTE SENSING & NDT
@icon("remote", "SAR satellite")
def sar_satellite():
    s = poly([(32, 26), (16, 56), (48, 56)], fill=c["amber"], close=True, op=0.15)
    s += poly([(32, 26), (16, 56)], c["amber"], 1.2, dash="2.6 1.6") + poly([(32, 26), (48, 56)], c["amber"], 1.2, dash="2.6 1.6")
    s += rect(3, 11, 19, 11, c["navy"], rx=0.8) + rect(42, 11, 19, 11, c["navy"], rx=0.8)
    for x in (8, 12.5, 17):
        s += poly([(x, 11), (x, 22)], c["navyM"], 0.9) + poly([(x + 39, 11), (x + 39, 22)], c["navyM"], 0.9)
    s += poly([(3, 16.5), (22, 16.5)], c["navyM"], 0.9) + poly([(42, 16.5), (61, 16.5)], c["navyM"], 0.9)
    s += rect(24, 8, 16, 16, c["white"], c["ink"], 1.8, 1.5)
    s += path("M26 24 Q32 30 38 24", c["ink"], 1.6, c["navyT"])
    s += mini_building(27, 47, 10, 10, 2)
    s += poly([(6, 57), (58, 57)], c["ink"], 1.8)
    return s


@icon("remote", "InSAR deformation map")
def insar_map():
    s = '<defs><clipPath id="cl"><rect x="6" y="6" width="52" height="52" rx="3"/></clipPath></defs>'
    s += '<g clip-path="url(#cl)">' + rect(6, 6, 52, 52, c["navyT"])
    cols = [c["navy"], c["navyM"], c["tealM"], c["teal"], c["amberM"], c["amber"], c["rustM"], c["rust"]]
    for i, r in enumerate(range(34, 2, -4)):
        s += ell(34, 30, r * 1.15, r * 0.8, cols[i % len(cols)], op=0.85)
    s += "</g>" + rect(6, 6, 52, 52, "none", c["ink"], 1.6, 3)
    return s


@icon("remote", "UAV / drone")
def drone():
    s = poly([(32, 44), (18, 60)], c["amber"], 1.1, dash="2.6 1.6") + poly([(32, 44), (46, 60)], c["amber"], 1.1, dash="2.6 1.6")
    s += poly([(8, 30), (56, 30)], c["ink"], 2.2)
    for x in (10, 54):
        s += poly([(x, 30), (x, 24)], c["ink"], 2) + ell(x, 22.5, 9, 2, c["navyM"], c["navy"], 1.2)
    for x in (20, 44):
        s += ell(x, 20, 6, 1.4, c["navyT"], c["navyM"], 1)
    s += rect(23, 26, 18, 11, c["navy"], rx=3)
    s += poly([(26, 37), (22, 45)], c["ink"], 1.6) + poly([(38, 37), (42, 45)], c["ink"], 1.6)
    s += poly([(19, 45), (25, 45)], c["ink"], 1.6) + poly([(39, 45), (45, 45)], c["ink"], 1.6)
    s += circ(32, 41, 3, c["ink"])
    return s


@icon("remote", "Terrestrial laser scanner")
def laser_scanner():
    s = ""
    for y in (8, 19, 30, 41):
        s += poly([(24, 28), (58, y)], c["amber"], 1, op=0.8) + circ(58, y, 1.6, c["amber"])
    s += poly([(20, 40), (10, 60)], c["ink"], 1.8) + poly([(20, 40), (20, 60)], c["ink"], 1.8) + poly([(20, 40), (30, 60)], c["ink"], 1.8)
    s += rect(14, 37, 12, 4, c["mute"], rx=1)
    s += rect(13, 16, 14, 22, c["white"], c["ink"], 2, 3)
    s += rect(16, 23, 8, 9, c["navy"], rx=1)
    return s


@icon("remote", "Point cloud")
def point_cloud():
    rnd = random.Random(21)
    W, D, H = 20, 14, 26
    o = dict(ox=29.5, oy=37, s=1.25)
    pts = []
    for _ in range(330):
        f = rnd.random()
        if f < 0.47:
            p = (rnd.uniform(0, W), D, rnd.uniform(0, H))
        elif f < 0.86:
            p = (W, rnd.uniform(0, D), rnd.uniform(0, H))
        else:
            p = (rnd.uniform(0, W), rnd.uniform(0, D), H)
        pts.append(p)
    pts.sort(key=lambda p: p[2])
    cols = [c["navy"], c["teal"], c["amber"]]
    s = ""
    for a, b in (((0, D, 0), (W, D, 0)), ((W, D, 0), (W, 0, 0)), ((W, D, 0), (W, D, H)), ((0, D, 0), (0, D, H)),
                 ((W, 0, 0), (W, 0, H)), ((0, D, H), (W, D, H)), ((W, D, H), (W, 0, H)), ((0, D, H), (0, 0, H)), ((0, 0, H), (W, 0, H))):
        s += poly([iso(*a, **o), iso(*b, **o)], c["line"], 0.8, dash="1.5 1.5")
    for x, y, z in pts:
        X, Y = iso(x, y, z, **o)
        k = min(2, int(3 * z / (H + 0.01)))
        s += circ(X, Y, 0.85, cols[k])
    return s


@icon("remote", "GNSS receiver")
def gnss():
    s = mini_building(14, 44, 26, 14, 2)
    s += poly([(27, 32), (27, 44)], c["ink"], 2)
    s += ell(27, 30, 12, 3.6, c["white"], c["ink"], 1.8) + ell(27, 30, 7, 2, "none", c["mute"], 1) + ell(27, 28.5, 3, 1.3, c["ink"])
    s += poly([(50, 14), (29, 27)], c["amber"], 1.2, dash="2.6 1.6") + poly([(48, 5), (30, 26)], c["amber"], 1.2, dash="2.6 1.6")
    s += mini_satellite(51, 12, 0.85)
    s += poly([(4, 58), (60, 58)], c["ink"], 1.8)
    return s


@icon("remote", "Ground-penetrating radar")
def gpr():
    s = rect(2, 30, 60, 29, c["soil"])
    s += circ(31, 47, 3.2, c["navy"])
    s += path("M12 57 C19 42 25 40.5 31 40.5 C37 40.5 43 42 50 57", c["amber"], 1.8)
    s += arcs(31, 30, 4, 2, 50, 130, c["amber"], 1.3, 4.5)
    s += poly([(2, 30), (62, 30)], c["ink"], 1.8)
    s += rect(19, 18, 24, 9, c["navy"], rx=2) + poly([(40, 18), (52, 6)], c["ink"], 2)
    s += circ(23, 28, 2.6, c["ink"]) + circ(39, 28, 2.6, c["ink"])
    return s


@icon("remote", "Infrared thermography")
def thermography():
    s = '<defs><radialGradient id="hot" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="%s"/><stop offset="0.45" stop-color="%s"/><stop offset="1" stop-color="%s" stop-opacity="0"/></radialGradient></defs>' % (c["rust"], c["amber"], c["amberM"])
    s += rect(36, 8, 24, 48, c["navyT"], c["navy"], 1.6, 1)
    s += ell(48, 30, 9, 11, "url(#hot)")
    s += poly([(24, 28), (36, 10)], c["amber"], 1.1, dash="2.6 1.6") + poly([(24, 38), (36, 54)], c["amber"], 1.1, dash="2.6 1.6")
    s += rect(4, 25, 20, 16, c["white"], c["ink"], 2, 3) + circ(18, 33, 4.5, c["rust"], c["ink"], 1.6)
    s += rect(9, 41, 6, 9, c["ink"], rx=1)
    return s


@icon("remote", "Total station")
def total_station():
    s = poly([(16, 40), (7, 60)], c["ink"], 1.8) + poly([(16, 40), (16, 60)], c["ink"], 1.8) + poly([(16, 40), (25, 60)], c["ink"], 1.8)
    s += rect(9, 37, 14, 4, c["mute"], rx=1)
    s += rect(10, 24, 12, 13, c["white"], c["ink"], 2, 2)
    s += rect(7, 18, 18, 6, c["navy"], rx=2)
    s += poly([(25, 21), (51, 21)], c["amber"], 1.2, dash="2.6 1.6")
    s += poly([(54, 26), (54, 60)], c["ink"], 1.8)
    s += circ(54, 21, 5, c["amberT"], c["amber"], 1.8) + poly([(54, 17.5), (57, 23), (51, 23)], fill=c["amber"], close=True)
    return s


@icon("remote", "Radar interferometer")
def radar_interferometer():
    s = poly([(16, 40), (8, 60)], c["ink"], 1.8) + poly([(16, 40), (16, 60)], c["ink"], 1.8) + poly([(16, 40), (24, 60)], c["ink"], 1.8)
    s += rect(6, 36, 20, 4, c["mute"], rx=1)
    s += rect(8, 18, 16, 18, c["white"], c["ink"], 2, 2)
    s += poly([(24, 20), (31, 16), (31, 26), (24, 25)], c["ink"], 1.4, c["navy"], True)
    s += poly([(24, 29), (31, 28), (31, 38), (24, 34)], c["ink"], 1.4, c["navy"], True)
    s += arcs(30, 27, 8, 4, -35, 35, c["amber"], 1.6, 6)
    return s


@icon("remote", "Laser Doppler vibrometer")
def ldv():
    s = rect(4, 22, 22, 14, c["white"], c["ink"], 2, 2) + rect(26, 26, 4, 6, c["ink"])
    s += poly([(30, 29), (50, 29)], c["rust"], 1.6)
    s += rect(50, 10, 6, 44, c["navyT"], c["navy"], 1.6, 1)
    s += path("M58 20 q2.5 3 0 6 M58 32 q2.5 3 0 6", c["amber"], 1.4)
    s += rect(8, 36, 14, 4, c["mute"], rx=1)
    return s


@icon("remote", "Photogrammetry")
def photogrammetry():
    s = mini_building(23, 38, 18, 20, 2)
    target = (32, 38)
    cams = ((10, 14, 30), (32, 8, 0), (54, 14, -30))
    for x, y, a in cams:
        s += poly([(x, y + 4), target], c["amber"], 1, dash="2.6 1.6")
    for x, y, a in cams:
        s += f'<g transform="translate({x} {y}) rotate({-a})">' + rect(-6, -4, 12, 8, c["white"], c["ink"], 1.5, 1.5) + circ(0, 0, 2.4, c["navy"]) + "</g>"
    s += poly([(4, 58), (60, 58)], c["ink"], 1.8)
    return s


@icon("remote", "Orthomosaic / raster")
def raster_tile():
    rnd = random.Random(4)
    pal = [c["navyT"], c["navyM"], c["tealT"], c["tealM"], c["amberT"], c["concT"]]
    s = ""
    n, x0, y0, w = 6, 8, 8, 8
    for i in range(n):
        for j in range(n):
            s += rect(x0 + i * w, y0 + j * w, w, w, rnd.choice(pal))
    for k in range(n + 1):
        s += poly([(x0 + k * w, y0), (x0 + k * w, y0 + n * w)], c["white"], 0.8)
        s += poly([(x0, y0 + k * w), (x0 + n * w, y0 + k * w)], c["white"], 0.8)
    s += rect(x0, y0, n * w, n * w, "none", c["ink"], 1.6, 1.5)
    return s


@icon("remote", "Rebound hammer")
def rebound_hammer():
    s = rect(46, 6, 12, 52, c["conc"], c["ink"], 1.8, 1)
    g = '<g transform="translate(28 32) rotate(-8)">'
    g += rect(-22, -6, 36, 12, c["white"], c["ink"], 2, 5)
    g += rect(-10, -3, 14, 6, c["navyT"], c["navy"], 1, 1)
    g += rect(14, -2, 6, 4, c["mute"])
    s += g + "</g>"
    s += arcs(46, 32, 4, 2, 140, 220, c["amber"], 1.3, 4)
    return s


# ======================================================= DIGITAL TWIN / AI
@icon("twin", "Digital twin")
def digital_twin():
    s = mini_building(6, 20, 18, 32, 3, c["navyT"], c["navy"])
    s += rect(40, 20, 18, 32, c["tealT"], c["teal"], 1.6, 1, dash="2.6 1.6")
    for y in (30.7, 41.3):
        s += poly([(40, y), (58, y)], c["teal"], 1, dash="2.6 1.6")
    s += path("M18 15 C24 5 40 5 46 15", c["amber"], 2) + head(43.5, 10.5, 46.5, 16, c["amber"], 5.5)
    s += path("M46 56 C40 63 24 63 18 56", c["teal"], 2, dash="2.6 1.6") + head(20.5, 60, 17.5, 55, c["teal"], 5.5)
    s += ground(2, 28, 52.5, step=4.5, h=2.5) + poly([(36, 52.5), (62, 52.5)], c["teal"], 1.4, dash="2.6 1.6")
    return s


@icon("twin", "Twin update loop")
def twin_loop():
    s = ""
    R, cx, cy = 20, 32, 33
    nodes = [(-90, c["amber"]), (30, c["navy"]), (150, c["teal"])]
    for i, (a, col) in enumerate(nodes):
        a0, a1 = a + 18, a + 102
        p0 = (cx + R * math.cos(math.radians(a0)), cy + R * math.sin(math.radians(a0)))
        p1 = (cx + R * math.cos(math.radians(a1)), cy + R * math.sin(math.radians(a1)))
        s += path(f"M{f2(p0[0])} {f2(p0[1])} A{R} {R} 0 0 1 {f2(p1[0])} {f2(p1[1])}", c["ink"], 2)
        pre = (cx + R * math.cos(math.radians(a1 - 10)), cy + R * math.sin(math.radians(a1 - 10)))
        s += head(pre[0], pre[1], p1[0], p1[1], c["ink"], 6)
    for a, col in nodes:
        x, y = cx + R * math.cos(math.radians(a)), cy + R * math.sin(math.radians(a))
        s += circ(x, y, 6.5, col)
    s += circ(32, 13, 2.2, c["white"])
    x, y = cx + R * math.cos(math.radians(30)), cy + R * math.sin(math.radians(30))
    s += rect(x - 3, y - 3, 6, 6, "none", c["white"], 1.3)
    x, y = cx + R * math.cos(math.radians(150)), cy + R * math.sin(math.radians(150))
    s += poly([(x - 3, y), (x - 0.8, y + 2.4), (x + 3.2, y - 2.6)], c["white"], 1.6)
    return s


@icon("twin", "Cloud platform")
def cloud():
    d = "M18 46 A10 10 0 0 1 16.5 26.2 A13 13 0 0 1 41 21 A11 11 0 0 1 48 46 Z"
    s = path(d, c["navy"], 2, c["navyT"])
    s += arrow(27, 42, 27, 28, c["navy"], 1.8, 4.5) + arrow(37, 28, 37, 42, c["amber"], 1.8, 4.5)
    return s


@icon("twin", "Database")
def database():
    s = ""
    for y in (40, 28, 16):
        s += rect(14, y, 36, 10, c["navyT"]) + poly([(14, y), (14, y + 10)], c["navy"], 1.8) + poly([(50, y), (50, y + 10)], c["navy"], 1.8)
        s += path(f"M14 {y + 10} A18 5 0 0 0 50 {y + 10}", c["navy"], 1.8, c["navyT"])
    s += ell(32, 16, 18, 5, c["white"], c["navy"], 1.8)
    return s


@icon("twin", "Edge computing")
def edge_chip():
    s = ""
    for k in range(4):
        v = 22 + k * 6.7
        s += poly([(v, 8), (v, 14)], c["ink"], 1.6) + poly([(v, 50), (v, 56)], c["ink"], 1.6)
        s += poly([(8, v), (14, v)], c["ink"], 1.6) + poly([(50, v), (56, v)], c["ink"], 1.6)
    s += rect(14, 14, 36, 36, c["white"], c["ink"], 2, 3)
    s += rect(22, 22, 20, 20, c["navy"], rx=2)
    s += poly([(26, 32), (30, 32), (32, 27), (34, 37), (36, 32), (38, 32)], c["white"], 1.4)
    return s


@icon("twin", "IoT gateway")
def iot_gateway():
    s = rect(10, 34, 44, 16, c["white"], c["ink"], 2, 3)
    for i, col in enumerate((c["teal"], c["teal"], c["amber"])):
        s += circ(18 + i * 6, 42, 1.8, col)
    s += rect(38, 40, 10, 4, c["mute"], rx=1)
    s += poly([(18, 34), (14, 16)], c["ink"], 2) + poly([(46, 34), (50, 16)], c["ink"], 2)
    s += arcs(32, 24, 5, 3, 210, 330, c["amber"], 1.6, 4.5)
    return s


@icon("twin", "Cellular / 5G mast")
def cell_mast():
    s = poly([(24, 58), (32, 14), (40, 58)], c["navy"], 2)
    for y0, y1 in ((52, 41), (41, 30), (30, 21)):
        w0, w1 = (y0 - 14) * 8 / 44, (y1 - 14) * 8 / 44
        s += poly([(32 - w0, y0), (32 + w1, y1)], c["navyM"], 1.2) + poly([(32 + w0, y0), (32 - w1, y1)], c["navyM"], 1.2)
    s += rect(29.5, 16, 5, 7, c["navy"], rx=1)
    s += arcs(32, 18, 7, 3, -45, 45, c["amber"], 1.6, 5) + arcs(32, 18, 7, 3, 135, 225, c["amber"], 1.6, 5)
    return s


@icon("twin", "BIM model")
def bim_model():
    W, D, H = 22, 16, 28
    o = dict(ox=32, oy=44)
    s = ""
    for z in (0, 9.33, 18.67, H):
        s += poly([iso(0, 0, z, **o), iso(W, 0, z, **o), iso(W, D, z, **o), iso(0, D, z, **o)], c["navy"], 1.1, c["navyT"], True, op=0.95)
    for x, y in ((0, 0), (W, 0), (W, D), (0, D)):
        s += poly([iso(x, y, 0, **o), iso(x, y, H, **o)], c["navy"], 1.6)
    for x in (W / 2,):
        s += poly([iso(x, D, 0, **o), iso(x, D, H, **o)], c["navy"], 1.1)
        s += poly([iso(W, D / 2, 0, **o), iso(W, D / 2, H, **o)], c["navy"], 1.1)
    s += poly([iso(0, D, H, **o), iso(W, D, H, **o), iso(W, 0, H, **o)], c["navy"], 1.8)
    s += poly([iso(0, D, 0, **o), iso(W, D, 0, **o), iso(W, 0, 0, **o)], c["navy"], 1.8)
    return s


@icon("twin", "FE mesh (contour)")
def fe_mesh():
    s = '<defs><linearGradient id="fe" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="%s"/><stop offset="0.4" stop-color="%s"/><stop offset="0.7" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs>' % (c["navyM"], c["tealM"], c["amberM"], c["rustM"])
    s += rect(6, 16, 52, 32, "url(#fe)")
    for i in range(1, 8):
        x = 6 + 52 * i / 8
        s += poly([(x, 16), (x, 48)], c["white"], 0.9)
    for j in range(1, 4):
        y = 16 + 32 * j / 4
        s += poly([(6, y), (58, y)], c["white"], 0.9)
    s += rect(6, 16, 52, 32, "none", c["ink"], 1.6)
    s += poly([(4, 14), (4, 50)], c["ink"], 2.2)
    for y in range(17, 50, 5):
        s += poly([(1, y + 3), (4, y)], c["mute"], 1)
    return s


@icon("twin", "Neural network")
def neural_net():
    L = [(14, [20, 32, 44]), (32, [14, 26, 38, 50]), (50, [24, 40])]
    s = ""
    for (x0, ys0), (x1, ys1) in zip(L[:-1], L[1:]):
        for y0 in ys0:
            for y1 in ys1:
                s += poly([(x0, y0), (x1, y1)], c["teal"], 1, op=0.45)
    for k, (x, ys) in enumerate(L):
        for y in ys:
            s += circ(x, y, 4.3, c["white"] if k == 1 else c["teal"], c["teal"], 1.8)
    return s


@icon("twin", "AI controller")
def ai_controller():
    pts = [(32 + 26 * math.cos(math.radians(a)), 32 + 26 * math.sin(math.radians(a))) for a in range(-90, 270, 60)]
    s = '<defs><radialGradient id="tg" cx="0.4" cy="0.35" r="0.75"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></radialGradient></defs>' % (c["tealM"], c["teal"])
    s += poly(pts, c["teal"], 1.8, "url(#tg)", True)
    L = [(20, [24, 32, 40]), (32, [21, 28, 36, 43]), (44, [27, 37])]
    for (x0, ys0), (x1, ys1) in zip(L[:-1], L[1:]):
        for y0 in ys0:
            for y1 in ys1:
                s += poly([(x0, y0), (x1, y1)], c["white"], 0.9, op=0.5)
    for x, ys in L:
        for y in ys:
            s += circ(x, y, 2.4, c["white"])
    return s


@icon("twin", "Physics-informed ML")
def physics_ml():
    s = rect(4, 14, 24, 36, c["navyT"], c["navy"], 1.6, 3)
    s += poly([(16, 18), (16, 22)], c["ink"], 1.6)
    d = "M16 22 L12 24.5 L20 27.5 L12 30.5 L20 33.5 L16 36"
    s += path(d, c["navy"], 1.6) + rect(10, 36, 12, 8, c["navy"], rx=1)
    s += rect(36, 14, 24, 36, c["tealT"], c["teal"], 1.6, 3)
    L = [(42, [24, 32, 40]), (54, [28, 36])]
    for y0 in L[0][1]:
        for y1 in L[1][1]:
            s += poly([(42, y0), (54, y1)], c["teal"], 0.9, op=0.5)
    for x, ys in L:
        for y in ys:
            s += circ(x, y, 2.6, c["teal"])
    s += arrow(28, 28, 36, 28, c["amber"], 1.6, 4) + arrow(36, 36, 28, 36, c["amber"], 1.6, 4)
    return s


@icon("twin", "Surrogate / response surface")
def response_surface():
    o = dict(ox=32, oy=25, s=1.35)
    f = lambda u, v: 9 * math.exp(-((u - 10) ** 2 + (v - 10) ** 2) / 70) + 2 * math.sin(u / 4)
    N, Lg = 8, 22
    s = ""
    for i in range(N + 1):
        u = Lg * i / N
        s += poly([iso(u, Lg * j / 24, f(u, Lg * j / 24), **o) for j in range(25)], c["teal"], 1.1)
        s += poly([iso(Lg * j / 24, u, f(Lg * j / 24, u), **o) for j in range(25)], c["navy"], 1.1)

    return s


@icon("twin", "Bayesian updating")
def bayesian():
    s = axes()
    pr = [(x, 54 - 14 * math.exp(-((x - 30) ** 2) / 160)) for x in range(10, 58)]
    po = [(x, 54 - 36 * math.exp(-((x - 38) ** 2) / 18)) for x in [10 + i * 0.5 for i in range(97)]]
    s += poly(po + [(58, 54), (10, 54)], fill=c["tealT"], close=True)
    s += poly(pr, c["mute"], 1.6, dash="2.6 1.6") + poly(po, c["teal"], 2)
    s += arrow(28, 34, 34, 22, c["amber"], 1.4, 4)
    return s


@icon("twin", "Reliability (R–S overlap)")
def reliability():
    s = axes()
    S = lambda x: 54 - 30 * math.exp(-((x - 24) ** 2) / 50)
    R = lambda x: 54 - 30 * math.exp(-((x - 42) ** 2) / 50)
    xs = [10 + i * 0.5 for i in range(97)]
    ov = [(x, max(S(x), R(x))) for x in xs if 26 <= x <= 40]
    s += poly(ov + [(40, 54), (26, 54)], fill=c["rustM"], close=True, op=0.75)
    s += poly([(x, S(x)) for x in xs], c["amber"], 2) + poly([(x, R(x)) for x in xs], c["navy"], 2)
    return s


@icon("twin", "Fragility curve")
def fragility():
    s = axes()
    pf = lambda x: 0.5 * (1 + math.erf(math.log((x - 9) / 18) / (0.45 * math.sqrt(2))))
    pts = [(x, 54 - 40 * pf(x)) for x in [10 + i * 0.5 for i in range(97)]]
    s += poly([(10, 14), (58, 14)], c["mute"], 1, dash="2 2")
    s += poly(pts, c["teal"], 2.2)
    for x in (18, 27, 36, 46):
        s += circ(x, 54 - 40 * pf(x) + (2 if x % 2 else -2), 1.8, c["amber"])
    return s


@icon("twin", "Time-history signal")
def time_series():
    s = axes(8, 32, 58, 8)
    s += poly([(8, 32), (8, 56)], c["ink"], 1.8)
    rnd = random.Random(2)
    pts = [(x, 32 - 20 * math.exp(-(x - 10) / 20) * math.sin((x - 10) * 0.9) + rnd.uniform(-1, 1)) for x in [10 + i * 0.5 for i in range(92)]]
    s += poly(pts, c["amber"], 1.5)
    return s


@icon("twin", "Frequency spectrum")
def spectrum():
    s = axes()
    def A(x):
        return sum(h / (1 + ((x - f0) / w) ** 2) for f0, h, w in ((19, 36, 1.2), (34, 20, 1.4), (47, 11, 1.6)))
    pts = [(x, 52 - A(x)) for x in [10 + i * 0.4 for i in range(121)]]
    s += poly(pts, c["navy"], 1.6)
    for f0, h in ((19, 36), (34, 20), (47, 11)):
        s += poly([(f0, 52 - h - 1), (f0, 54)], c["teal"], 1, dash="2 2") + circ(f0, 52 - h - 0.3, 2, c["teal"])
    return s


@icon("twin", "Mode shapes")
def mode_shapes():
    s = poly([(8, 32), (56, 32)], c["mute"], 1.2, dash="2.6 1.6")
    s += poly([(8 + i * 0.5, 32 - 16 * math.sin(math.pi * i / 96)) for i in range(97)], c["navy"], 2.2)
    s += poly([(8 + i * 0.5, 32 + 10 * math.sin(2 * math.pi * i / 96)) for i in range(97)], c["teal"], 2, dash="3 1.6")
    s += poly([(8, 33), (4, 40), (12, 40)], c["ink"], 1.4, c["white"], True)
    s += poly([(56, 33), (52, 38.5), (60, 38.5)], c["ink"], 1.4, c["white"], True)
    s += circ(53.5, 40.5, 1.4, c["white"], c["ink"], 1) + circ(58.5, 40.5, 1.4, c["white"], c["ink"], 1)
    return s


@icon("twin", "Monitoring dashboard")
def dashboard():
    s = rect(4, 8, 56, 40, c["white"], c["ink"], 2, 3)
    s += rect(28, 48, 8, 6, c["mute"]) + rect(20, 54, 24, 3, c["mute"], rx=1)
    s += rect(8, 12, 24, 16, c["navyT"], rx=1.5) + poly(wave_path(10, 30, 20, 5, 2, 1.2), c["navy"], 1.3)
    s += rect(36, 12, 20, 16, c["tealT"], rx=1.5)
    s += path("M40 25 A6 6 0 0 1 52 25", c["teal"], 2.2) + poly([(46, 25), (49, 20)], c["ink"], 1.4)
    s += rect(8, 32, 48, 12, c["amberT"], rx=1.5)
    for i, h in enumerate((5, 8, 6, 9, 4, 7, 8, 5)):
        s += rect(11 + i * 5.6, 42 - h, 3.2, h, c["amber"])
    return s


@icon("twin", "Threshold exceedance")
def threshold():
    s = axes()
    s += poly([(10, 24), (58, 24)], c["rust"], 1.4, dash="3 2")
    pts = [(10, 46), (16, 42), (21, 44), (27, 38), (32, 40), (37, 30), (41, 18), (45, 34), (50, 36), (56, 32)]
    s += poly(pts, c["navy"], 1.8)
    s += circ(41, 18, 3, c["rust"], c["white"], 1.2)
    return s


@icon("twin", "Warning / alarm")
def warning():
    s = path("M32 7 L59 54 H5 Z", c["rust"], 2.6, c["rustT"])
    s += rect(29.6, 21, 4.8, 19, c["rust"], rx=2.4) + circ(32, 46.5, 2.8, c["rust"])
    return s


@icon("twin", "Health index gauge")
def health_gauge():
    s = ""
    segs = ((180, 240, c["rust"]), (240, 300, c["amber"]), (300, 360, c["teal"]))
    R = 24
    for a0, a1, col in segs:
        p0 = (32 + R * math.cos(math.radians(a0)), 46 + R * math.sin(math.radians(a0)))
        p1 = (32 + R * math.cos(math.radians(a1)), 46 + R * math.sin(math.radians(a1)))
        s += path(f"M{f2(p0[0])} {f2(p0[1])} A{R} {R} 0 0 1 {f2(p1[0])} {f2(p1[1])}", col, 7, join="miter").replace('stroke-linecap="round"', 'stroke-linecap="butt"')
    a = math.radians(-35)
    s += poly([(32, 46), (32 + 19 * math.cos(a), 46 + 19 * math.sin(a))], c["ink"], 2.4) + circ(32, 46, 3.2, c["ink"])
    return s


@icon("twin", "Damage localisation")
def damage_localisation():
    s = rect(4, 28, 56, 12, c["conc"], c["ink"], 1.8, 1)
    s += path("M40 40 L39 36.5 L41 34 L39.5 31", c["ink"], 1.5)
    s += circ(40, 34, 10, "none", c["rust"], 1.8) + circ(40, 34, 4.5, "none", c["rust"], 1.4)
    for x1, y1, x2, y2 in ((40, 20, 40, 26), (40, 42, 40, 48), (26, 34, 32, 34), (48, 34, 54, 34)):
        s += poly([(x1, y1), (x2, y2)], c["rust"], 1.8)
    s += poly([(6, 41), (3, 47), (9, 47)], c["ink"], 1.3, c["white"], True)
    s += poly([(58, 41), (55, 46), (61, 46)], c["ink"], 1.3, c["white"], True)
    return s


@icon("twin", "Anomaly detection")
def anomaly():
    s = axes()
    rnd = random.Random(8)
    for cx, cy, col in ((22, 40, c["navy"]), (40, 24, c["teal"])):
        for _ in range(11):
            s += circ(cx + rnd.gauss(0, 3), cy + rnd.gauss(0, 3), 1.7, col)
        s += ell(cx, cy, 9, 8, "none", col, 1, dash="2 2")
    s += circ(52, 44, 2.6, c["rust"]) + circ(52, 44, 5.5, "none", c["rust"], 1.2)
    return s


@icon("twin", "Decision check")
def decision():
    s = poly([(32, 6), (58, 32), (32, 58), (6, 32)], c["teal"], 2, c["tealT"], True)
    s += poly([(21, 32), (29, 40), (43, 24)], c["teal"], 3.2)
    return s


@icon("twin", "Maintenance action")
def maintenance():
    s = ""
    cx, cy = 38, 26
    for k in range(8):
        a = math.radians(k * 45)
        s += f'<g transform="translate({cx} {cy}) rotate({k * 45})">' + rect(-3, -17, 6, 6, c["teal"], rx=1) + "</g>"
    s += circ(cx, cy, 12, c["teal"]) + circ(cx, cy, 5, c["white"])
    g = '<g transform="translate(22 42) rotate(45)">'
    g += rect(-3, -2, 6, 22, c["navy"], rx=2)
    g += path("M-7 -6 A8 8 0 1 0 7 -6 L3 -6 L3 -1 L-3 -1 L-3 -6 Z", c["navy"], 0, c["navy"])
    s += g + "</g>"
    return s


@icon("twin", "Performance & intervention")
def performance():
    s = axes()
    s += poly([(10, 44), (58, 44)], c["rust"], 1.3, dash="3 2")
    seg1 = [(x, 14 + 0.045 * (x - 10) ** 2) for x in range(10, 33)]
    seg2 = [(x, 16 + 0.05 * (x - 33) ** 2) for x in range(33, 56)]
    s += poly(seg1, c["navy"], 2) + poly(seg2, c["navy"], 2)
    s += arrow(33, seg1[-1][1], 33, 18.5, c["teal"], 1.8, 5)
    s += circ(33, 16, 2.4, c["teal"])
    return s


@icon("twin", "Engineer / inspector")
def inspector():
    s = path("M14 58 C14 44 20 38 32 38 C44 38 50 44 50 58 Z", c["navy"], 0, c["navy"])
    s += circ(32, 27, 9, c["concT"], c["ink"], 1.6)
    s += path("M21.5 24 A10.5 10 0 0 1 42.5 24 Z", c["amber"], 1.2, c["amber"]) + rect(19, 22.5, 26, 3, c["amber"], rx=1.5)
    s += rect(38, 44, 10, 13, c["white"], c["ink"], 1.3, 1)
    s += poly([(40, 48), (46, 48)], c["mute"], 1) + poly([(40, 51.5), (46, 51.5)], c["mute"], 1)
    return s


@icon("twin", "AR / VR visualisation")
def ar_headset():
    s = path("M8 26 C8 20 12 18 18 18 H46 C52 18 56 20 56 26 V36 C56 42 52 44 46 44 H40 L35 38 H29 L24 44 H18 C12 44 8 42 8 36 Z", c["ink"], 2, c["white"])
    s += path("M13 27 C13 24 15 23 18 23 H28 V36 C25 39 22 39 18 39 C15 39 13 38 13 35 Z", c["navy"], 0, c["navyM"])
    s += path("M51 27 C51 24 49 23 46 23 H36 V36 C39 39 42 39 46 39 C49 39 51 38 51 35 Z", c["navy"], 0, c["tealM"])
    s += poly([(8, 30), (3, 30)], c["ink"], 2.2) + poly([(56, 30), (61, 30)], c["ink"], 2.2)
    return s


@icon("twin", "Data synchronisation")
def data_sync():
    s = path("M14 30 A18 18 0 0 1 47 22", c["navy"], 2.6) + head(44, 18, 48.5, 24, c["navy"], 7)
    s += path("M50 34 A18 18 0 0 1 17 42", c["teal"], 2.6) + head(20, 46, 15.5, 40, c["teal"], 7)
    return s


@icon("twin", "Lumped-mass model")
def lumped_mass():
    s = ""
    ys = (12, 27, 42)
    sway = (5, 3.2, 1.4)
    base = 56
    prev_y, prev_dx = base, 0
    for y, dx in zip(reversed(ys), reversed(sway)):
        for x in (18, 46):
            s += path(f"M{x + prev_dx} {prev_y} C{x + prev_dx} {(prev_y + y) / 2} {x + dx} {(prev_y + y) / 2} {x + dx} {y}", c["navy"], 1.8)
        prev_y, prev_dx = y, dx
    for y, dx in zip(ys, sway):
        s += rect(13 + dx, y - 2.5, 38, 5, c["navy"], rx=1.5)
    s += poly([(32, 8), (32, 56)], c["mute"], 0.9, dash="2 2")
    s += ground(6, 58, 56.5)
    return s


# ===================================================== ACTIONS & HAZARDS
@icon("hazards", "Earthquake")
def earthquake():
    rnd = random.Random(1)
    pts = [(x, 18 - 12 * math.exp(-((x - 26) ** 2) / 90) * math.sin(x * 1.6) * rnd.uniform(0.6, 1)) for x in [4 + i * 0.5 for i in range(113)]]
    s = poly(pts, c["amber"], 1.5)
    s += poly([(2, 36), (30, 36), (30, 60), (2, 60)], fill=c["soil"], close=True)
    s += poly([(34, 40), (62, 40), (62, 60), (34, 60)], fill=c["soil"], close=True)
    s += poly([(2, 36), (30, 36)], c["ink"], 1.8) + poly([(34, 40), (62, 40)], c["ink"], 1.8)
    s += path("M30 36 L33 44 L30 50 L34 60", c["rust"], 2)
    s += arrow(18, 52, 8, 52, c["ink"], 1.4, 4) + arrow(46, 52, 56, 52, c["ink"], 1.4, 4)
    return s


@icon("hazards", "Wind")
def wind():
    s = path("M6 22 H36 A7 7 0 1 0 29 15", c["navy"], 2.6)
    s += path("M6 33 H48 A7 7 0 1 1 41 40", c["navyM"], 2.6)
    s += path("M10 44 H28 A5 5 0 1 1 23 49", c["navy"], 2.2)
    return s


@icon("hazards", "Traffic load")
def traffic():
    s = rect(2, 46, 60, 6, c["navy"], rx=1)
    s += rect(4, 24, 36, 16, c["navyT"], c["navy"], 1.6, 1.5)
    s += path("M40 40 V28 H50 L57 34 V40 Z", c["navy"], 1.6, c["navy"]) + rect(43.5, 30, 6, 4, c["white"])
    for x in (12, 20, 33, 51):
        s += circ(x, 41.5, 4.2, c["ink"]) + circ(x, 41.5, 1.6, c["white"])
    for x in (12, 33, 51):
        s += arrow(x, 52.5, x, 60, c["amber"], 1.6, 4)
    return s


@icon("hazards", "Thermal action")
def thermal():
    s = circ(22, 24, 8, c["amber"])
    for k in range(8):
        a = math.radians(k * 45)
        s += poly([(22 + 11 * math.cos(a), 24 + 11 * math.sin(a)), (22 + 15 * math.cos(a), 24 + 15 * math.sin(a))], c["amber"], 2)
    for k in range(3):
        a = math.radians(k * 60)
        dx, dy = 9 * math.cos(a), 9 * math.sin(a)
        s += poly([(44 - dx, 44 - dy), (44 + dx, 44 + dy)], c["navy"], 2)
    s += circ(44, 44, 2, c["navy"])
    s += poly([(10, 56), (54, 12)], c["line"], 1.2, dash="2 2")
    return s


@icon("hazards", "Corrosion")
def corrosion():
    s = rect(8, 8, 48, 48, c["conc"], c["ink"], 1.8, 1)
    s += path("M32 40 L30 48 L32 56", c["ink"], 1.4) + path("M38 30 L46 26 L56 27", c["ink"], 1.4)
    s += path("M26 28 L20 18 L19 8", c["ink"], 1.4)
    blob = "M32 24 C38 22 42 27 41 32 C42 37 37 41 32 40 C26 41 22 37 23 32 C22 27 26 23 32 24 Z"
    s += path(blob, c["rust"], 0, c["rustM"])
    s += circ(32, 32, 5.5, c["rust"])
    return s


@icon("hazards", "Cracking")
def cracking():
    s = rect(4, 8, 56, 48, c["conc"], rx=1.5)
    s += path("M10 8 L16 20 L14 28 L22 36 L24 46 L30 56", c["ink"], 2)
    s += path("M22 36 L32 34 L40 40 L50 38", c["ink"], 1.5)
    s += path("M16 20 L26 18 L32 12", c["ink"], 1.2)
    s += path("M40 40 L44 50", c["ink"], 1.1)
    return s


@icon("hazards", "Flood / scour")
def scour():
    s = rect(2, 18, 60, 24, c["water"])
    s += path("M2 42 H20 C24 42 24 50 32 50 C40 50 40 42 44 42 H62 V60 H2 Z", "none", 0, c["soil"])
    s += path("M2 42 H20 C24 42 24 50 32 50 C40 50 40 42 44 42 H62", c["soilL"], 1.6)
    s += rect(28, 6, 8, 50, c["conc"], c["navy"], 1.6)
    for y in (24, 33):
        s += arrow(4, y, 22, y, c["waterL"], 1.8, 4.5)
    s += arrow(42, 28, 58, 28, c["waterL"], 1.8, 4.5)
    return s


@icon("hazards", "Fatigue (S–N)")
def fatigue():
    s = axes()
    s += poly([(10 + i * 0.5, 16 + 22 * (1 - math.exp(-i / 30))) for i in range(70)], c["rust"], 2)
    s += poly([(45, 38.5), (58, 38.5)], c["rust"], 2, dash="3 2")
    s += poly(wave_path(30, 54, 18, 4, 3), c["amber"], 1.4)
    return s


@icon("hazards", "Fire")
def fire():
    s = path("M32 6 C38 18 50 24 48 40 C47 52 39 58 32 58 C24 58 16 52 16 41 C16 32 22 28 24 20 C28 26 28 30 30 32 C32 24 30 14 32 6 Z", c["rust"], 0, c["rust"])
    s += path("M32 28 C36 36 42 40 40 48 C39 54 35 56 32 56 C28 56 24 53 24 47 C24 42 28 40 29 36 C31 39 32 34 32 28 Z", c["amber"], 0, c["amber"])
    return s


@icon("hazards", "Differential settlement")
def settlement():
    s = rect(2, 44, 60, 16, c["soil"])
    s += path("M2 44 H30 C40 44 44 50 62 50", c["ink"], 1.8)
    s += '<g transform="rotate(7 30 44)">' + mini_building(16, 14, 26, 30, 3) + "</g>"
    s += arrow(46, 52, 46, 60, c["rust"], 1.8, 4.5) + arrow(54, 53, 54, 61, c["rust"], 1.8, 4.5)
    return s


@icon("hazards", "Impact / blast")
def impact():
    pts = []
    for k in range(20):
        r = 26 if k % 2 == 0 else 13
        a = math.radians(k * 18 - 90)
        pts.append((32 + r * math.cos(a), 32 + r * math.sin(a)))
    s = poly(pts, c["rust"], 1.8, c["rustT"], True)
    pts2 = [(32 + (13 if k % 2 == 0 else 6) * math.cos(math.radians(k * 18 - 90)), 32 + (13 if k % 2 == 0 else 6) * math.sin(math.radians(k * 18 - 90))) for k in range(20)]
    s += poly(pts2, c["amber"], 0, c["amber"], True)
    return s


@icon("hazards", "Fibre pull-out / bridging")
def fibre_bridging():
    s = path("M4 10 H29 L27 20 L30 30 L27.5 40 L29 54 H4 Z", c["ink"], 1.4, c["conc"])
    s += path("M60 10 H36 L34 20 L37 30 L34.5 40 L36 54 H60 Z", c["ink"], 1.4, c["conc"])
    for y0, y1 in ((17, 20), (27, 25), (36, 39), (46, 44)):
        s += path(f"M15 {y0 + 2.5} L17 {y0} L48 {y1} L50 {y1 - 2.5}", c["ink"], 1.6)
    s += arrow(14, 59, 4, 59, c["amber"], 1.6, 4) + arrow(50, 59, 60, 59, c["amber"], 1.6, 4)
    return s


# ===================================================== MECHANICS & TESTING
@icon("mechanics", "Pin support")
def pin_support():
    s = poly([(32, 22), (20, 42), (44, 42)], c["ink"], 2, c["white"], True) + circ(32, 22, 2.6, c["white"], c["ink"], 1.6)
    s += ground(14, 50, 42)
    return s


@icon("mechanics", "Roller support")
def roller_support():
    s = poly([(32, 18), (21, 36), (43, 36)], c["ink"], 2, c["white"], True) + circ(32, 18, 2.6, c["white"], c["ink"], 1.6)
    for x in (24, 32, 40):
        s += circ(x, 39.5, 3.2, c["white"], c["ink"], 1.6)
    s += ground(14, 50, 43)
    return s


@icon("mechanics", "Fixed support")
def fixed_support():
    s = poly([(22, 10), (22, 54)], c["ink"], 2.2)
    for y in range(12, 54, 5):
        s += poly([(16, y + 4), (22, y - 1)], c["mute"], 1.2)
    s += rect(22, 28, 34, 8, c["navy"], rx=1)
    return s


@icon("mechanics", "Point load")
def point_load():
    s = rect(6, 44, 52, 6, c["navy"], rx=1)
    s += arrow(32, 8, 32, 43, c["amber"], 2.6, 8)
    return s


@icon("mechanics", "Distributed load")
def distributed_load():
    s = rect(6, 44, 52, 6, c["navy"], rx=1)
    s += poly([(8, 18), (56, 18)], c["amber"], 2)
    for x in range(8, 57, 8):
        s += arrow(x, 18, x, 43, c["amber"], 1.6, 5)
    return s


@icon("mechanics", "Moment")
def moment():
    s = rect(6, 29, 52, 6, c["navy"], rx=1)
    s += path("M22 46 A14 14 0 1 1 42 46", c["amber"], 2.4)
    s += head(40, 43, 44.2, 47.6, c["amber"], 7)
    return s


@icon("mechanics", "Spring")
def spring():
    pts = [(6, 32), (14, 32)]
    for k in range(8):
        pts.append((17 + k * 4.5, 22 if k % 2 == 0 else 42))
    pts += [(52, 32), (58, 32)]
    s = poly(pts, c["navy"], 2.2)
    return s


@icon("mechanics", "Viscous damper")
def damper():
    s = poly([(4, 32), (16, 32)], c["navy"], 2.2)
    s += path("M40 20 H16 V44 H40", c["navy"], 2.2)
    s += poly([(30, 22), (30, 42)], c["navy"], 2.6) + poly([(30, 32), (60, 32)], c["navy"], 2.2)
    s += rect(17, 21.5, 12, 21, c["navyT"], op=0.9)
    return s


@icon("mechanics", "SDOF oscillator")
def sdof():
    s = poly([(6, 8), (6, 54)], c["ink"], 2)
    for y in range(10, 54, 5):
        s += poly([(2, y + 4), (6, y)], c["mute"], 1.1)
    pts = [(6, 22), (10, 22)] + [(13 + k * 3.4, 17 if k % 2 == 0 else 27) for k in range(7)] + [(36, 22), (38, 22)]
    s += poly(pts, c["navy"], 1.8)
    s += poly([(6, 40), (14, 40)], c["navy"], 1.8) + path("M26 34 H14 V46 H26", c["navy"], 1.8) + poly([(21, 35), (21, 45)], c["navy"], 2.2) + poly([(21, 40), (38, 40)], c["navy"], 1.8)
    s += rect(38, 14, 18, 32, c["navy"], rx=2)
    s += circ(42, 49, 2.6, c["white"], c["ink"], 1.4) + circ(52, 49, 2.6, c["white"], c["ink"], 1.4)
    s += poly([(6, 52), (60, 52)], c["ink"], 1.8)
    return s


@icon("mechanics", "Shake table")
def shake_table():
    s = rect(6, 46, 52, 6, c["mute"], rx=1)
    s += rect(14, 14, 36, 4, c["navy"]) + rect(14, 29, 36, 4, c["navy"])
    for x in (15, 47):
        s += rect(x, 18, 2.6, 11, c["navy"]) + rect(x, 33, 2.6, 13, c["navy"])
    s += sensor_dot(32, 16) + sensor_dot(32, 31)
    s += arrow(22, 58, 6, 58, c["amber"], 1.8, 4.5) + arrow(42, 58, 58, 58, c["amber"], 1.8, 4.5)
    return s


@icon("mechanics", "Hydraulic actuator")
def actuator():
    s = rect(36, 6, 22, 4, c["ink"])
    s += rect(40, 10, 14, 26, c["navyT"], c["navy"], 1.8, 1.5) + rect(45, 36, 4, 10, c["mute"])
    s += path("M54 16 C60 16 60 28 54 28", c["ink"], 1.4)
    s += rect(4, 46, 56, 8, c["conc"], c["ink"], 1.6, 1)
    s += poly([(8, 55), (5, 60), (11, 60)], c["ink"], 1.2, c["white"], True)
    s += poly([(56, 55), (53, 60), (59, 60)], c["ink"], 1.2, c["white"], True)
    s += arrow(30, 22, 30, 40, c["amber"], 1.8, 5)
    return s


@icon("mechanics", "Three-point bending test")
def three_point_bending():
    s = rect(4, 28, 56, 12, c["conc"], c["ink"], 1.8, 1)
    rnd = random.Random(9)
    for _ in range(10):
        x, y, a = rnd.uniform(8, 56), rnd.uniform(30, 38), rnd.uniform(0, math.pi)
        s += poly([(x - 2.5 * math.cos(a), y - 1.2 * math.sin(a)), (x + 2.5 * math.cos(a), y + 1.2 * math.sin(a))], c["ink"], 0.9)
    s += poly([(32, 40), (32, 36)], c["ink"], 1.2) + circ(32, 34.5, 0.6, c["ink"])
    s += circ(10, 43, 3, c["white"], c["ink"], 1.6) + circ(54, 43, 3, c["white"], c["ink"], 1.6)
    s += circ(32, 25, 3, c["white"], c["ink"], 1.6)
    s += arrow(32, 6, 32, 21, c["amber"], 2.2, 6)
    s += ground(2, 62, 46.5)
    return s
