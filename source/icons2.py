"""Second batch of icons + final category layout. Same drawing conventions as icons.py."""
import math, random
from icons import (ICONS, P, c, icon, f2, path, poly, rect, circ, ell, head, arrow, ground, iso,
                   wave_path, axes, sensor_dot, arcs, mini_building, mini_satellite)

CATS = {
    "infra": "Structures and infrastructure",
    "components": "Components and materials",
    "sensors": "SHM sensors and hardware",
    "remote": "Remote sensing, robotics and NDT",
    "twin": "Digital twin, data and platforms",
    "ai": "AI, analytics and uncertainty",
    "hazards": "Actions, hazards and deterioration",
    "mechanics": "Mechanics and laboratory testing",
}

REASSIGN = {
    "components": ["rc_section", "rc_beam_elev", "i_section", "pile_foundation", "sandwich_panel", "rebars",
                   "sfrc_specimen", "masonry_wall"],
    "ai": ["neural_net", "ai_controller", "physics_ml", "response_surface", "bayesian", "reliability", "fragility",
           "time_series", "spectrum", "mode_shapes", "anomaly", "damage_localisation", "threshold", "performance"],
    "mechanics": ["lumped_mass"],
}


def tripod(x, top, bottom=60, spread=9):
    return (poly([(x, top), (x - spread, bottom)], c["ink"], 1.8) + poly([(x, top), (x, bottom)], c["ink"], 1.8)
            + poly([(x, top), (x + spread, bottom)], c["ink"], 1.8))


def water(y0=46, y1=58, x0=2, x1=62):
    s = rect(x0, y0, x1 - x0, y1 - y0, c["water"])
    d = f"M{x0 + 2} {y0 + 4}"
    x = x0 + 2
    while x < x1 - 8:
        d += " q2 -2 4 0 t4 0"
        x += 8
    return s + path(d, c["waterL"], 1.1)


def doc_page(x, y, w, h, fold=6, fill=None, stroke=None):
    fill = fill or c["white"]
    stroke = stroke or c["ink"]
    d = f"M{x} {y} H{x + w - fold} L{x + w} {y + fold} V{y + h} H{x} Z"
    return path(d, stroke, 1.8, fill) + path(f"M{x + w - fold} {y} V{y + fold} H{x + w}", stroke, 1.4)


def tree_glyph(x, y, s=1.0, col=None):
    col = col or c["teal"]
    o = ""
    pts = [(x, y), (x - 8 * s, y + 9 * s), (x + 8 * s, y + 9 * s), (x - 12 * s, y + 18 * s), (x - 4 * s, y + 18 * s), (x + 4 * s, y + 18 * s), (x + 12 * s, y + 18 * s)]
    for a, b in ((0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)):
        o += poly([pts[a], pts[b]], c["mute"], 1.2)
    for i, (px, py) in enumerate(pts):
        o += circ(px, py, 2.6 * s if i < 3 else 2.2 * s, col if i >= 3 else c["navy"])
    return o


# =========================================================== INFRASTRUCTURE
@icon("infra", "Suspension bridge")
def suspension_bridge():
    s = water(46, 58)
    cab = lambda x: 14 + 16 * ((x - 32) / 14) ** 2 if 18 <= x <= 46 else None
    for x in range(21, 45, 3):
        s += poly([(x, cab(x)), (x, 38)], c["navyM"], 1.1)
    s += path("M2 30 L18 12 Q32 46 46 12 L62 30", c["navy"], 1.8)
    for x in (18, 46):
        s += rect(x - 2, 10, 4, 46, c["navy"])
    s += rect(2, 38, 60, 4, c["navy"], rx=1)
    return s


@icon("infra", "Truss footbridge")
def truss_bridge():
    s = water(48, 58)
    xs = [6 + 52 * i / 6 for i in range(7)]
    for i in range(6):
        a, b = xs[i], xs[i + 1]
        s += poly([(a, 22), (a, 40)], c["navyM"], 1.4)
        s += poly(([(a, 22), (b, 40)] if i < 3 else [(a, 40), (b, 22)]), c["navyM"], 1.4)
    s += poly([(58, 22), (58, 40)], c["navyM"], 1.4)
    s += poly([(6, 22), (58, 22)], c["navy"], 2.4) + rect(4, 40, 56, 4, c["navy"], rx=1)
    s += poly([(2, 44), (8, 44), (10, 58), (2, 58)], c["mute"], 1.4, c["conc"], True)
    s += poly([(62, 44), (56, 44), (54, 58), (62, 58)], c["mute"], 1.4, c["conc"], True)
    return s


@icon("infra", "Masonry arch")
def masonry_arch():
    s = rect(4, 12, 56, 46, c["rustT"], c["rust"], 1.4, 1)
    s += path("M14 58 V38 A18 18 0 0 1 50 38 V58 Z", c["rust"], 1.6, c["white"])
    for k in range(9):
        a = math.radians(180 + k * 22.5)
        x0, y0 = 32 + 18 * math.cos(a), 38 + 18 * math.sin(a)
        x1, y1 = 32 + 25 * math.cos(a), 38 + 25 * math.sin(a)
        s += poly([(x0, y0), (x1, y1)], c["rust"], 1.2)
    s += path("M7 38 A25 25 0 0 1 57 38", c["rust"], 1.4)
    s += poly([(7, 38), (7, 58)], c["rust"], 1.2) + poly([(57, 38), (57, 58)], c["rust"], 1.2)
    return s


@icon("infra", "Heritage building")
def heritage():
    s = poly([(6, 22), (32, 8), (58, 22)], c["navy"], 1.8, c["navyT"], True)
    s += rect(8, 22, 48, 4, c["navy"])
    for x in (12, 22, 32, 42, 52):
        s += rect(x - 2.2, 26, 4.4, 24, c["navyT"], c["navy"], 1.4)
    s += rect(6, 50, 52, 3, c["navy"]) + rect(4, 53, 56, 3, c["navyM"])
    return s


@icon("infra", "House (low-rise)")
def house():
    s = rect(14, 30, 36, 26, c["navyT"], c["navy"], 1.8)
    s += poly([(8, 32), (32, 12), (56, 32)], c["navy"], 2.6)
    s += rect(28, 42, 8, 14, c["navy"]) + rect(18, 36, 7, 6, c["white"], c["navy"], 1.2) + rect(39, 36, 7, 6, c["white"], c["navy"], 1.2)
    s += rect(42, 14, 5, 10, c["navyM"])
    s += ground(4, 60, 56.5)
    return s


@icon("infra", "Braced steel frame")
def braced_frame():
    s = ""
    for (x0, x1), (y0, y1) in (((14, 32), (14, 34)), ((32, 50), (34, 54))):
        s += poly([(x0, y0), (x1, y1)], c["navyM"], 1.5) + poly([(x1, y0), (x0, y1)], c["navyM"], 1.5)
    s += poly([(14, 34), (32, 54)], c["navyM"], 1.5) + poly([(32, 34), (14, 54)], c["navyM"], 1.5)
    s += poly([(32, 14), (50, 34)], c["navyM"], 1.5) + poly([(50, 14), (32, 34)], c["navyM"], 1.5)
    for x in (14, 32, 50):
        s += poly([(x, 55), (x, 13)], c["navy"], 2.6)
    for y in (14, 34):
        s += poly([(12, y), (52, y)], c["navy"], 2.8)
    s += ground(4, 60, 56)
    return s


@icon("infra", "Portal frame")
def portal_frame():
    s = poly([(10, 56), (10, 26), (32, 12), (54, 26), (54, 56)], c["navy"], 3.2)
    s += poly([(10, 26), (16, 26)], c["navy"], 2) + poly([(54, 26), (48, 26)], c["navy"], 2)
    s += rect(6, 54, 8, 3, c["ink"]) + rect(50, 54, 8, 3, c["ink"])
    s += poly([(16, 22.2), (48, 22.2)], c["navyM"], 1, dash="2 2")
    s += ground(2, 62, 57.5)
    return s


@icon("infra", "Dome / shell")
def dome():
    s = path("M8 44 A24 24 0 0 1 56 44 Z", c["navy"], 2, c["navyT"])
    for rx in (8, 16):
        s += path(f"M{32 - rx} 44 A{rx} 24 0 0 1 {32 + rx} 44", c["navyM"], 1.2)
    s += poly([(32, 20), (32, 44)], c["navyM"], 1.2)
    s += path("M11 34 Q32 30 53 34", c["navyM"], 1.2)
    s += rect(6, 44, 52, 5, c["navy"])
    for x in (10, 22, 42, 54):
        s += rect(x - 1.5, 49, 3, 8, c["navyM"])
    s += ground(4, 60, 57.5)
    return s


@icon("infra", "Tower / chimney")
def chimney():
    s = poly([(27, 58), (37, 58), (35, 8), (29, 8)], c["navy"], 1.8, c["navyT"], True)
    s += rect(25, 18, 14, 5, c["navy"], rx=1)
    for y in (32, 44):
        s += poly([(28, y), (36, y)], c["navyM"], 1)
    s += sensor_dot(32, 13) + sensor_dot(32, 38)
    s += ground(12, 52, 58.5)
    return s


@icon("infra", "Cooling tower")
def cooling_tower():
    s = path("M14 58 C20 40 20 26 18 8 H46 C44 26 44 40 50 58 Z", c["navy"], 1.8, c["navyT"])
    for y, w in ((20, 13.2), (34, 12.6), (46, 14.8)):
        s += poly([(32 - w, y), (32 + w, y)], c["navyM"], 1)
    s += path("M24 6 C22 2 28 1 28 4 M36 5 C35 1 41 1 40 4", c["mute"], 1.3)
    s += ground(6, 58, 58.5)
    return s


@icon("infra", "Silo")
def silo():
    s = ""
    for x in (12, 32):
        s += rect(x, 10, 18, 30, c["navyT"], c["navy"], 1.8)
        s += path(f"M{x} 10 A9 4 0 0 1 {x + 18} 10", c["navy"], 1.8, c["white"])
        s += poly([(x, 40), (x + 9, 50), (x + 18, 40)], c["navy"], 1.8, c["navyM"], True)
        s += poly([(x + 2, 40), (x + 2, 57)], c["navy"], 1.6) + poly([(x + 16, 40), (x + 16, 57)], c["navy"], 1.6)
    s += ground(4, 60, 57.5)
    return s


@icon("infra", "Elevated water tank")
def water_tank():
    s = rect(14, 8, 36, 20, c["water"], c["navy"], 2, 3)
    s += path("M18 14 q3 -2 6 0 t6 0 t6 0 t6 0", c["waterL"], 1.1)
    for a, b in ((18, 12), (46, 52)):
        s += poly([(a, 28), (b, 57)], c["navy"], 2)
    s += poly([(16, 40), (48, 40)], c["navyM"], 1.4) + poly([(18, 28), (48, 52)], c["navyM"], 1.1) + poly([(46, 28), (16, 52)], c["navyM"], 1.1)
    s += ground(4, 60, 57.5)
    return s


@icon("infra", "Retaining wall")
def retaining_wall():
    s = path("M30 10 H60 V58 H30 Z", "none", 0, c["soil"])
    rnd = random.Random(12)
    for _ in range(18):
        s += circ(rnd.uniform(34, 58), rnd.uniform(14, 52), 0.9, c["soilL"])
    s += path("M24 8 H30 V46 H44 V54 H10 V46 H24 Z", c["navy"], 1.8, c["conc"])
    for y in (18, 28, 38):
        s += arrow(42, y, 32, y, c["amber"], 1.4, 4)
    s += ground(2, 62, 54.5)
    return s


@icon("infra", "Pipeline")
def pipeline():
    s = rect(4, 22, 56, 14, c["navyT"], c["navy"], 1.8)
    for x in (22, 42):
        s += rect(x - 1.5, 19, 3, 20, c["navy"])
    s += ell(4, 29, 3, 7, c["navyM"], c["navy"], 1.4)
    for x in (13, 32, 51):
        s += poly([(x, 36), (x - 4, 52), (x + 4, 52), (x, 36)], c["mute"], 1.4, c["conc"], True)
    s += sensor_dot(32, 22)
    s += ground(2, 62, 52.5)
    return s


@icon("infra", "Railway track")
def railway():
    s = poly([(22, 8), (42, 8), (60, 58), (4, 58)], fill=c["concT"], close=True)
    for i in range(8):
        t = (i / 7) ** 1.4
        y = 10 + 46 * t
        hw = 9 + 21 * t
        s += rect(32 - hw, y - 1 - 1.6 * t, 2 * hw, 2 + 2.4 * t, c["soilL"], op=0.9)
    s += poly([(28, 8), (14, 58)], c["navy"], 2.4) + poly([(36, 8), (50, 58)], c["navy"], 2.4)
    return s


@icon("infra", "Road pavement")
def pavement():
    layers = ((16, 6, c["ink"]), (22, 7, c["mute"]), (29, 10, c["conc"]), (39, 18, c["soil"]))
    s = ""
    for y, h, col in layers:
        s += rect(4, y, 56, h, col)
    for x in range(8, 58, 12):
        s += rect(x, 18.2, 6, 1.6, c["white"])
    rnd = random.Random(2)
    for _ in range(24):
        s += circ(rnd.uniform(6, 58), rnd.uniform(31, 37), 0.9, c["line"])
    s += rect(4, 16, 56, 41, "none", c["ink"], 1.4)
    return s


@icon("infra", "Transmission tower")
def transmission_tower():
    s = poly([(22, 58), (29, 8), (35, 8), (42, 58)], c["navy"], 1.8)
    for y0, y1 in ((58, 44), (44, 31), (31, 20)):
        wx0, wx1 = 3 + (y0 - 8) * 7 / 50, 3 + (y1 - 8) * 7 / 50
        s += poly([(32 - wx0, y0), (32 + wx1, y1)], c["navyM"], 1.1) + poly([(32 + wx0, y0), (32 - wx1, y1)], c["navyM"], 1.1)
    for y, w in ((14, 22), (24, 18)):
        s += poly([(32 - w, y), (32 + w, y)], c["navy"], 1.8)
        s += poly([(32 - w, y), (32 - w, y + 5)], c["mute"], 1.2) + poly([(32 + w, y), (32 + w, y + 5)], c["mute"], 1.2)
    s += ground(12, 52, 58.5)
    return s


@icon("infra", "Base-isolated building")
def base_isolated():
    s = mini_building(14, 10, 36, 36, 3)
    s += rect(10, 46, 44, 4, c["navy"])
    for x in (16, 32, 48):
        s += rect(x - 4, 50, 8, 5, c["amberT"], c["amber"], 1.2, 1)
        s += poly([(x - 3, 52.5), (x + 3, 52.5)], c["amber"], 0.9)
    s += rect(6, 55, 52, 3, c["conc"])
    s += arrow(56, 28, 62, 28, c["amber"], 1.4, 3.5) + arrow(8, 28, 2, 28, c["amber"], 1.4, 3.5)
    s += ground(2, 62, 58.5)
    return s


# ===================================================== COMPONENTS & MATERIALS
@icon("components", "RC column (ties)")
def rc_column():
    s = rect(22, 4, 20, 56, c["conc"], c["ink"], 1.8)
    s += poly([(26, 4), (26, 60)], c["navy"], 2) + poly([(38, 4), (38, 60)], c["navy"], 2)
    for y in range(8, 60, 5):
        s += poly([(24.5, y), (39.5, y)], c["navyM"], 1.3)
    return s


@icon("components", "RC slab (two-way)")
def rc_slab():
    o = dict(ox=32, oy=30, s=1.0)
    W, D, T = 28, 28, 5
    s = poly([iso(0, D, 0, **o), iso(W, D, 0, **o), iso(W, D, -T, **o), iso(0, D, -T, **o)], c["ink"], 1.4, c["concT"], True)
    s += poly([iso(W, 0, 0, **o), iso(W, D, 0, **o), iso(W, D, -T, **o), iso(W, 0, -T, **o)], c["ink"], 1.4, c["line"], True)
    s += poly([iso(0, 0, 0, **o), iso(W, 0, 0, **o), iso(W, D, 0, **o), iso(0, D, 0, **o)], c["ink"], 1.6, c["conc"], True)
    for k in range(1, 7):
        t = k * W / 7
        s += poly([iso(t, 1, 0, **o), iso(t, D - 1, 0, **o)], c["navy"], 1.1) + poly([iso(1, t, 0, **o), iso(W - 1, t, 0, **o)], c["navy"], 1.1)
    return s


@icon("components", "Beam-column joint")
def beam_column_joint():
    s = rect(22, 4, 16, 56, c["conc"]) + rect(38, 22, 22, 16, c["conc"])
    s += path("M22 4 V60 M38 4 V22 H60 M60 38 H38 V60", c["ink"], 1.8)
    s += poly([(26, 4), (26, 60)], c["navy"], 1.8) + poly([(34, 4), (34, 60)], c["navy"], 1.8)
    s += path("M60 26 H30 V32", c["navy"], 1.8) + path("M60 34 H30", c["navy"], 1.8)
    for x in (44, 49, 54):
        s += poly([(x, 24), (x, 36)], c["navyM"], 1.1)
    for y in (10, 15, 45, 50, 55):
        s += poly([(24, y), (36, y)], c["navyM"], 1.1)
    return s


@icon("components", "Spread footing")
def spread_footing():
    s = rect(2, 34, 60, 24, c["soil"])
    s += rect(26, 6, 12, 30, c["conc"], c["ink"], 1.8)
    s += rect(10, 36, 44, 12, c["conc"], c["ink"], 1.8)
    s += poly([(13, 45), (51, 45)], c["navy"], 1.8)
    for x in (15, 22, 29, 36, 43, 50):
        s += circ(x, 45, 1, c["navy"])
    for x in range(12, 54, 6):
        s += arrow(x, 58, x, 50, c["amber"], 1.1, 3)
    s += poly([(2, 34), (26, 34)], c["ink"], 1.4) + poly([(38, 34), (62, 34)], c["ink"], 1.4)
    return s


@icon("components", "Hollow-core slab")
def hollow_core():
    s = rect(4, 22, 56, 20, c["conc"], c["ink"], 1.8, 1)
    for x in (12, 24, 36, 48):
        s += ell(x + 2, 31.5, 4.4, 6, c["white"], c["ink"], 1.2)
    for x in (8, 20, 32, 44, 56):
        s += circ(x, 38.5, 1.2, c["navy"])
    return s


@icon("components", "CLT panel (timber)")
def clt_panel():
    cols = ("#E9D3A8", "#D9BC86", "#E9D3A8", "#D9BC86", "#E9D3A8")
    s = ""
    for i, col in enumerate(cols):
        y = 14 + i * 7.2
        s += rect(6, y, 52, 7.2, col)
        if i % 2 == 0:
            for x in range(10, 58, 8):
                s += poly([(x, y + 0.6), (x, y + 6.6)], "#A98549", 0.9)
        else:
            s += path(f"M8 {y + 3.6} q6 -2 12 0 t12 0 t12 0 t12 0", "#A98549", 0.9)
    s += rect(6, 14, 52, 36, "none", "#8B6A33", 1.8)
    return s


@icon("components", "Bolted connection")
def bolted():
    s = rect(4, 18, 34, 14, c["navyT"], c["navy"], 1.8) + rect(26, 32, 34, 14, c["navyT"], c["navy"], 1.8)
    s += rect(20, 24, 24, 16, c["navyM"], c["navy"], 1.6, op=0.95)
    for x in (26, 38):
        for y in (28, 36):
            s += circ(x, y, 2.6, c["ink"]) + circ(x, y, 0.9, c["white"])
    return s


@icon("components", "Welded joint")
def welded():
    s = rect(4, 40, 56, 8, c["navyT"], c["navy"], 1.8)
    s += rect(28, 8, 8, 32, c["navyT"], c["navy"], 1.8)
    s += poly([(28, 40), (22, 40), (28, 34)], c["ink"], 1, c["amber"], True) + poly([(36, 40), (42, 40), (36, 34)], c["ink"], 1, c["amber"], True)
    s += poly([(48, 20), (40, 34)], c["ink"], 1.2) + poly([(48, 20), (58, 20)], c["ink"], 1.2)
    s += poly([(50, 20), (53, 16), (56, 20)], c["ink"], 1.1, c["white"], True)
    return s


@icon("components", "Prestressed beam")
def prestressed():
    s = rect(4, 22, 56, 20, c["conc"], c["ink"], 1.8, 1)
    s += path("M6 29 Q32 50 58 29", c["amber"], 2.2)
    s += rect(1, 26, 5, 6, c["ink"]) + rect(58, 26, 5, 6, c["ink"])
    s += arrow(18, 16, 6, 16, c["amber"], 1.4, 4) + arrow(46, 16, 58, 16, c["amber"], 1.4, 4)
    return s


@icon("components", "FRP strengthening (laminate)")
def frp_laminate():
    s = rect(4, 20, 56, 20, c["conc"], c["ink"], 1.8, 1)
    s += rect(8, 40, 48, 3.4, c["teal"])
    for x in range(10, 56, 4):
        s += poly([(x, 40.4), (x + 2, 43)], c["tealM"], 0.8)
    s += poly([(10, 43), (5, 50), (15, 50)], c["ink"], 1.3, c["white"], True)
    s += poly([(54, 43), (49, 50), (59, 50)], c["ink"], 1.3, c["white"], True)
    s += arrow(32, 6, 32, 19, c["amber"], 1.8, 5)
    return s


@icon("components", "FRP-wrapped column")
def frp_wrap():
    s = rect(22, 4, 20, 56, c["conc"], c["ink"], 1.6)
    for y in range(14, 52, 5):
        s += poly([(21, y + 3), (43, y)], c["teal"], 3)
    s += poly([(21, 12), (43, 12)], c["tealM"], 1) + poly([(21, 53), (43, 53)], c["tealM"], 1)
    return s


@icon("components", "Steel fibres (hooked-end)")
def steel_fibres():
    s = ""
    for (x, y, a) in ((30, 12, -8), (34, 24, 6), (28, 36, -5), (35, 48, 9), (31, 58, -3)):
        g = f'<g transform="translate({x} {y}) rotate({a})">'
        g += path("M-20 3.5 L-16.5 0 H16.5 L20 -3.5", c["ink"], 2.2)
        s += g + "</g>"
    return s


@icon("components", "ICF wall (EPS forms)")
def icf_wall():
    s = rect(10, 8, 12, 48, c["white"], c["mute"], 1.4) + rect(42, 8, 12, 48, c["white"], c["mute"], 1.4)
    rnd = random.Random(31)
    for _ in range(40):
        x = rnd.choice((rnd.uniform(11, 21), rnd.uniform(43, 53)))
        s += circ(x, rnd.uniform(9, 55), 1.1, "none", c["line"], 0.6)
    s += rect(22, 8, 20, 48, c["conc"])
    for y in (18, 32, 46):
        s += poly([(14, y), (50, y)], c["teal"], 1.4)
    s += poly([(28, 8), (28, 56)], c["navy"], 1.6) + poly([(36, 8), (36, 56)], c["navy"], 1.6)
    s += ground(4, 60, 56.5)
    return s


@icon("components", "Concrete cube")
def concrete_cube():
    o = dict(ox=32, oy=38, s=1.0)
    a = 24
    s = poly([iso(0, a, 0, **o), iso(a, a, 0, **o), iso(a, a, a, **o), iso(0, a, a, **o)], c["ink"], 1.6, c["conc"], True)
    s += poly([iso(a, 0, 0, **o), iso(a, a, 0, **o), iso(a, a, a, **o), iso(a, 0, a, **o)], c["ink"], 1.6, c["line"], True)
    s += poly([iso(0, 0, a, **o), iso(a, 0, a, **o), iso(a, a, a, **o), iso(0, a, a, **o)], c["ink"], 1.6, c["concT"], True)
    return s


@icon("components", "Concrete mesostructure")
def mesostructure():
    s = rect(6, 6, 52, 52, c["conc"], rx=2)
    rnd = random.Random(17)
    placed = []
    for _ in range(400):
        r = rnd.uniform(2.2, 6)
        x, y = rnd.uniform(8 + r, 56 - r), rnd.uniform(8 + r, 56 - r)
        if all(math.hypot(x - a, y - b) > r + rr + 1 for a, b, rr in placed):
            placed.append((x, y, r))
    for x, y, r in placed:
        s += ell(x, y, r, r * 0.8, c["line"], c["mute"], 0.8)
    s += rect(6, 6, 52, 52, "none", c["ink"], 1.6, 2)
    return s


@icon("components", "Elastomeric bearing")
def bearing():
    s = rect(6, 10, 52, 8, c["navy"], rx=1)
    for i in range(4):
        y = 20 + i * 7
        s += rect(12, y, 40, 5, c["amberT"], c["ink"], 1, 1)
        s += poly([(12, y + 6), (52, y + 6)], c["mute"], 1.4)
    s += rect(6, 48, 52, 6, c["conc"], c["ink"], 1.4)
    return s


@icon("components", "Expansion joint")
def expansion_joint():
    s = rect(2, 26, 26, 10, c["navy"]) + rect(36, 26, 26, 10, c["navy"])
    s += path("M28 30 Q30 38 32 30 Q34 38 36 30", c["ink"], 1.6)
    for x in (28, 36):
        s += rect(x - 2, 22, 4, 4, c["mute"])
    s += arrow(26, 48, 14, 48, c["amber"], 1.4, 4) + arrow(38, 48, 50, 48, c["amber"], 1.4, 4)
    return s


@icon("components", "Prestressing strand")
def strand():
    s = circ(32, 32, 7.5, c["navyM"], c["navy"], 1.6)
    for k in range(6):
        a = math.radians(k * 60)
        s += circ(32 + 15 * math.cos(a), 32 + 15 * math.sin(a), 7.3, c["navyT"], c["navy"], 1.6)
    return s


@icon("components", "Concrete-filled steel tube")
def cfst():
    s = circ(32, 32, 24, c["navy"]) + circ(32, 32, 20.5, c["conc"])
    rnd = random.Random(4)
    for _ in range(18):
        a, r = rnd.uniform(0, 2 * math.pi), rnd.uniform(0, 17)
        s += circ(32 + r * math.cos(a), 32 + r * math.sin(a), rnd.uniform(1, 2.2), c["line"])
    return s


@icon("components", "Steel-concrete composite beam")
def composite_beam():
    s = rect(4, 10, 56, 14, c["conc"], c["ink"], 1.6, 1)
    for x in (14, 26, 38, 50):
        s += rect(x - 1, 17, 2, 7, c["ink"]) + rect(x - 2.4, 16, 4.8, 2, c["ink"])
    s += path("M14 24 H50 V28 H34 V48 H50 V52 H14 V48 H30 V28 H14 Z", c["navy"], 1.6, c["navyT"], join="miter")
    return s


@icon("components", "Geosynthetic / mesh")
def geogrid():
    s = rect(6, 10, 52, 44, c["soil"], rx=2)
    for k in range(7):
        x = 10 + k * 7.3
        s += poly([(x, 12), (x, 52)], c["teal"], 1.6)
    for k in range(6):
        y = 13 + k * 7.6
        s += poly([(8, y), (56, y)], c["teal"], 1.6)
    return s


# =========================================================== SENSORS (more)
@icon("sensors", "Vibrating-wire gauge")
def vw_gauge():
    s = rect(8, 26, 48, 10, c["concT"], c["ink"], 1.6, 2)
    s += rect(4, 22, 6, 18, c["mute"], rx=1) + rect(54, 22, 6, 18, c["mute"], rx=1)
    s += poly([(10, 31), (54, 31)], c["amber"], 1.1)
    s += rect(26, 21, 12, 20, c["amberT"], c["amber"], 1.6, 2)
    for y in range(24, 39, 3):
        s += poly([(28, y), (36, y)], c["amber"], 0.9)
    s += path("M32 41 C32 50 40 50 42 58", c["ink"], 1.6)
    return s


@icon("sensors", "Clip-on extensometer")
def extensometer():
    s = rect(26, 4, 12, 56, c["conc"], c["ink"], 1.6)
    s += rect(40, 18, 10, 28, c["amberT"], c["amber"], 1.6, 2)
    s += poly([(40, 22), (36, 22), (38, 20)], c["ink"], 1.3) + poly([(40, 42), (36, 42), (38, 44)], c["ink"], 1.3)
    s += path("M50 32 C56 32 54 50 60 52", c["ink"], 1.6)
    s += arrow(18, 22, 18, 12, c["amber"], 1.4, 4) + arrow(18, 42, 18, 52, c["amber"], 1.4, 4)
    s += poly([(14, 22), (22, 22)], c["mute"], 1, dash="2 2") + poly([(14, 42), (22, 42)], c["mute"], 1, dash="2 2")
    return s


@icon("sensors", "Piezometer")
def piezometer():
    s = rect(2, 20, 60, 40, c["soil"])
    s += rect(2, 34, 60, 26, c["water"], op=0.8)
    s += path("M4 34 q3 -1.5 6 0 t6 0 t6 0", c["waterL"], 1.1) + path("M40 34 q3 -1.5 6 0 t6 0 t6 0 t6 0", c["waterL"], 1.1)
    s += rect(29, 8, 6, 44, c["white"], c["ink"], 1.6)
    s += rect(28, 46, 8, 10, c["amber"], rx=1.5)
    s += rect(30.5, 34, 3, 12, c["waterL"])
    s += poly([(2, 20), (62, 20)], c["ink"], 1.8)
    return s


@icon("sensors", "Laser distance sensor")
def laser_distance():
    s = rect(4, 22, 20, 16, c["amberT"], c["amber"], 1.8, 2)
    s += circ(20, 30, 2.4, c["rust"])
    s += poly([(24, 30), (52, 30)], c["rust"], 1.4)
    s += rect(52, 10, 6, 44, c["navyT"], c["navy"], 1.4, 1)
    s += arrow(26, 42, 50, 42, c["ink"], 1.2, 4, both=True)
    return s


@icon("sensors", "Geophone")
def geophone():
    s = rect(2, 38, 60, 22, c["soil"]) + poly([(2, 38), (62, 38)], c["ink"], 1.8)
    s += rect(24, 22, 16, 16, c["amberT"], c["amber"], 1.8, 3)
    s += poly([(32, 38), (32, 54)], c["ink"], 2.6) + poly([(30, 54), (32, 58), (34, 54)], c["ink"], 1, c["ink"], True)
    s += path("M40 28 C48 28 48 20 56 18", c["ink"], 1.6)
    s += arcs(32, 58, 8, 2, 200, 340, c["amber"], 1.2, 5)
    return s


@icon("sensors", "MEMS sensor chip")
def mems():
    s = rect(10, 30, 44, 22, c["navyT"], c["navy"], 1.4, 2)
    s += rect(20, 34, 16, 14, c["ink"], rx=1.5)
    for k in range(4):
        y = 36 + k * 3
        s += poly([(17, y), (20, y)], c["mute"], 1) + poly([(36, y), (39, y)], c["mute"], 1)
    s += circ(46, 41, 2, c["amber"])
    s += arrow(28, 26, 28, 8, c["amber"], 1.6, 4.5) + arrow(28, 26, 44, 18, c["amber"], 1.6, 4.5) + arrow(28, 26, 14, 18, c["amber"], 1.6, 4.5)
    return s


@icon("sensors", "Energy harvesting (solar node)")
def solar_node():
    g = '<g transform="translate(14 8) skewX(-12)">'
    g += rect(0, 0, 30, 18, c["navy"], rx=1)
    for x in (7.5, 15, 22.5):
        g += poly([(x, 0), (x, 18)], c["navyM"], 0.9)
    g += poly([(0, 9), (30, 9)], c["navyM"], 0.9)
    s = g + "</g>"
    s += poly([(28, 26), (28, 36)], c["ink"], 2)
    s += rect(14, 36, 28, 18, c["amberT"], c["amber"], 1.8, 3)
    s += rect(19, 41, 12, 8, c["white"], c["ink"], 1.2, 1) + rect(31, 43, 2, 4, c["ink"]) + rect(20.5, 42.5, 6, 5, c["teal"])
    s += circ(37, 45, 1.8, c["teal"])
    s += ground(4, 60, 56.5)
    return s


@icon("sensors", "RFID / passive tag")
def rfid():
    s = rect(10, 14, 44, 32, c["white"], c["amber"], 1.8, 4)
    for k in range(4):
        m = 4 + k * 3.4
        s += rect(10 + m, 14 + m, 44 - 2 * m, 32 - 2 * m, "none", c["amber"], 1, 2)
    s += rect(29, 27, 6, 6, c["ink"], rx=0.8)
    s += arcs(32, 52, 3, 2, 200, 340, c["amber"], 1.3, 4)
    return s


@icon("sensors", "Strain rosette")
def strain_rosette():
    s = rect(6, 6, 52, 52, c["amberT"], c["amber"], 1.6, 4)
    def grid(angle):
        g = f'<g transform="translate(18 46) rotate({angle})">'
        d = "M8 -4"
        x, up = 8, True
        while x < 30:
            d += f" V{4 if up else -4} H{x + 2.2}"
            x += 2.2
            up = not up
        g += path(d, c["amber"], 1.2)
        return g + "</g>"
    s += grid(0) + grid(-45) + grid(-90)
    s += circ(18, 46, 2.6, c["ink"])
    return s


@icon("sensors", "Distributed fibre sensing")
def dfos():
    s = rect(4, 34, 56, 14, c["conc"], c["ink"], 1.6, 1)
    s += poly([(4, 44.5), (60, 44.5)], c["amber"], 1.6)
    pts = [(x, 26 - 14 * math.sin(math.pi * (x - 6) / 52) + (5 if 30 < x < 34 else 0) * -1.6) for x in range(6, 59)]
    s += poly([(6, 26), (58, 26)], c["mute"], 1, dash="2 2")
    s += poly(pts, c["amber"], 1.8)
    s += path("M32 48 L31 44 L33 40 L32 36", c["ink"], 1.2)
    return s


@icon("sensors", "Corrosion sensor (anode ladder)")
def anode_ladder():
    s = rect(4, 8, 56, 50, c["conc"], c["ink"], 1.6, 1)
    s += poly([(4, 30), (60, 30)], c["rust"], 1, dash="3 2")
    for x in (12, 52):
        s += poly([(x, 12), (x, 50)], c["ink"], 1.6)
    for y in (16, 24, 32, 40, 48):
        s += rect(13, y - 1.4, 38, 2.8, c["amber"] if y > 30 else c["rust"], rx=1)
    return s


@icon("sensors", "Earth pressure cell")
def pressure_cell():
    s = rect(2, 22, 60, 36, c["soil"]) + poly([(2, 22), (62, 22)], c["ink"], 1.6)
    s += ell(32, 42, 20, 5, c["amberT"], c["amber"], 1.8)
    s += path("M52 42 C58 42 56 30 60 26", c["ink"], 1.4)
    for x in (20, 32, 44):
        s += arrow(x, 24, x, 35, c["amber"], 1.4, 4)
    return s


@icon("sensors", "Humidity sensor")
def humidity():
    s = path("M24 10 C30 20 36 26 36 34 A12 12 0 0 1 12 34 C12 26 18 20 24 10 Z", c["navy"], 1.8, c["water"])
    s += rect(38, 30, 20, 22, c["amberT"], c["amber"], 1.6, 3)
    for k in range(3):
        s += poly([(42, 36 + k * 4.5), (54, 36 + k * 4.5)], c["amber"], 1.2)
    s += path("M19 36 A5 5 0 0 0 24 41", c["white"], 1.6)
    return s


@icon("sensors", "Smart aggregate (embedded PZT)")
def smart_aggregate():
    s = rect(6, 12, 52, 44, c["conc"], c["ink"], 1.6, 1)
    s += rect(24, 26, 16, 16, c["line"], c["ink"], 1.2, 2) + rect(28, 32, 8, 4, c["amber"])
    for r in (12, 17):
        s += circ(32, 34, r, "none", c["amber"], 1.1, op=0.7)
    s += path("M36 26 C40 16 46 14 50 6", c["ink"], 1.4)
    return s


@icon("sensors", "Cable tension sensor")
def cable_sensor():
    s = poly([(4, 58), (60, 6)], c["navy"], 3)
    g = '<g transform="translate(32 32) rotate(-42.9)">'
    g += rect(-8, -6, 16, 12, c["amberT"], c["amber"], 1.6, 2)
    for x in (-4, 0, 4):
        g += poly([(x, -6), (x, 6)], c["amber"], 0.9)
    s += g + "</g>"
    s += path("M38 38 C44 46 52 46 58 50", c["ink"], 1.4)
    s += arrow(18, 46, 10, 54, c["amber"], 1.4, 4) + arrow(46, 18, 54, 10, c["amber"], 1.4, 4)
    return s


@icon("sensors", "Sensor cabinet / enclosure")
def cabinet():
    s = rect(14, 8, 36, 46, c["white"], c["ink"], 2, 2)
    s += rect(18, 12, 28, 10, c["navyT"], rx=1) + poly(wave_path(20, 44, 17, 3, 2), c["navy"], 1.1)
    for y in (27, 34, 41):
        s += rect(18, y, 28, 5, c["concT"], c["mute"], 0.8, 1)
        s += circ(42, y + 2.5, 1.1, c["teal"])
    s += rect(18, 54, 6, 4, c["mute"]) + rect(40, 54, 6, 4, c["mute"])
    s += ground(4, 60, 58.5)
    return s


# ======================================== REMOTE SENSING, ROBOTICS & NDT (more)
@icon("remote", "Optical satellite")
def optical_satellite():
    s = poly([(32, 28), (18, 58), (46, 58)], fill=c["teal"], close=True, op=0.14)
    s += poly([(32, 28), (18, 58)], c["teal"], 1.1, dash="2.6 1.6") + poly([(32, 28), (46, 58)], c["teal"], 1.1, dash="2.6 1.6")
    s += rect(4, 10, 18, 10, c["navy"], rx=0.8) + rect(42, 10, 18, 10, c["navy"], rx=0.8)
    s += rect(24, 6, 16, 18, c["white"], c["ink"], 1.8, 1.5)
    s += rect(28, 24, 8, 4, c["ink"]) + circ(32, 15, 3.5, c["navyT"], c["ink"], 1.2)
    s += poly([(6, 58), (58, 58)], c["ink"], 1.8)
    return s


@icon("remote", "Multispectral bands")
def multispectral():
    cols = (c["navyM"], c["tealM"], c["amberM"], c["rustM"])
    s = ""
    for i, col in enumerate(cols):
        d = 5 * (3 - i)
        s += poly([(6 + d, 36 - d), (30 + d, 24 - d), (46 + d, 36 - d), (22 + d, 48 - d)], c["ink"], 1.2, col, True, op=0.95)
    return s


@icon("remote", "Hyperspectral cube")
def hyperspectral():
    o = dict(ox=30, oy=34, s=1.0)
    W, D, H = 22, 22, 18
    s = poly([iso(0, D, 0, **o), iso(W, D, 0, **o), iso(W, D, H, **o), iso(0, D, H, **o)], c["ink"], 1.4, c["navyT"], True)
    rnd = random.Random(3)
    pal = (c["navyM"], c["tealM"], c["tealT"], c["amberT"], c["concT"])
    for i in range(4):
        for j in range(4):
            x0, y0 = i * W / 4, j * D / 4
            s += poly([iso(x0, y0, H, **o), iso(x0 + W / 4, y0, H, **o), iso(x0 + W / 4, y0 + D / 4, H, **o), iso(x0, y0 + D / 4, H, **o)], c["white"], 0.6, rnd.choice(pal), True)
    side = (c["navy"], c["teal"], c["amber"], c["rust"])
    for k in range(4):
        z0 = H * k / 4
        s += poly([iso(W, 0, z0, **o), iso(W, D, z0, **o), iso(W, D, z0 + H / 4, **o), iso(W, 0, z0 + H / 4, **o)], c["white"], 0.6, side[k], True)
    return s


@icon("remote", "UAV LiDAR")
def uav_lidar():
    s = ""
    for x in (8, 20, 32, 44, 56):
        s += poly([(32, 32), (x, 58)], c["rust"], 0.9, op=0.75) + circ(x, 58, 1.4, c["rust"])
    s += poly([(10, 20), (54, 20)], c["ink"], 2)
    for x in (12, 52):
        s += poly([(x, 20), (x, 14)], c["ink"], 1.8) + ell(x, 13, 8, 1.8, c["navyM"], c["navy"], 1.1)
    s += rect(23, 16, 18, 10, c["navy"], rx=3)
    s += rect(28, 26, 8, 6, c["ink"], rx=1)
    return s


@icon("remote", "Mobile mapping vehicle")
def mobile_mapping():
    s = path("M6 44 V36 L14 28 H40 L48 36 H58 V44 Z", c["navy"], 1.6, c["navyT"])
    s += path("M16 30 H26 V36 H11 Z", c["navy"], 1, c["white"]) + path("M29 30 H39 L44 36 H29 Z", c["navy"], 1, c["white"])
    s += rect(22, 22, 12, 6, c["ink"], rx=1) + circ(28, 18, 3.5, c["ink"])
    for x in (16, 48):
        s += circ(x, 45, 4.6, c["ink"]) + circ(x, 45, 1.8, c["white"])
    s += arcs(28, 18, 6, 2, -60, 0, c["rust"], 1.3, 4) + arcs(28, 18, 6, 2, 180, 240, c["rust"], 1.3, 4)
    s += poly([(2, 50), (62, 50)], c["ink"], 1.6)
    return s


@icon("remote", "Wall-climbing robot")
def climbing_robot():
    s = rect(36, 4, 22, 56, c["conc"], c["ink"], 1.4)
    s += path("M43 10 L45 22 L42 30", c["ink"], 1.2)
    s += rect(24, 24, 12, 22, c["navy"], rx=3)
    for y in (26, 41):
        s += rect(33, y, 4, 4, c["ink"], rx=1)
    s += circ(28, 30, 2, c["amber"])
    s += poly([(24, 35), (16, 35)], c["ink"], 1.6) + circ(14, 35, 3, c["white"], c["ink"], 1.4)
    return s


@icon("remote", "Inspection rover (UGV)")
def rover():
    s = rect(12, 32, 40, 12, c["navy"], rx=3)
    for x in (16, 32, 48):
        s += circ(x, 48, 5, c["ink"]) + circ(x, 48, 1.8, c["white"])
    s += poly([(42, 32), (42, 16)], c["ink"], 2) + rect(36, 10, 14, 7, c["white"], c["ink"], 1.6, 2) + circ(45, 13.5, 2, c["navy"])
    s += poly([(18, 32), (18, 24)], c["ink"], 1.4) + circ(18, 22, 2, c["amber"])
    s += poly([(2, 53.5), (62, 53.5)], c["ink"], 1.6)
    return s


@icon("remote", "Underwater ROV")
def rov():
    s = rect(2, 6, 60, 52, c["water"], rx=2)
    s += path("M4 12 q3 -2 6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0", c["waterL"], 1.1)
    s += rect(14, 26, 30, 16, c["amber"], c["ink"], 1.4, 3)
    s += rect(18, 22, 22, 5, c["white"], c["ink"], 1.2, 1)
    s += circ(44, 34, 3, c["navyT"], c["ink"], 1.2)
    s += rect(8, 30, 6, 8, c["mute"], rx=1) + rect(44, 22, 6, 3, c["mute"])
    s += path("M29 22 C29 14 36 14 40 8", c["ink"], 1.2)
    s += poly([(48, 34), (60, 30)], c["amberM"], 1, dash="2 2") + poly([(48, 34), (60, 40)], c["amberM"], 1, dash="2 2")
    return s


@icon("remote", "Smartphone sensing")
def smartphone():
    s = rect(18, 6, 28, 52, c["white"], c["ink"], 2, 5)
    s += rect(21, 12, 22, 36, c["navyT"], rx=1)
    s += poly(wave_path(22, 42, 30, 6, 3, 1.5), c["amber"], 1.4)
    s += rect(28, 52, 8, 2, c["mute"], rx=1)
    s += arcs(46, 14, 4, 2, -70, 0, c["amber"], 1.3, 4)
    return s


@icon("remote", "CCTV / vision camera")
def cctv():
    s = rect(4, 8, 8, 14, c["mute"], rx=1) + poly([(12, 15), (20, 15)], c["ink"], 2)
    g = '<g transform="translate(20 15) rotate(18)">'
    g += rect(0, -6, 26, 12, c["white"], c["ink"], 1.8, 2) + rect(26, -4, 4, 8, c["ink"])
    s += g + "</g>"
    s += poly([(48, 26), (38, 58)], c["amber"], 1, dash="2.6 1.6") + poly([(48, 26), (62, 52)], c["amber"], 1, dash="2.6 1.6")
    s += circ(24, 17, 1.4, c["rust"])
    return s


@icon("remote", "Impact-echo test")
def impact_echo():
    s = rect(4, 30, 56, 26, c["conc"], c["ink"], 1.6, 1)
    s += circ(24, 26, 3.2, c["ink"]) + poly([(24, 23), (16, 8)], c["ink"], 1.8)
    s += rect(36, 22, 8, 8, c["amber"], rx=1.5) + path("M40 22 C40 14 46 12 50 8", c["ink"], 1.4)
    s += path("M24 31 L28 54 L32 31 L36 54 L40 31", c["amber"], 1.2, dash="2.4 1.4")
    return s


@icon("remote", "Half-cell potential")
def half_cell():
    s = rect(4, 34, 56, 22, c["conc"], c["ink"], 1.6, 1)
    s += circ(20, 48, 3, c["rust"])
    s += rect(36, 18, 8, 16, c["amberT"], c["amber"], 1.6, 2) + rect(37, 32, 6, 3, c["ink"])
    s += rect(6, 6, 22, 14, c["white"], c["ink"], 1.6, 2) + path("M11 16 A6 6 0 0 1 23 16", c["navy"], 1.4) + poly([(17, 16), (20, 11)], c["rust"], 1.2)
    s += path("M28 13 C36 13 40 14 40 18", c["ink"], 1.3) + path("M8 20 C8 34 14 44 20 45", c["ink"], 1.3)
    return s


@icon("remote", "Cover meter")
def cover_meter():
    s = rect(4, 30, 56, 26, c["conc"], c["ink"], 1.6, 1)
    for x in (14, 32, 50):
        s += circ(x, 44, 3, c["navy"])
    s += rect(22, 18, 20, 12, c["amberT"], c["amber"], 1.8, 3)
    s += arcs(32, 30, 4, 2, 50, 130, c["amber"], 1.1, 4)
    s += poly([(56, 30), (56, 41)], c["ink"], 1) + head(56, 36, 56, 30, c["ink"], 3) + head(56, 36, 56, 41, c["ink"], 3)
    s += path("M42 24 C50 24 52 14 58 10", c["ink"], 1.4)
    return s


@icon("remote", "Core drilling")
def core_drilling():
    s = rect(4, 30, 30, 28, c["conc"], c["ink"], 1.6, 1)
    s += rect(14, 30, 10, 28, c["white"]) + poly([(14, 30), (14, 58)], c["ink"], 1.2) + poly([(24, 30), (24, 58)], c["ink"], 1.2)
    s += rect(42, 16, 12, 36, c["conc"], c["ink"], 1.6, 2)
    rnd = random.Random(8)
    for _ in range(8):
        s += circ(rnd.uniform(45, 51), rnd.uniform(20, 48), rnd.uniform(1, 1.8), c["line"])
    s += ell(48, 16, 6, 2, c["concT"], c["ink"], 1.4)
    s += rect(16, 6, 6, 20, c["mute"], rx=1)
    return s


@icon("remote", "Visual inspection")
def visual_inspection():
    s = rect(4, 6, 44, 44, c["conc"], rx=1.5)
    s += path("M16 6 L20 18 L17 26 L24 34 L23 50", c["ink"], 1.6)
    s += circ(24, 28, 12, c["white"], c["ink"], 2.4, op=0.55) + circ(24, 28, 12, "none", c["ink"], 2.4)
    s += path("M20 22 L22 26 L19 30", c["ink"], 2.4)
    s += poly([(33, 37), (52, 56)], c["ink"], 5)
    return s


# ======================================= DIGITAL TWIN, DATA & PLATFORMS (more)
@icon("twin", "Knowledge graph")
def knowledge_graph():
    nodes = {"a": (32, 30, c["teal"], 6), "b": (12, 14, c["navy"], 4.5), "c": (52, 12, c["navy"], 4.5), "d": (10, 48, c["amber"], 4.5),
             "e": (50, 50, c["amber"], 4.5), "f": (32, 54, c["navyM"], 3.6), "g": (30, 8, c["navyM"], 3.6)}
    s = ""
    for a, b in ("ab", "ac", "ad", "ae", "af", "bg", "cg", "ef", "bd"):
        s += poly([nodes[a][:2], nodes[b][:2]], c["mute"], 1.3)
    for x, y, col, r in nodes.values():
        s += circ(x, y, r, col, c["white"], 1.2)
    return s


@icon("twin", "API / code")
def api_code():
    s = rect(6, 10, 52, 44, c["white"], c["ink"], 2, 3) + rect(6, 10, 52, 8, c["ink"], rx=3) + rect(6, 15, 52, 3, c["ink"])
    for i, col in enumerate((c["rust"], c["amber"], c["teal"])):
        s += circ(12 + i * 5, 14, 1.4, col)
    s += poly([(22, 28), (15, 35), (22, 42)], c["navy"], 2.4) + poly([(42, 28), (49, 35), (42, 42)], c["navy"], 2.4)
    s += poly([(35, 25), (29, 45)], c["teal"], 2.4)
    return s


@icon("twin", "Data pipeline / workflow")
def pipeline_flow():
    s = ""
    boxes = ((4, c["amber"]), (24, c["navy"]), (44, c["teal"]))
    for x, col in boxes:
        s += rect(x, 24, 16, 16, c["white"], col, 1.8, 3) + rect(x + 4, 28, 8, 8, col, rx=1)
    s += arrow(20, 32, 24, 32, c["ink"], 1.6, 3.5) + arrow(40, 32, 44, 32, c["ink"], 1.6, 3.5)
    s += path("M52 40 C52 54 12 54 12 40", c["mute"], 1.4, dash="2.6 1.6") + head(13, 46, 12, 41, c["mute"], 4)
    return s


@icon("twin", "Digital thread (life cycle)")
def digital_thread():
    s = path("M6 40 C16 20 24 20 32 32 C40 44 48 44 58 24", c["teal"], 2)
    pts = ((6, 40, c["navy"]), (19, 25, c["navy"]), (32, 32, c["amber"]), (45, 41, c["teal"]), (58, 24, c["rust"]))
    for x, y, col in pts:
        s += circ(x, y, 4.2, col, c["white"], 1.4)
    return s


@icon("twin", "GIS location")
def gis_pin():
    s = poly([(4, 46), (22, 38), (42, 46), (60, 38), (60, 58), (42, 60), (22, 54), (4, 60)], c["mute"], 1.2, c["tealT"], True)
    s += poly([(22, 38), (22, 54)], c["mute"], 1) + poly([(42, 46), (42, 60)], c["mute"], 1)
    s += path("M32 50 C24 38 20 32 20 24 A12 12 0 0 1 44 24 C44 32 40 38 32 50 Z", c["rust"], 0, c["rust"])
    s += circ(32, 24, 4.5, c["white"])
    return s


@icon("twin", "Map layers")
def map_layers():
    s = ""
    for i, col in enumerate((c["amberM"], c["tealM"], c["navyM"])):
        dy = i * 9
        s += poly([(32, 36 - dy), (58, 46 - dy), (32, 56 - dy), (6, 46 - dy)], c["white"], 1.4, col, True)
    return s


@icon("twin", "Inspection schedule")
def schedule():
    s = rect(8, 12, 48, 44, c["white"], c["ink"], 2, 3) + rect(8, 12, 48, 10, c["navy"], rx=3) + rect(8, 18, 48, 4, c["navy"])
    s += rect(18, 7, 3, 9, c["ink"], rx=1) + rect(43, 7, 3, 9, c["ink"], rx=1)
    for i in range(4):
        for j in range(3):
            s += rect(13 + i * 10, 26 + j * 9, 7, 6, c["concT"], rx=1)
    s += rect(33, 35, 7, 6, c["amber"], rx=1)
    s += poly([(14, 46), (16.5, 48.5), (20.5, 44)], c["teal"], 1.6)
    return s


@icon("twin", "Cost")
def cost():
    s = ""
    for i in range(4):
        y = 46 - i * 6
        s += ell(24, y + 3, 14, 4, c["amber"], c["ink"], 1.2) + rect(10, y - 1, 28, 4, c["amber"]) + ell(24, y - 1, 14, 4, c["amberM"], c["ink"], 1.2)
        s += poly([(10, y - 1), (10, y + 3)], c["ink"], 1.2) + poly([(38, y - 1), (38, y + 3)], c["ink"], 1.2)
    s += circ(46, 22, 12, c["amberT"], c["amber"], 2)
    s += path("M51 16.5 A7 7 0 1 0 51 27.5", c["amber"], 2) + poly([(39.5, 20), (47, 20)], c["amber"], 1.6) + poly([(39.5, 24), (47, 24)], c["amber"], 1.6)
    return s


@icon("twin", "Carbon footprint")
def carbon():
    s = path("M14 50 C10 30 24 12 52 10 C54 36 40 52 14 50 Z", c["teal"], 1.8, c["tealT"])
    s += path("M14 50 C24 38 34 28 44 20", c["teal"], 1.6)
    s += path("M28 40 L24 32 M36 32 L33 24", c["teal"], 1.3)
    s += circ(52, 50, 8, c["concT"], c["mute"], 1.4) + circ(44, 56, 5, c["concT"], c["mute"], 1.2)
    return s


@icon("twin", "Life-cycle assessment")
def lca():
    s = ""
    R, cx, cy = 20, 32, 32
    for k, col in enumerate((c["navy"], c["teal"], c["amber"])):
        a0, a1 = k * 120 - 80, k * 120 + 20
        p0 = (cx + R * math.cos(math.radians(a0)), cy + R * math.sin(math.radians(a0)))
        p1 = (cx + R * math.cos(math.radians(a1)), cy + R * math.sin(math.radians(a1)))
        s += path(f"M{f2(p0[0])} {f2(p0[1])} A{R} {R} 0 0 1 {f2(p1[0])} {f2(p1[1])}", col, 4.2).replace('stroke-linecap="round"', 'stroke-linecap="butt"')
        pre = (cx + R * math.cos(math.radians(a1 - 6)), cy + R * math.sin(math.radians(a1 - 6)))
        tip = (cx + R * math.cos(math.radians(a1 + 14)), cy + R * math.sin(math.radians(a1 + 14)))
        s += head(pre[0], pre[1], tip[0], tip[1], col, 9)
    s += path("M26 38 C24 28 30 22 40 22 C40 32 34 38 26 38 Z", c["teal"], 0, c["teal"])
    return s


@icon("twin", "Risk matrix")
def risk_matrix():
    s = ""
    for i in range(5):
        for j in range(5):
            score = i + (4 - j)
            col = c["tealM"] if score <= 2 else c["amberM"] if score <= 5 else c["rustM"]
            s += rect(12 + i * 9.4, 6 + j * 9.4, 8.6, 8.6, col, rx=1)
    s += circ(12 + 3 * 9.4 + 4.3, 6 + 1 * 9.4 + 4.3, 2.6, c["ink"])
    s += arrow(9, 54, 9, 6, c["ink"], 1.4, 3.5) + arrow(9, 56, 60, 56, c["ink"], 1.4, 3.5)
    return s


@icon("twin", "Technical report")
def report():
    s = doc_page(14, 6, 36, 50, 9)
    s += rect(19, 13, 18, 3, c["navy"])
    for y in (21, 26, 31):
        s += poly([(19, y), (45, y)], c["mute"], 1.3)
    s += rect(19, 36, 12, 12, c["navyT"]) + poly([(20, 46), (24, 42), (27, 44), (30, 38)], c["navy"], 1.2)
    s += circ(44, 50, 7, c["teal"]) + poly([(40.5, 50), (43, 52.5), (47.5, 47.5)], c["white"], 1.8)
    return s


@icon("twin", "Design code / standard")
def design_code():
    s = path("M6 14 C14 10 24 10 32 16 V54 C24 48 14 48 6 52 Z", c["navy"], 1.8, c["navyT"])
    s += path("M58 14 C50 10 40 10 32 16 V54 C40 48 50 48 58 52 Z", c["navy"], 1.8, c["white"])
    for y in (22, 28, 34, 40):
        s += poly([(11, y), (27, y - 1.5)], c["navyM"], 1.1) + poly([(37, y - 1.5), (53, y)], c["mute"], 1.1)
    s += rect(48, 6, 6, 14, c["rust"]) + poly([(48, 20), (51, 17), (54, 20)], c["white"], 0, c["white"], True)
    return s


@icon("twin", "Cybersecurity")
def cyber():
    s = path("M32 6 L54 14 V30 C54 44 44 53 32 58 C20 53 10 44 10 30 V14 Z", c["navy"], 2, c["navyT"])
    s += rect(24, 30, 16, 13, c["navy"], rx=2) + path("M27 30 V25 A5 5 0 0 1 37 25 V30", c["navy"], 2.2)
    s += circ(32, 36, 1.8, c["white"])
    return s


@icon("twin", "Time synchronisation")
def time_sync():
    s = circ(32, 32, 22, c["white"], c["ink"], 2.2)
    for k in range(12):
        a = math.radians(k * 30)
        s += poly([(32 + 18 * math.cos(a), 32 + 18 * math.sin(a)), (32 + 20.5 * math.cos(a), 32 + 20.5 * math.sin(a))], c["mute"], 1.2)
    s += poly([(32, 32), (32, 18)], c["ink"], 2.2) + poly([(32, 32), (42, 37)], c["ink"], 2.2) + circ(32, 32, 2, c["ink"])
    s += arcs(32, 32, 26, 1, -50, -10, c["teal"], 2) + head(51, 22, 52.3, 27.6, c["teal"], 5)
    return s


@icon("twin", "HPC / server rack")
def server_rack():
    s = rect(16, 4, 32, 56, c["ink"], rx=2)
    for i in range(6):
        y = 8 + i * 8.6
        s += rect(19, y, 26, 6.6, c["navy"], rx=1)
        s += circ(23, y + 3.3, 1, c["teal"] if i % 3 else c["amber"])
        for x in (31, 35, 39):
            s += poly([(x, y + 1.6), (x, y + 5)], c["navyM"], 1)
    return s


@icon("twin", "Stakeholders")
def stakeholders():
    s = ""
    for x, y, col, sc in ((16, 26, c["navyM"], 0.8), (48, 26, c["tealM"], 0.8), (32, 22, c["navy"], 1.0)):
        s += circ(x, y, 6.5 * sc, c["concT"], col, 1.6)
        s += path(f"M{x - 13 * sc} {y + 30 * sc} C{x - 13 * sc} {y + 14 * sc} {x - 6 * sc} {y + 10 * sc} {x} {y + 10 * sc} C{x + 6 * sc} {y + 10 * sc} {x + 13 * sc} {y + 14 * sc} {x + 13 * sc} {y + 30 * sc} Z", col, 0, col)
    return s


@icon("twin", "Version control")
def version_control():
    s = poly([(18, 8), (18, 56)], c["navy"], 2.4)
    s += path("M18 22 C18 30 46 26 46 36 V44", c["teal"], 2.4)
    s += path("M46 44 C46 50 18 46 18 52", c["teal"], 2.4)
    for x, y, col in ((18, 12, c["navy"]), (18, 22, c["navy"]), (18, 36, c["navy"]), (46, 34, c["teal"]), (46, 44, c["teal"]), (18, 54, c["navy"])):
        s += circ(x, y, 3.8, c["white"], col, 2.2)
    return s


@icon("twin", "Web application")
def web_app():
    s = rect(4, 8, 56, 46, c["white"], c["ink"], 2, 3) + rect(4, 8, 56, 9, c["concT"], rx=3) + poly([(4, 17), (60, 17)], c["ink"], 1.4)
    for i, col in enumerate((c["rust"], c["amber"], c["teal"])):
        s += circ(10 + i * 5, 12.5, 1.5, col)
    s += rect(26, 10.5, 28, 4, c["white"], c["line"], 0.8, 2)
    s += rect(8, 21, 14, 29, c["navyT"], rx=1.5)
    s += mini_building(26, 24, 12, 22, 3) + rect(42, 22, 14, 10, c["tealT"], rx=1.5) + rect(42, 36, 14, 14, c["amberT"], rx=1.5)
    return s


@icon("twin", "Data table / asset register")
def data_table():
    s = rect(6, 10, 52, 44, c["white"], c["ink"], 2, 3) + rect(6, 10, 52, 9, c["navy"], rx=3) + rect(6, 15, 52, 4, c["navy"])
    for y in (28, 37, 46):
        s += poly([(6, y), (58, y)], c["line"], 1)
    for x in (22, 40):
        s += poly([(x, 10), (x, 54)], c["line"], 1)
    for y in (23.5, 32.5, 41.5, 50.5):
        s += circ(49, y, 1.6, c["teal"] if y != 41.5 else c["rust"])
    return s


@icon("twin", "Data quality check")
def data_quality():
    s = ""
    for y in (34, 22):
        s += rect(8, y, 32, 10, c["navyT"]) + poly([(8, y), (8, y + 10)], c["navy"], 1.8) + poly([(40, y), (40, y + 10)], c["navy"], 1.8)
        s += path(f"M8 {y + 10} A16 4.5 0 0 0 40 {y + 10}", c["navy"], 1.8, c["navyT"])
    s += ell(24, 22, 16, 4.5, c["white"], c["navy"], 1.8)
    s += circ(46, 44, 11, c["teal"], c["white"], 2) + poly([(40.5, 44), (44.5, 48), (51.5, 40)], c["white"], 2.4)
    return s


@icon("twin", "Alert notification")
def notification():
    s = path("M32 8 C22 8 18 16 18 26 V36 L12 44 H52 L46 36 V26 C46 16 42 8 32 8 Z", c["amber"], 1.8, c["amberT"])
    s += path("M26 48 A6 6 0 0 0 38 48", c["amber"], 1.8)
    s += circ(48, 14, 6, c["rust"], c["white"], 1.4)
    return s


@icon("twin", "Digital twin levels")
def twin_levels():
    s = ""
    labels = ((c["navyT"], c["navy"]), (c["tealT"], c["teal"]), (c["amberT"], c["amber"]))
    for i, (f, col) in enumerate(labels):
        y = 42 - i * 14
        s += poly([(32, y - 8), (58, y + 2), (32, y + 12), (6, y + 2)], col, 1.6, f, True)
    for i, col in enumerate((c["navy"], c["teal"], c["amber"])):
        s += circ(32, 44 - i * 14, 2.2, col)
    return s


# ============================================== AI, ANALYTICS & UNCERTAINTY
@icon("ai", "Gaussian process")
def gaussian_process():
    s = axes()
    xs = [10 + i * 0.5 for i in range(96)]
    mu = lambda x: 34 - 10 * math.sin((x - 10) / 8)
    sd = lambda x: 2 + 7 * (math.sin((x - 10) / 12) ** 2)
    band = [(x, mu(x) - sd(x)) for x in xs] + [(x, mu(x) + sd(x)) for x in reversed(xs)]
    s += poly(band, fill=c["tealT"], close=True)
    s += poly([(x, mu(x)) for x in xs], c["teal"], 2)
    for x in (12, 22, 34, 48, 55):
        s += circ(x, mu(x) + (0.8 if x % 2 else -0.8), 2, c["amber"], c["white"], 0.8)
    return s


@icon("ai", "State estimation (Kalman)")
def kalman():
    s = ""
    pts = ((10, 46), (22, 38), (34, 34), (46, 24), (56, 14))
    s += poly(pts, c["navy"], 1.6, dash="2.6 1.6")
    for i, (x, y) in enumerate(pts):
        r = 7 - i * 1.1
        s += ell(x, y, r, r * 0.65, c["tealT"], c["teal"], 1.2, op=0.9)
        s += circ(x, y, 1.8, c["navy"])
    for x, y in ((12, 42), (24, 41), (33, 30), (48, 27), (54, 16)):
        s += poly([(x - 1.8, y - 1.8), (x + 1.8, y + 1.8)], c["amber"], 1.4) + poly([(x - 1.8, y + 1.8), (x + 1.8, y - 1.8)], c["amber"], 1.4)
    return s


@icon("ai", "Optimisation convergence")
def optimisation():
    s = axes()
    pts = [(x, 18 + 30 * math.exp(-(x - 10) / 9) * (1 + 0.15 * math.sin(x))) for x in [10 + i for i in range(47)]]
    pts = [(x, min(50, y)) for x, y in pts]
    s += poly([(x, 52 - (52 - y)) for x, y in pts], c["navy"], 1.8)
    s += poly([(10, 18), (58, 18)], c["teal"], 1.2, dash="3 2")
    s += circ(56, pts[-1][1], 2.4, c["teal"])
    return s


@icon("ai", "Monte Carlo simulation")
def monte_carlo():
    s = axes()
    rnd = random.Random(14)
    for _ in range(55):
        x, y = rnd.gauss(30, 7), rnd.gauss(34, 6)
        if 12 < x < 56 and 12 < y < 52:
            s += circ(x, y, 1.1, c["navy"], op=0.75)
    for i, h in enumerate((2, 5, 9, 12, 9, 5, 2)):
        s += rect(15 + i * 5, 52 - h - 0.2, 4.2, h, c["amberM"])
    return s


@icon("ai", "Sensitivity (tornado)")
def tornado():
    s = poly([(32, 6), (32, 58)], c["ink"], 1.6)
    for i, (l, r) in enumerate(((22, 20), (17, 14), (12, 10), (8, 7), (5, 4))):
        y = 10 + i * 9.6
        s += rect(32 - l, y, l, 7, c["navy"]) + rect(32, y, r, 7, c["amber"])
    return s


@icon("ai", "Feature importance")
def feature_importance():
    s = poly([(14, 6), (14, 58)], c["ink"], 1.6)
    for i, w in enumerate((42, 30, 22, 14, 8)):
        y = 9 + i * 10
        s += rect(14, y, w, 7, c["teal"] if i == 0 else c["tealM"], rx=1)
    for i in range(5):
        s += circ(8, 12.5 + i * 10, 2, c["navy"])
    return s


@icon("ai", "Decision tree")
def decision_tree():
    return tree_glyph(32, 14, 1.75)


@icon("ai", "Random forest / ensemble")
def random_forest():
    s = tree_glyph(14, 22, 0.75) + tree_glyph(32, 14, 0.75, c["amber"]) + tree_glyph(50, 22, 0.75)
    s += poly([(14, 40), (32, 54)], c["mute"], 1.1, dash="2 2") + poly([(32, 32), (32, 54)], c["mute"], 1.1, dash="2 2") + poly([(50, 40), (32, 54)], c["mute"], 1.1, dash="2 2")
    s += circ(32, 56, 3.2, c["navy"])
    return s


@icon("ai", "Convolutional network")
def cnn():
    s = ""
    for i, (w, h, n) in enumerate(((16, 30, 3), (12, 22, 4), (8, 14, 5))):
        x0 = 6 + i * 16
        for k in range(n):
            d = k * 2.2
            s += rect(x0 + d, 32 - h / 2 - d, w, h, c["tealT"] if i else c["navyT"], c["teal"] if i else c["navy"], 1.1, 1)
    for k in range(4):
        s += circ(56, 22 + k * 6.5, 2.3, c["teal"])
    return s


@icon("ai", "Crack segmentation")
def crack_segmentation():
    s = rect(4, 8, 26, 26, c["conc"], c["ink"], 1.4, 1.5)
    s += path("M9 8 L12 16 L10 22 L17 28 L19 34", c["ink"], 1.6)
    s += rect(34, 30, 26, 26, c["ink"], rx=1.5)
    s += path("M39 30 L42 38 L40 44 L47 50 L49 56", c["rust"], 2.4)
    s += arrow(22, 44, 32, 44, c["teal"], 1.6, 4)
    s += path("M16 34 V44 H22", c["teal"], 1.6)
    return s


@icon("ai", "LLM agent")
def llm_agent():
    s = path("M8 10 H44 A4 4 0 0 1 48 14 V30 A4 4 0 0 1 44 34 H22 L14 41 V34 H8 A4 4 0 0 1 4 30 V14 A4 4 0 0 1 8 10 Z", c["navy"], 1.8, c["navyT"])
    for y, w in ((18, 30), (25, 22)):
        s += poly([(11, y), (11 + w, y)], c["navy"], 1.6)
    s += rect(38, 34, 20, 18, c["teal"], rx=4) + circ(44, 42, 2, c["white"]) + circ(52, 42, 2, c["white"])
    s += poly([(44, 47), (52, 47)], c["white"], 1.4) + poly([(48, 34), (48, 29)], c["teal"], 1.6) + circ(48, 28, 1.6, c["teal"])
    return s


@icon("ai", "Predicted vs measured")
def parity():
    s = axes()
    s += poly([(10, 54), (54, 10)], c["mute"], 1.2, dash="3 2")
    s += poly([(10, 50), (50, 10)], c["mute"], 0.8, dash="1.5 2") + poly([(14, 54), (54, 14)], c["mute"], 0.8, dash="1.5 2")
    rnd = random.Random(6)
    for _ in range(26):
        t = rnd.uniform(14, 50)
        s += circ(t + rnd.gauss(0, 2.2), 64 - t + rnd.gauss(0, 2.2), 1.6, c["navy"], op=0.85)
    return s


@icon("ai", "Reinforcement learning")
def reinforcement():
    s = rect(4, 18, 20, 20, c["teal"], rx=4) + circ(10, 26, 2, c["white"]) + circ(18, 26, 2, c["white"]) + poly([(10, 32), (18, 32)], c["white"], 1.4)
    s += rect(40, 18, 20, 22, c["navyT"], c["navy"], 1.6, 2) + mini_building(45, 22, 10, 14, 2)
    s += path("M24 22 C30 12 34 12 40 22", c["navy"], 1.6) + head(37, 18, 40.5, 22.5, c["navy"], 4.5)
    s += path("M40 36 C34 46 30 46 24 36", c["amber"], 1.6, dash="2.6 1.6") + head(27, 40, 23.5, 35.5, c["amber"], 4.5)
    s += circ(32, 54, 6, c["amberT"], c["amber"], 1.6)
    s += poly([(32, 50.5), (33.2, 53), (35.8, 53.2), (33.8, 55), (34.4, 57.6), (32, 56.2), (29.6, 57.6), (30.2, 55), (28.2, 53.2), (30.8, 53)], fill=c["amber"], close=True)
    return s


@icon("ai", "Model calibration")
def calibration():
    s = axes()
    xs = [10 + i * 0.5 for i in range(96)]
    meas = lambda x: 34 - 14 * math.exp(-(x - 10) / 30) * math.sin((x - 10) / 4.5)
    s += poly([(x, meas(x) + 7 * math.exp(-(x - 10) / 25)) for x in xs], c["mute"], 1.3, dash="2.6 1.6")
    s += poly([(x, meas(x)) for x in xs], c["teal"], 2)
    for x in range(12, 58, 6):
        s += circ(x, meas(x), 1.6, c["amber"])
    return s


@icon("ai", "Data fusion")
def data_fusion():
    s = ""
    srcs = ((8, 12, c["amber"]), (8, 32, c["navy"]), (8, 52, c["teal"]))
    for x, y, col in srcs:
        s += circ(x, y, 4.5, col)
        s += path(f"M13 {y} C26 {y} 26 32 38 32", col, 2)
    s += circ(46, 32, 10, c["white"], c["ink"], 2)
    for k, col in enumerate((c["amber"], c["navy"], c["teal"])):
        s += circ(42 + k * 4, 32, 2.2, col)
    s += arrow(56, 32, 62, 32, c["ink"], 1.6, 4)
    return s


@icon("ai", "Remaining useful life")
def rul():
    s = axes()
    s += poly([(10, 44), (58, 44)], c["rust"], 1.3, dash="3 2")
    hist = [(x, 14 + 0.025 * (x - 10) ** 2) for x in range(10, 34)]
    s += poly(hist, c["navy"], 2)
    x0, y0 = hist[-1]
    s += poly([(x0, y0), (52, 44), (44, 44)], fill=c["amberT"], close=True)
    s += poly([(x0, y0), (48, 44)], c["amber"], 1.6, dash="2.6 1.6")
    s += circ(x0, y0, 2.2, c["navy"]) + arrow(34, 50, 47, 50, c["amber"], 1.3, 3.5, both=True)
    return s


@icon("ai", "Uncertainty quantification")
def uq():
    s = axes()
    xs = [10 + i * 0.4 for i in range(121)]
    for sd, col in ((9, c["navyT"]), (5, c["navyM"])):
        s += poly([(x, 52 - 36 * math.exp(-((x - 33) ** 2) / (2 * sd * sd)) * (5 / sd)) for x in xs] + [(58, 52), (10, 52)], fill=col, close=True, op=0.9)
    s += poly([(33, 10), (33, 54)], c["navy"], 1.3)
    s += arrow(26, 30, 40, 30, c["amber"], 1.3, 3.5, both=True)
    return s


@icon("ai", "Hysteresis loop")
def hysteresis():
    s = poly([(6, 32), (58, 32)], c["mute"], 1.2) + poly([(32, 6), (32, 58)], c["mute"], 1.2)
    s += path("M10 50 C20 42 30 18 54 14 C44 22 34 46 10 50 Z", c["navy"], 1.8, c["navyT"])
    s += path("M14 46 C22 38 30 24 50 18", c["teal"], 1.2, dash="2 1.6")
    return s


# ================================== ACTIONS, HAZARDS & DETERIORATION (more)
@icon("hazards", "Tsunami / storm surge")
def tsunami():
    s = path("M2 50 C10 50 14 22 32 14 C44 9 54 16 52 26 C48 20 40 22 42 30 C44 38 56 40 62 40 V58 H2 Z", c["navy"], 1.8, c["water"])
    s += path("M8 50 C16 46 20 30 30 24", c["waterL"], 1.3)
    s += mini_building(50, 44, 10, 14, 2)
    return s


@icon("hazards", "Landslide")
def landslide():
    s = path("M2 58 V20 C14 18 22 26 34 34 C44 40 52 44 62 46 V58 Z", "none", 0, c["soil"])
    s += path("M2 20 C14 18 22 26 34 34 C44 40 52 44 62 46", c["ink"], 1.8)
    s += path("M14 22 C18 30 18 36 26 42", c["rust"], 1.8, dash="3 2")
    for x, y in ((34, 40), (42, 46), (28, 44)):
        s += circ(x, y, 3, c["soilL"], c["ink"], 1)
    s += arrow(18, 34, 34, 50, c["rust"], 1.8, 5)
    return s


@icon("hazards", "Snow load")
def snow():
    s = mini_building(14, 34, 36, 22, 2)
    s += path("M12 34 C14 26 50 26 52 34 Z", c["navy"], 1.4, c["white"])
    for x, y in ((18, 10), (32, 6), (46, 12), (25, 18), (40, 20)):
        for k in range(3):
            a = math.radians(k * 60)
            s += poly([(x - 3.6 * math.cos(a), y - 3.6 * math.sin(a)), (x + 3.6 * math.cos(a), y + 3.6 * math.sin(a))], c["navyM"], 1.3)
    s += ground(4, 60, 56.5)
    return s


@icon("hazards", "Freeze-thaw")
def freeze_thaw():
    s = rect(4, 30, 56, 26, c["conc"], c["ink"], 1.6, 1)
    s += path("M18 30 L20 38 L16 44 M42 30 L40 36 L45 42 L43 48", c["ink"], 1.4)
    s += path("M8 30 L10 34 L14 31 L18 34 L22 30", c["ink"], 1.1)
    for k in range(3):
        a = math.radians(k * 60)
        s += poly([(20 - 7 * math.cos(a), 14 - 7 * math.sin(a)), (20 + 7 * math.cos(a), 14 + 7 * math.sin(a))], c["navy"], 1.8)
    s += circ(44, 14, 6, c["amber"])
    s += arrow(28, 10, 36, 10, c["mute"], 1.2, 3) + arrow(36, 18, 28, 18, c["mute"], 1.2, 3)
    return s


@icon("hazards", "Chloride ingress")
def chloride():
    s = rect(4, 20, 56, 38, c["conc"], c["ink"], 1.6, 1)
    s += path("M4 34 C18 36 30 30 44 36 C52 39 56 34 60 36", c["amber"], 1.4, dash="3 2")
    rnd = random.Random(9)
    for _ in range(26):
        x = rnd.uniform(6, 58)
        y = rnd.uniform(4, 33) if rnd.random() < 0.55 else rnd.uniform(4, 16)
        s += circ(x, y, 1.3, c["teal"])
    for x in (16, 32, 48):
        s += circ(x, 46, 3.4, c["navy"])
    return s


@icon("hazards", "Carbonation")
def carbonation():
    s = rect(4, 18, 56, 40, c["conc"], c["ink"], 1.6, 1)
    s += rect(4.8, 18.8, 54.4, 12, c["rustT"])
    s += poly([(4, 31), (60, 31)], c["rust"], 1.3, dash="3 2")
    for x in (10, 22, 34, 46, 56):
        s += circ(x, 9, 2.6, c["white"], c["mute"], 1.2) + circ(x + 3, 7.5, 1.6, c["white"], c["mute"], 1)
    for x in (16, 32, 48):
        s += circ(x, 45, 3.4, c["navy"])
    return s


@icon("hazards", "Spalling")
def spalling():
    s = path("M4 16 H60 V50 H46 L42 42 L34 46 L26 40 L20 48 L14 50 H4 Z", c["ink"], 1.6, c["conc"])
    s += poly([(10, 40), (54, 40)], c["rust"], 3.2)
    s += path("M14 50 L20 48 L26 40 L34 46 L42 42 L46 50", c["rust"], 0.9, dash="1.6 1.6")
    s += poly([(26, 52), (30, 50), (33, 54), (29, 57)], c["ink"], 1.2, c["conc"], True)
    s += poly([(40, 54), (43, 53), (44, 57), (40, 58)], c["ink"], 1.2, c["conc"], True)
    return s


@icon("hazards", "Delamination")
def delamination():
    s = rect(4, 34, 56, 22, c["conc"], c["ink"], 1.6, 1)
    s += path("M4 34 H20 C28 34 30 24 44 24 H60 V30 H44 C34 30 30 40 20 40 H4", "none", 0, c["white"])
    s += path("M4 28 H20 C28 28 30 20 44 20 H60", c["ink"], 1.6)
    s += rect(4, 22, 56, 6, c["tealT"], op=0)
    s += path("M4 28 H20 C28 28 30 20 44 20 H60 V26 H44 C34 26 30 34 20 34 H4 Z", c["teal"], 1.4, c["tealT"])
    s += poly([(28, 33), (36, 26)], c["rust"], 1.2, dash="2 1.6")
    return s


@icon("hazards", "Vehicle impact")
def vehicle_impact():
    s = rect(38, 6, 12, 50, c["conc"], c["navy"], 1.6)
    s += path("M4 50 V40 L10 34 H26 L32 40 H36 V50 Z", c["navy"], 1.4, c["navyT"])
    for x in (12, 28):
        s += circ(x, 51, 4, c["ink"])
    pts = []
    for k in range(12):
        r = 8 if k % 2 == 0 else 4
        a = math.radians(k * 30)
        pts.append((38 + r * math.cos(a), 40 + r * math.sin(a)))
    s += poly(pts, c["rust"], 1.2, c["amber"], True)
    s += poly([(2, 55.5), (62, 55.5)], c["ink"], 1.6)
    return s


@icon("hazards", "Cyclone / hurricane")
def cyclone():
    s = path("M32 32 m-4 0 a4 4 0 1 0 8 0 a4 4 0 1 0 -8 0", c["navy"], 2)
    s += path("M36 32 C36 18 22 10 10 16", c["navy"], 3) + path("M28 32 C28 46 42 54 54 48", c["navy"], 3)
    s += path("M32 28 C44 26 54 32 56 42", c["navyM"], 2.4) + path("M32 36 C20 38 10 32 8 22", c["navyM"], 2.4)
    return s


@icon("hazards", "Lightning")
def lightning():
    s = path("M14 26 A10 10 0 0 1 22 12 A12 12 0 0 1 44 12 A9 9 0 0 1 50 28 Z", c["mute"], 1.6, c["concT"])
    s += path("M34 26 L24 42 H32 L26 58 L44 36 H35 L40 26 Z", c["amber"], 1.2, c["amber"])
    return s


@icon("hazards", "Ageing / time")
def ageing():
    s = rect(16, 6, 32, 4, c["ink"], rx=1) + rect(16, 54, 32, 4, c["ink"], rx=1)
    s += path("M20 10 C20 24 30 26 30 32 C30 38 20 40 20 54 H44 C44 40 34 38 34 32 C34 26 44 24 44 10 Z", c["ink"], 1.8, c["white"])
    s += path("M24 20 H40 C38 26 34 28 32 30 C30 28 26 26 24 20 Z", "none", 0, c["amberM"])
    s += path("M22 52 C24 44 30 42 32 42 C34 42 40 44 42 52 Z", "none", 0, c["amber"])
    s += poly([(32, 30), (32, 42)], c["amber"], 1.2, dash="1.2 1.6")
    return s


@icon("hazards", "Rain / precipitation")
def rain():
    s = path("M14 30 A10 10 0 0 1 22 14 A12 12 0 0 1 44 14 A9 9 0 0 1 50 30 Z", c["navy"], 1.6, c["navyT"])
    for x, y in ((18, 38), (28, 42), (38, 38), (48, 42), (23, 50), (43, 50)):
        s += poly([(x, y), (x - 3, y + 7)], c["waterL"], 1.8)
    return s


@icon("hazards", "Creep and shrinkage")
def creep():
    s = axes()
    s += poly([(x, 50 - 30 * (1 - math.exp(-(x - 10) / 10))) for x in [10 + i * 0.5 for i in range(96)]], c["navy"], 2)
    s += poly([(x, 50 - 14 * (1 - math.exp(-(x - 10) / 14))) for x in [10 + i * 0.5 for i in range(96)]], c["amber"], 1.8, dash="3 2")
    return s


# ============================================= MECHANICS & LAB TESTING (more)
@icon("mechanics", "Compression test")
def compression_test():
    s = rect(8, 4, 48, 6, c["ink"], rx=1) + rect(8, 54, 48, 6, c["ink"], rx=1)
    s += rect(10, 10, 4, 44, c["mute"]) + rect(50, 10, 4, 44, c["mute"])
    s += rect(22, 10, 20, 5, c["navy"]) + rect(22, 49, 20, 5, c["navy"])
    s += rect(24, 15, 16, 34, c["conc"], c["ink"], 1.4, 1)
    s += path("M28 15 L32 30 L28 49 M38 15 L34 32 L37 49", c["ink"], 1, dash="2 1.6")
    s += arrow(32, 2, 32, 9, c["amber"], 1.6, 3.6)
    return s


@icon("mechanics", "Tensile test (dog-bone)")
def tensile_test():
    s = rect(22, 2, 20, 12, c["mute"], rx=1) + rect(22, 50, 20, 12, c["mute"], rx=1)
    s += path("M26 6 H38 V18 C38 22 35 22 35 26 V38 C35 42 38 42 38 46 V58 H26 V46 C26 42 29 42 29 38 V26 C29 22 26 22 26 18 Z", c["navy"], 1.6, c["navyT"])
    s += path("M29 32 L31 31 L33 33 L35 32", c["rust"], 1.2)
    s += arrow(50, 22, 50, 8, c["amber"], 1.6, 4.5) + arrow(50, 42, 50, 56, c["amber"], 1.6, 4.5)
    return s


@icon("mechanics", "Four-point bending test")
def four_point_bending():
    s = rect(4, 28, 56, 12, c["conc"], c["ink"], 1.6, 1)
    s += circ(10, 43, 3, c["white"], c["ink"], 1.4) + circ(54, 43, 3, c["white"], c["ink"], 1.4)
    s += circ(24, 25, 3, c["white"], c["ink"], 1.4) + circ(40, 25, 3, c["white"], c["ink"], 1.4)
    s += rect(20, 16, 24, 4, c["navy"]) + arrow(32, 4, 32, 15, c["amber"], 1.8, 5)
    s += path("M30 40 L31 36 L29 33 M35 40 L34 35", c["ink"], 1)
    s += ground(2, 62, 46.5)
    return s


@icon("mechanics", "Notched prism (3PB, CMOD)")
def notched_prism():
    s = path("M4 28 H60 V40 H33.4 V34 H30.6 V40 H4 Z", c["ink"], 1.6, c["conc"])
    rnd = random.Random(19)
    for _ in range(12):
        x, y, a = rnd.uniform(8, 56), rnd.uniform(30, 38), rnd.uniform(0, math.pi)
        if not 28 < x < 36:
            s += poly([(x - 2.5 * math.cos(a), y - 1.2 * math.sin(a)), (x + 2.5 * math.cos(a), y + 1.2 * math.sin(a))], c["ink"], 0.9)
    s += rect(27, 41, 10, 3, c["amber"], rx=1) + arrow(24, 50, 40, 50, c["amber"], 1.2, 3.5, both=True)
    s += circ(10, 43, 3, c["white"], c["ink"], 1.4) + circ(54, 43, 3, c["white"], c["ink"], 1.4)
    s += circ(32, 25, 3, c["white"], c["ink"], 1.4) + arrow(32, 6, 32, 21, c["amber"], 2, 5.5)
    return s


@icon("mechanics", "Pull-out test")
def pullout():
    s = rect(10, 30, 44, 28, c["conc"], c["ink"], 1.6, 1)
    s += rect(30, 14, 4, 34, c["navy"])
    for y in range(32, 48, 3):
        s += poly([(29, y), (35, y + 1.4)], c["navyM"], 1)
    s += rect(22, 22, 20, 8, c["mute"], rx=1)
    s += arrow(32, 12, 32, 2, c["amber"], 2, 5)
    return s


@icon("mechanics", "Cantilever beam")
def cantilever():
    s = poly([(10, 10), (10, 54)], c["ink"], 2.2)
    for y in range(12, 54, 5):
        s += poly([(5, y + 4), (10, y - 1)], c["mute"], 1.1)
    s += rect(10, 26, 46, 6, c["navy"], rx=1)
    s += path("M10 29 Q36 30 56 42", c["teal"], 1.6, dash="3 1.6")
    s += arrow(53, 8, 53, 24, c["amber"], 2, 5)
    return s


@icon("mechanics", "Stress-strain curve")
def stress_strain():
    s = axes()
    pts = [(10, 54), (22, 22)] + [(22 + t, 22 - 6 * math.sin(math.pi * t / 30)) for t in range(0, 31, 2)] + [(54, 28)]
    s += poly(pts, c["navy"], 2)
    s += circ(54, 28, 2.4, c["rust"])
    return s


@icon("mechanics", "Load-CMOD (softening)")
def load_cmod():
    s = axes()
    xs = [10 + i * 0.4 for i in range(121)]
    def f(x):
        u = x - 10
        if u < 4:
            return 52 - 9.5 * u
        return 52 - (14 + 24 * math.exp(-(u - 4) / 6) + 10 * (1 - math.exp(-(u - 4) / 8)) * math.exp(-(u - 4) / 40))
    s += poly([(x, f(x)) for x in xs], c["navy"], 2)
    s += poly([(10, 52), (14, 14)], c["mute"], 1, dash="2 2")
    return s


@icon("mechanics", "Mohr's circle")
def mohr():
    s = poly([(4, 32), (60, 32)], c["ink"], 1.4) + poly([(12, 6), (12, 58)], c["ink"], 1.4)
    s += circ(36, 32, 18, c["navyT"], c["navy"], 1.8)
    a = math.radians(-35)
    p, q = (36 + 18 * math.cos(a), 32 + 18 * math.sin(a)), (36 - 18 * math.cos(a), 32 - 18 * math.sin(a))
    s += poly([p, q], c["teal"], 1.6) + circ(*p, 2.2, c["teal"]) + circ(*q, 2.2, c["teal"])
    s += circ(36, 32, 1.6, c["navy"])
    return s


@icon("mechanics", "Section strain and stress")
def section_diagram():
    s = rect(6, 10, 14, 44, c["conc"], c["ink"], 1.6)
    s += circ(10, 48, 1.8, c["navy"]) + circ(16, 48, 1.8, c["navy"])
    s += poly([(28, 10), (28, 54)], c["ink"], 1.2)
    s += poly([(28, 10), (22, 10), (34, 54), (28, 54)], c["navy"], 1.4, c["navyT"], True)
    s += poly([(44, 10), (44, 54)], c["ink"], 1.2)
    s += path("M44 10 H36 C36 18 40 22 44 26 Z", c["amber"], 1.4, c["amberT"])
    s += arrow(44, 48, 56, 48, c["navy"], 1.8, 4.5)
    s += poly([(4, 26), (60, 26)], c["mute"], 0.9, dash="2 2")
    return s


@icon("mechanics", "Bending moment diagram")
def bmd():
    s = poly([(6, 22), (58, 22)], c["navy"], 3)
    s += poly([(6, 24), (3, 29), (9, 29)], c["ink"], 1.2, c["white"], True) + poly([(58, 24), (55, 29), (61, 29)], c["ink"], 1.2, c["white"], True)
    s += arrow(32, 6, 32, 20, c["amber"], 1.8, 5)
    s += poly([(6, 34), (32, 56), (58, 34)], c["navy"], 1.6, c["navyT"], True)
    s += poly([(6, 34), (58, 34)], c["ink"], 1.2)
    return s


@icon("mechanics", "Strut-and-tie model")
def strut_tie():
    s = rect(6, 14, 52, 36, c["concT"], c["ink"], 1.6, 1)
    s += poly([(12, 44), (32, 20)], c["navy"], 2.6, dash="4 2") + poly([(52, 44), (32, 20)], c["navy"], 2.6, dash="4 2")
    s += poly([(12, 44), (52, 44)], c["amber"], 2.6)
    for p in ((12, 44), (52, 44), (32, 20)):
        s += circ(*p, 2.4, c["white"], c["ink"], 1.3)
    s += arrow(32, 2, 32, 13, c["amber"], 1.8, 4.5)
    return s


@icon("mechanics", "Tuned mass damper")
def tmd():
    s = mini_building(14, 22, 30, 34, 3)
    s += rect(20, 8, 14, 9, c["amber"], rx=1.5)
    s += poly([(14, 12.5), (17, 12.5), (18, 10), (19, 15), (20, 12.5)], c["ink"], 1.1)
    s += poly([(34, 12.5), (37, 12.5)], c["ink"], 1.1) + path("M37 10 V15 M38 11 H42 M38 14 H42", c["ink"], 1.1)
    s += poly([(42, 12.5), (44, 12.5)], c["ink"], 1.1)
    s += poly([(14, 10), (14, 22)], c["ink"], 1.2) + poly([(44, 10), (44, 22)], c["ink"], 1.2)
    s += circ(23, 18.5, 1.3, c["ink"]) + circ(31, 18.5, 1.3, c["ink"])
    s += ground(4, 60, 56.5)
    return s


@icon("mechanics", "Reaction frame test")
def reaction_frame():
    s = rect(6, 6, 6, 50, c["navy"]) + rect(52, 6, 6, 50, c["navy"]) + rect(6, 6, 52, 6, c["navy"])
    s += rect(28, 12, 8, 12, c["navyT"], c["navy"], 1.4) + rect(30.5, 24, 3, 6, c["mute"])
    s += rect(14, 30, 36, 8, c["conc"], c["ink"], 1.4)
    s += poly([(18, 38), (15, 43), (21, 43)], c["ink"], 1.2, c["white"], True) + poly([(46, 38), (43, 43), (49, 43)], c["ink"], 1.2, c["white"], True)
    s += rect(2, 56, 60, 4, c["mute"])
    return s


# ---------------------------------------------------------------- apply layout
for ic in ICONS:
    for cat, keys in REASSIGN.items():
        if ic["key"] in keys:
            ic["cat"] = cat
    if ic["cat"] == "structures":
        ic["cat"] = "infra"
