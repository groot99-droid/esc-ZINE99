"""The Measure (1D): slip-glazed terracotta.

Unmarked red clay vessels dipped in cream slip with sgraffito lines scratched through, an amber pour,
tallies scratched into a slip band (docs/graphic_styles.json). Clay is lit as fired earthenware: a
roughened body, a soft sheen where the slip is glazed. No vessel carries a number or a mark of quantity
(DESIGN.md section 11: unmarked); the page tells them apart by shape: a cup (3), a jug (5), a jar (8). The
unit is the lull, invented; nothing here names a substance, a source or a real amount. The toad appears
only as a stamp in the Last Toad's clay seal."""
import math

from artkit import Art, asset, f, sibling

kit = sibling(__file__, "_kit")
G, M = kit.G, "measure"
TERRA, TERRA2, TERRADK, SLIP, AMBER = kit.TERRA, kit.TERRA2, kit.TERRADK, kit.SLIP, kit.AMBER
WATER = "#cfe0e2"


def clay(a, spec=0.0, tex=0.7, bevel=5):
    return kit.material(a, bevel=bevel, blur=bevel * .8, tex=tex, freq=0.06, flat=0.93, spec=spec, spec_exp=22)


def tiles(a, y0=0, dark=False):
    a.rect(0, 0, a.w, a.h, fill=TERRADK)
    a.open("g", filter=clay(a, 0, 0.9, 3))
    for i in range(0, a.w, 160):
        for j in range(y0, a.h, 120):
            c = a.rng.choice((TERRA, "#a85b33", "#b86d42", TERRA2))
            a.rect(i + 4, j + 4, 152, 112, rx=4, fill=c)
    a.close()
    kit.mottle(a, 0, 0, a.w, a.h, TERRADK, 0.35, 0.01)
    kit.mottle(a, 0, 0, a.w, a.h, SLIP, 0.12, 0.02)


def vessel_d(kind, cx, base):
    if kind == 3:      # a cup: low, open, straight-flared
        return (f"M{cx - 52},{base - 110} L{cx + 52},{base - 110} L{cx + 40},{base - 12} Q{cx + 36},{base} {cx + 24},{base} "
                f"L{cx - 24},{base} Q{cx - 36},{base} {cx - 40},{base - 12}Z")
    if kind == 5:      # a jug: round belly, a neck, a pinched spout
        return (f"M{cx - 30},{base - 190} L{cx + 22},{base - 190} L{cx + 44},{base - 204} L{cx + 34},{base - 180} "
                f"C{cx + 40},{base - 150} {cx + 88},{base - 120} {cx + 80},{base - 60} C{cx + 74},{base - 20} {cx + 50},{base} {cx + 30},{base} "
                f"L{cx - 30},{base} C{cx - 50},{base} {cx - 74},{base - 20} {cx - 80},{base - 60} "
                f"C{cx - 88},{base - 120} {cx - 40},{base - 150} {cx - 30},{base - 180}Z")
    return (f"M{cx - 44},{base - 260} L{cx + 44},{base - 260} L{cx + 40},{base - 236} C{cx + 120},{base - 210} "
            f"{cx + 116},{base - 80} {cx + 70},{base - 10} Q{cx + 60},{base} {cx + 44},{base} L{cx - 44},{base} "
            f"Q{cx - 60},{base} {cx - 70},{base - 10} C{cx - 116},{base - 80} {cx - 120},{base - 210} {cx - 40},{base - 236}Z")


def vessel(a, kind, cx, base):
    d = vessel_d(kind, cx, base)
    h = {3: 110, 5: 204, 8: 260}[kind]
    a.path(d, fill="#000", opacity=0.3, transform="translate(8 8)")
    clip = a.clip(f'<path d="{d}"/>')
    a.open("g", filter=clay(a, 0.35))
    a.path(d, fill=TERRA)
    a.open("g", clip_path=clip)
    dip = base - h * .3
    a.path(f"M{cx - 140},{dip} Q{cx - 60},{dip + 14} {cx},{dip - 4} T{cx + 140},{dip + 6} L{cx + 140},{base - h - 20} "
           f"L{cx - 140},{base - h - 20}Z", fill=SLIP)
    for k in range(4):                                   # sgraffito: lines scratched through the slip to the red
        y = base - h * (0.5 + k * 0.1)
        a.path(f"M{cx - 120},{y} Q{cx - 40},{y - 12} {cx},{y} T{cx + 120},{y}", fill="none", stroke=TERRA2, stroke_width=3)
    for k in range(7):
        x = cx - 90 + k * 30
        a.path(f"M{x},{base - h * .42} l8,-14 l8,14", fill="none", stroke=TERRA2, stroke_width=2.5)
    a.close()
    a.close()
    if kind == 5:                                         # the jug's handle
        a.path(f"M{cx - 26},{base - 170} C{cx - 110},{base - 170} {cx - 110},{base - 80} {cx - 70},{base - 70}", fill="none",
               stroke=TERRA, stroke_width=14, filter=clay(a, 0.2, 0.5, 4))
    mouth = {3: (cx, base - 110, 52), 5: (cx - 4, base - 190, 26), 8: (cx, base - 260, 44)}[kind]
    a.ellipse(mouth[0], mouth[1], mouth[2], 9, fill=TERRADK)


for _k, _name, _w, _h in ((3, "cup", 200, 160), (5, "jug", 240, 240), (8, "jar", 280, 300)):
    def _fn(a: Art, _k=_k):
        vessel(a, _k, a.w / 2, a.h - 20)
    _fn.__doc__ = (f"The {_name}, the vessel of {_k} lulls, unmarked: red clay dipped in cream slip to a wavy line above "
                   f"the foot, a band of sgraffito lines and zigzags scratched through to the red, a soft glaze sheen; its "
                   f"mouth dark. Nothing on it says how much it holds: the shape is the only mark.")
    asset(G, f"measure-vessel-{_k}", group="pieces", title=f"The Measure: the {_name} ({_k} lulls, unmarked)", w=_w, h=_h,
          row=kit.row(M, "Pieces: the three vessels"))(_fn)


@asset(G, "measure-level", group="pieces", title="The Measure: an amber level (in a vessel's mouth)", w=120, h=30,
       row=kit.row(M, "Pieces: levels and pours"))
def level(a: Art):
    """The amber surface seen in a vessel's mouth: a glossy amber ellipse with a light on it; scale and lay it
    over a mouth to show the vessel is not empty."""
    a.ellipse(60, 15, 56, 12, fill=AMBER, filter=kit.material(a, bevel=2, blur=2, flat=0.95, spec=1.2, spec_exp=30))


def pour(a, color, spec=1.0):
    d = "M30,10 C80,0 120,40 120,110 C120,170 110,220 112,250 L100,250 C98,220 106,170 104,110 C104,50 70,20 30,22Z"
    a.path(d, fill=color, filter=kit.material(a, bevel=3, blur=2, flat=0.95, spec=spec, spec_exp=26))
    a.ellipse(106, 252, 20, 6, fill=color, opacity=0.8)


@asset(G, "measure-pour-amber", group="pieces", title="The Measure: an amber pour", w=160, h=260,
       row=kit.row(M, "Pieces: levels and pours"))
def pour_amber(a: Art):
    """A pour of the sacrament from a lip at the top left, falling in a thick amber rope with a glossy light."""
    pour(a, AMBER)


@asset(G, "measure-pour-water", group="pieces", title="The Measure: a pour of spring water", w=160, h=260,
       row=kit.row(M, "Pieces: levels and pours"))
def pour_water(a: Art):
    """A pour of spring water for the Ghost's flask (The Measure 1): the same rope, clear and pale."""
    pour(a, WATER, 1.4)


@asset(G, "measure-pour-earth", group="pieces", title="The Measure: poured to the earth (a dull splash)", w=260, h=100,
       row=kit.row(M, "Pieces: levels and pours"))
def pour_earth(a: Art):
    """What is poured to the earth: a dark wet stain spreading on the tiles with a few drops, soaking in."""
    a.path("M20,60 C40,30 110,26 150,40 C200,30 250,50 240,70 C220,92 150,88 110,84 C60,90 10,84 20,60Z", fill="#6b3a1e",
           opacity=0.75, filter=kit.material(a, bevel=2, blur=3, tex=0.6, freq=0.08, flat=0.9, spec=0.5))
    for x, y in ((40, 30), (200, 24), (230, 88), (70, 92)):
        a.circle(x, y, 5, fill="#6b3a1e", opacity=0.8)


def bowl(a, full):
    d = "M20,40 L300,40 Q300,150 160,170 Q20,150 20,40Z"
    a.path(d, fill="#000", opacity=0.3, transform="translate(6 8)")
    a.open("g", filter=clay(a, 0.4))
    a.path(d, fill=SLIP)
    a.path("M30,110 Q160,140 290,110 L290,200 L30,200Z", fill=TERRA, clip_path=a.clip(f'<path d="{d}"/>'))
    a.close()
    a.ellipse(160, 40, 140, 22, fill=TERRA2)
    a.ellipse(160, 42, 128, 17, fill=AMBER if full else "#6f3a20",
              filter=kit.material(a, bevel=2, blur=2, flat=0.95, spec=1.1 if full else 0, spec_exp=30))
    for k in range(4):                                     # the four incised strokes: the target, not a quantity mark
        a.line(118 + k * 28, 76, 118 + k * 28, 116, stroke=TERRA2, stroke_width=5, stroke_linecap="round")


@asset(G, "measure-bowl", group="pieces", title="The Measure: a pilgrim's bowl (empty)", w=320, h=190,
       row=kit.row(M, "Pieces: the bowl"))
def bowl_empty(a: Art):
    """A pilgrim's bowl: a wide cream-slipped bowl with a red foot, four strokes incised on its side for the
    four lulls it takes, its inside dark and empty."""
    bowl(a, False)


@asset(G, "measure-bowl-full", group="pieces", title="The Measure: a pilgrim's bowl (measured)", w=320, h=190,
       row=kit.row(M, "Pieces: the bowl"))
def bowl_full(a: Art):
    """The same bowl measured: its inside a glossy amber surface."""
    bowl(a, True)


def flask(a, full):
    d = ("M70,250 C30,236 22,170 40,130 C52,104 70,96 76,90 L76,40 L104,40 L104,90 C110,96 128,104 140,130 "
         "C158,170 150,236 110,250Z")
    a.path(d, fill="#000", opacity=0.3, transform="translate(6 8)")
    clip = a.clip(f'<path d="{d}"/>')
    a.path(d, fill="#efe9dc", filter=clay(a, 0.6, 0.3))
    if full:
        a.rect(0, 150, 180, 120, fill=WATER, opacity=0.5, clip_path=clip)
    a.line(26, 150, 154, 150, stroke=kit.SKY, stroke_width=4)             # the glaze line inside
    a.rect(72, 30, 36, 14, rx=4, fill=TERRA2)


@asset(G, "measure-flask", group="pieces", title="The Measure: the Ghost's flask (white, glaze line)", w=180, h=270,
       row=kit.row(M, "Pieces: the Ghost's flask"))
def flask_empty(a: Art):
    """The Ghost's travelling flask: white-glazed, a thin pale-blue glaze line round it inside to which the
    water must come, no more and no less; never used for the sacrament. Empty."""
    flask(a, False)


@asset(G, "measure-flask-true", group="pieces", title="The Measure: the Ghost's flask, filled to the line", w=180, h=270,
       row=kit.row(M, "Pieces: the Ghost's flask"))
def flask_true(a: Art):
    """The flask filled exactly: clear water showing pale through the white glaze up to the blue line."""
    flask(a, True)


def toad(a, state):
    d = kit.jar_d(130, 290, 200, 250)
    a.path(d, fill="#000", opacity=0.3, transform="translate(8 8)")
    a.path(d, fill={"open": AMBER, "last": "#b47a24", "broken": "#b47a24", "empty": "#7a4226"}[state],
           filter=clay(a, 0 if state == "empty" else 0.9, 0.5))
    if state in ("open", "empty"):
        a.ellipse(130, 42, 42, 9, fill=TERRADK)
        if state == "open":
            a.ellipse(130, 44, 34, 6, fill=AMBER, filter=kit.material(a, bevel=2, blur=1.5, spec=1.2))
        return
    for y in (80, 94):                                     # the cord
        a.path(f"M44,{y} Q130,{y + 12} 216,{y}", fill="none", stroke="#5a4636", stroke_width=5)
    if state == "last":
        a.circle(130, 40, 40, fill="#a99e8a", filter=clay(a, 0, 0.8, 4))
        kit.toad_stamp(a, 130, 40, 40, color="#5a4636", sw=3)
    else:
        a.path("M90,42 A40,40 0 0 1 128,2 L122,30 L138,44 L126,80 A40,40 0 0 1 90,42Z", fill="#a99e8a",
               filter=clay(a, 0, 0.8, 4), transform="rotate(-20 110 40) translate(-30 10)")
        a.path("M132,2 A40,40 0 0 1 170,42 A40,40 0 0 1 130,80 L142,44 L126,30Z", fill="#a99e8a",
               filter=clay(a, 0, 0.8, 4), transform="rotate(18 150 40) translate(34 14)")
        a.ellipse(130, 42, 42, 9, fill=TERRADK)


@asset(G, "measure-toad-open", group="pieces", title="The Measure: an open Toad", w=260, h=310,
       row=kit.row(M, "Pieces: the Toads"))
def toad_open(a: Art):
    """An open Toad, the store the measure is filled from: a big round jar glazed amber, its mouth showing
    the amber within. Nothing returns to it."""
    toad(a, "open")


@asset(G, "measure-toad-empty", group="pieces", title="The Measure: an open Toad, spent", w=260, h=310,
       row=kit.row(M, "Pieces: the Toads"))
def toad_empty(a: Art):
    """An open Toad poured out: dull brown clay where the glaze looked full, its mouth dark."""
    toad(a, "empty")


@asset(G, "measure-toad-last", group="pieces", title="The Measure: the Last Toad, sealed", w=260, h=310,
       row=kit.row(M, "Pieces: the Toads"))
def toad_last(a: Art):
    """The Last Toad, set apart: a darker amber jar bound twice with cord and stopped with a clay disc pressed
    with a toad, the only place a toad appears."""
    toad(a, "last")


@asset(G, "measure-toad-last-broken", group="pieces", title="The Measure: the Last Toad, its seal broken", w=260, h=310,
       row=kit.row(M, "Pieces: the Toads"))
def toad_last_broken(a: Art):
    """The Last Toad with its seal broken: the clay disc in two pieces fallen apart either side of the open
    mouth, the cord still round it. There will never be more."""
    toad(a, "broken")


@asset(G, "measure-basin", group="pieces", title="The Measure: the altar's basin (an offering)", w=360, h=160,
       row=kit.row(M, "Pieces: the basin"))
def basin(a: Art):
    """The altar's basin, for Zora's offering: a broad shallow terracotta basin on a low foot, slipped cream
    inside with a ring of scratched waves, empty."""
    d = "M10,40 L350,40 Q340,120 180,140 Q20,120 10,40Z"
    a.path(d, fill=TERRA, filter=clay(a, 0.3))
    a.ellipse(180, 40, 170, 26, fill=SLIP, filter=clay(a, 0.4, 0.4, 3))
    for k in range(10):
        a.path(f"M{50 + k * 27},44 q7,-6 14,0", fill="none", stroke=TERRA2, stroke_width=2.5)
    a.rect(140, 136, 80, 20, rx=4, fill=TERRA2)


def floor_bg(a, spring):
    tiles(a)
    if spring:
        a.rect(0, 0, 1280, 300, fill="#5d4a3a", filter=kit.material(a, bevel=2, blur=2, tex=1, freq=0.02, flat=0.9))
        a.rect(520, 120, 240, 200, rx=20, fill=TERRA2, filter=clay(a, 0.2, 0.7, 6))
        a.ellipse(640, 140, 110, 22, fill=WATER, opacity=0.8)
        a.path("M640,60 q4,40 0,80", fill="none", stroke=WATER, stroke_width=10, opacity=0.7)
        a.rect(610, 40, 60, 24, rx=6, fill=TERRA, filter=clay(a, 0.2))
    a.vignette(0.45, "#2a140a")


@asset(G, "measure-floor-altar", group="backdrops", title="The Measure: the altar's terracotta floor (Measure 2)", w=1280,
       h=720, row=kit.row(M, "Backdrops"))
def floor_altar(a: Art):
    """The altar's floor: large square terracotta tiles in uneven reds, dark joints, worn smooth and stained,
    the light falling off at the edges."""
    floor_bg(a, False)


@asset(G, "measure-floor-spring", group="backdrops", title="The Measure: the spring in the cave (Measure 1)", w=1280,
       h=720, row=kit.row(M, "Backdrops"))
def floor_spring(a: Art):
    """The spring at Snakehead: the cave wall dark at the top, a terracotta trough built into it with a clay
    spout running clear water into it, and the tiled floor in front."""
    floor_bg(a, True)


@asset(G, "measure-slip-band", group="ui", title="The Measure: the slip band for tallies (blank)", w=1280, h=96,
       row=kit.row(M, "The slip band: tallies"))
def slip_band(a: Art):
    """The band across the top of the page: a strip of cream slip brushed over red clay, its edges ragged where
    the brush ran out, blank for tallies to be scratched in."""
    a.rect(0, 0, 1280, 96, fill=TERRA, filter=clay(a, 0, 0.6, 2))
    a.path("M10,14 L1270,10 L1274,84 L6,88Z", fill=SLIP, filter=kit.material(a, bevel=2, blur=2, tex=0.8, freq=0.05, flat=0.96))
    for k in range(30):
        x = a.rng.uniform(10, 1270)
        a.line(x, 12, x + a.rng.uniform(10, 40), 14, stroke=TERRA, stroke_width=2, opacity=0.5)


@asset(G, "measure-tally", group="ui", title="The Measure: a tally (one pour)", w=24, h=60, row=kit.row(M, "The slip band: tallies"))
def tally(a: Art):
    """One tally scratched through the slip to the red clay: a single upright stroke with a burr at its ends."""
    a.path("M12,6 L10,54", fill="none", stroke=TERRA2, stroke_width=5, stroke_linecap="round",
           filter=kit.material(a, bevel=1.5, blur=0.8, incise=True))


@asset(G, "measure-tally-crossed", group="ui", title="The Measure: a crossed tally (a lull poured to the earth)", w=48,
       h=60, row=kit.row(M, "The slip band: tallies"))
def tally_crossed(a: Art):
    """A crossed tally for a lull poured to the earth: two strokes scratched across each other through the slip."""
    a.open("g", filter=kit.material(a, bevel=1.5, blur=0.8, incise=True))
    a.path("M8,8 L40,52 M40,8 L8,52", fill="none", stroke=TERRA2, stroke_width=5, stroke_linecap="round")
    a.close()


@asset(G, "measure-hint", group="ui", title="The Measure: the hint outline (slip trail)", w=200, h=200,
       row=kit.row(M, "Hints"))
def hint(a: Art):
    """The hint: a ring of cream slip trailed round a vessel's place, dotted as a slip-trailer leaves it, to
    outline the pour that starts a waste-free solution."""
    for k in range(36):
        t = 2 * math.pi * k / 36
        a.circle(100 + 86 * math.cos(t), 100 + 86 * math.sin(t), 5, fill=SLIP,
                 filter=kit.material(a, bevel=2, blur=1, flat=0.95, spec=0.4) if k == 0 else None)
