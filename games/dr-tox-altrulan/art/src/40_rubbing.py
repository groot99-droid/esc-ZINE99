"""Rubbing (1D): heelball brass rubbing.

Black heelball wax rubbed over white paper laid on an engraved brass: the rubbed field black with every
engraved line left white, the rest still blank paper (docs/graphic_styles.json). Two inks only, wax black
and paper white, and the grey of an unrubbed impression. Each face comes as a pair: the blank sheet laid on
it (the faint impression of what is under) and the finished rubbing; the page reveals the second through a
mask of the player's strokes. An engraved brass gives white lines in a black field; a raised plate (the
dedication plate, the door's plate) gives black letters on paper. The names on the brass's other face are
left as worn engraving: the design calls for eleven invented names, and they are the author's to give."""
import math

from artkit import Art, asset, f, sibling

kit = sibling(__file__, "_kit")
G, M = kit.G, "rubbing"
HEEL, PAPER = kit.HEEL, kit.PAPER
GHOST = "#d9d3c4"           # the faint impression under unrubbed paper


def paper(a, x=0, y=0, w=None, h=None):
    w = a.w if w is None else w
    h = a.h if h is None else h
    a.rect(x, y, w, h, fill=PAPER, filter=kit.material(a, bevel=1, blur=1, tex=0.35, freq=0.5, flat=0.99))


def wax(a, x, y, w, h, clip=None, angle=24):
    """A rubbed field: wax black with the grain of the strokes in it."""
    kw = {"clip_path": clip} if clip else {}
    a.open("g", **kw)
    a.rect(x, y, w, h, fill=HEEL)
    a.hatch(x, y, w, h, angle=angle, spacing=3.2, stroke="#2c2824", stroke_width=1.1, jitter=0.8)
    kit.mottle(a, x, y, w, h, "#3d3833", 0.5, 0.03)
    a.close()


# ---- the faces: the same geometry as impression or as rubbing ----------------------------------
def twelve_lines(a, c, sw=3):
    a.rect(40, 40, 720, 520, fill="none", stroke=c, stroke_width=sw * 1.4)
    a.rect(56, 56, 688, 488, fill="none", stroke=c, stroke_width=sw * .7)
    for row, y0 in enumerate((290, 520)):
        for i in range(6):
            x = 120 + i * 112
            tall = row == 0 and i == 2
            s = 1.75 if tall else 1.5
            a.path(f"M{x - 44},{y0 - 186} L{x - 44},{y0 - 206} A44,30 0 0 1 {x + 44},{y0 - 206} L{x + 44},{y0 - 186}",
                   fill="none", stroke=c, stroke_width=sw)                       # the canopy
            a.path(kit.robe_d(x, y0, s), fill="none", stroke=c, stroke_width=sw)
            for k in range(3):                                                 # robe folds
                a.line(x - 8 + k * 8, y0 - 70 * s / 1.5, x - 12 + k * 12, y0 - 6, stroke=c, stroke_width=sw * .6)
            if tall:
                for r in (20, 30, 40):
                    a.circle(x + 1, y0 - 110 * s + 8, r, fill="none", stroke=c, stroke_width=sw * .8)
            a.line(x - 40, y0 + 8, x + 40, y0 + 8, stroke=c, stroke_width=sw * .7)
    for k in range(30):                                                       # the diaper ground between rows
        a.circle(70 + k * 22.6, 304, 2.2, fill=c)


def halos_lines(a, c, sw=3):
    a.path("M40,560 L40,180 A360,150 0 0 1 760,180 L760,560", fill="none", stroke=c, stroke_width=sw * 1.4)
    for r in (70, 110, 150, 190, 230):
        a.circle(400, 300, r, fill="none", stroke=c, stroke_width=sw * 1.2)
    for k in range(32):
        t = 2 * math.pi * k / 32
        a.line(400 + 236 * math.cos(t), 300 + 236 * math.sin(t), 400 + 270 * math.cos(t), 300 + 270 * math.sin(t),
               stroke=c, stroke_width=sw)
    a.path(kit.robe_d(400, 470, 2.6), fill="none", stroke=c, stroke_width=sw)   # the calm standing shape, faceless
    for x in (330, 470):                                                      # the halos round the hands, as rings
        a.circle(x, 380, 26, fill="none", stroke=c, stroke_width=sw)
        a.circle(x, 380, 14, fill="none", stroke=c, stroke_width=sw * .7)
    for k in range(9):                                                        # the garland under him
        t = k / 8
        a.circle(120 + t * 560, 520 + 22 * math.sin(t * math.pi), 16, fill="none", stroke=c, stroke_width=sw)


def plate_letters(a, c):
    a.rect(40, 40, 720, 520, rx=10, fill="none", stroke=c, stroke_width=14)
    for x, y in ((64, 64), (736, 64), (64, 536), (736, 536)):
        a.circle(x, y, 9, fill=c)
    kit.label(a, 400, 160, "RCC", size=110, family="sans-serif", fill=c, anchor="middle", font_weight="bold", letter_spacing="20")
    kit.label(a, 400, 214, "TOWER THREE", size=36, family="sans-serif", fill=c, anchor="middle", font_weight="bold",
              letter_spacing="8")
    kit.label(a, 400, 258, "DEDICATED BY THE BOARD", size=28, family="sans-serif", fill=c, anchor="middle",
              letter_spacing="4", fit=520)
    a.line(120, 280, 680, 280, stroke=c, stroke_width=4)
    for k in range(11):                                                       # eleven names, worn past reading
        col, rw = k % 2, k // 2
        x0 = 110 + col * 300 if k < 10 else 260
        y = 318 + rw * 40
        n = 9 + (k * 7) % 6
        for j in range(n):
            if a.rng.random() < 0.82:
                a.rect(x0 + j * 22, y - 20, 14 + a.rng.uniform(-3, 3), 24, rx=2, fill=c, opacity=a.rng.uniform(.5, .9))


def doorplate_letters(a, c):
    a.rect(170, 180, 460, 240, rx=8, fill="none", stroke=c, stroke_width=12)
    for x, y in ((192, 202), (608, 202), (192, 398), (608, 398)):
        a.circle(x, y, 8, fill=c)
    kit.label(a, 400, 350, "RCC", size=140, family="sans-serif", fill=c, anchor="middle", font_weight="bold",
              letter_spacing="18")


def sheet(a, face, rubbed, raised):
    """Draw one sheet: blank with a faint impression, or rubbed."""
    paper(a)
    if not rubbed:
        if raised:
            face(a, GHOST)
        else:
            face(a, GHOST)
        kit.grain(a, 0.08, 0.9)
        return
    if raised:                     # raised letters and border take the wax; the sunk field stays paper, lightly greyed
        a.rect(30, 30, a.w - 60, a.h - 60, fill="#cfc9bb", opacity=0.6)
        a.hatch(30, 30, a.w - 60, a.h - 60, angle=24, spacing=5, stroke="#a9a397", stroke_width=1, jitter=1)
        a.open("g")
        face(a, HEEL)
        a.close()
    else:                          # an engraved brass: everything black but the cut lines
        wax(a, 30, 30, a.w - 60, a.h - 60)
        face(a, PAPER)
    kit.grain(a, 0.1, 0.9)


def pair(key, title, what, face, raised, row):
    for rubbed in (False, True):
        def fn(a: Art, rubbed=rubbed):
            sheet(a, face, rubbed, raised)
        fn.__doc__ = (f"Rubbing, {what}: " + (
            "a white sheet laid on it, the faint grey impression of what is under showing through, nothing rubbed yet."
            if not rubbed else
            ("the finished rubbing: its raised letters and border come up wax black, the sunk field pale grey paper."
             if raised else "the finished rubbing: the whole field wax black, every engraved line left white paper.")))
        asset(G, f"rubbing-{key}-{'rubbed' if rubbed else 'paper'}", group="documents",
              title=f"Rubbing: {title} ({'rubbed' if rubbed else 'blank sheet'})", w=800, h=600, row=kit.row(M, row))(fn)


pair("twelve", "the brass of the Twelve", "the brass of the Twelve (front, Rubbing 1): twelve faceless standing shapes "
     "under canopies in two rows of six, the tallest haloed in three rings", twelve_lines, False, "Sheets: Rubbing 1, front")
pair("dedication", "the brass's other face (RCC dedication plate)", "the brass turned on its pins (Rubbing 1): an RCC "
     "dedication plate cut down to make it, RCC, TOWER THREE, DEDICATED BY THE BOARD, and eleven names worn past reading",
     plate_letters, True, "Sheets: Rubbing 1, other face")
pair("halos", "the relief of Aleglethan's halos", "the shrine's relief (Rubbing 2): a calm faceless standing shape ringed "
     "by five halos and thirty-two rays, rings round its hands, a garland below", halos_lines, False, "Sheets: Rubbing 2, the relief")
pair("doorplate", "the door's small plate", "the door's small plate (Rubbing 2), low under the garlands: three raised "
     "letters, RCC, in a riveted border", doorplate_letters, True, "Sheets: Rubbing 2, the plate")


# ---- grounds -----------------------------------------------------------------------------------
@asset(G, "rubbing-ground-market", group="backdrops", title="Rubbing: the ground round the sheet (the market)", w=1280,
       h=720, row=kit.row(M, "Backdrops"))
def ground_market(a: Art):
    """The ground round the sheet in the market: a dark slate slab stained with old wax, the brass's two
    pins standing up either side where it turns. Wax black and paper grey only."""
    a.rect(0, 0, 1280, 720, fill="#2b2824", filter=kit.material(a, bevel=1, blur=1, tex=0.8, freq=0.04, flat=0.95))
    kit.mottle(a, 0, 0, 1280, 720, HEEL, 0.55, 0.01)
    for x in (200, 1080):
        a.rect(x - 10, 80, 20, 560, fill="#4a4540", filter=kit.material(a, bevel=3, blur=2, flat=0.95))
        a.circle(x, 360, 18, fill="#5a554e", filter=kit.material(a, bevel=3, blur=2, flat=0.95))


@asset(G, "rubbing-ground-door", group="backdrops", title="Rubbing: the ground round the sheet (the shrine door)", w=1280,
       h=720, row=kit.row(M, "Backdrops"))
def ground_door(a: Art):
    """The ground at the shrine door: the old steel door's dark face with its centre seam, curving stone
    above where the relief is, all in the rubbing's greys."""
    a.rect(0, 0, 1280, 720, fill="#3a3733", filter=kit.material(a, bevel=1, blur=1, tex=0.6, freq=0.03, flat=0.95))
    a.path("M120,720 L120,260 A520,200 0 0 1 1160,260 L1160,720Z", fill="#26231f")
    a.line(640, 300, 640, 720, stroke="#151311", stroke_width=6)
    kit.mottle(a, 0, 0, 1280, 720, HEEL, 0.45, 0.012)


# ---- tools and marks ---------------------------------------------------------------------------
@asset(G, "rubbing-weight", group="pieces", title="Rubbing: a weight for a corner", w=96, h=96, row=kit.row(M, "Pieces: weights"))
def weight(a: Art):
    """A corner weight: a worn flat stone, grey, laid on the sheet's corner."""
    a.ellipse(50, 54, 40, 34, fill="#000", opacity=0.3)
    a.ellipse(46, 48, 40, 34, fill="#77716a", filter=kit.material(a, bevel=6, blur=4, tex=0.6, freq=0.08, flat=0.95))


@asset(G, "rubbing-heelball", group="pieces", title="Rubbing: the heelball block (whole)", w=180, h=100,
       row=kit.row(M, "Pieces: the heelball"))
def heelball(a: Art):
    """The heelball: a whole black wax block, rounded at the corners, a little sheen on its working face."""
    a.rect(16, 24, 150, 60, rx=14, fill="#000", opacity=0.3, transform="translate(4 6)")
    a.rect(16, 24, 150, 60, rx=14, fill="#1d1a17", filter=kit.material(a, bevel=6, blur=4, tex=0.3, freq=0.1, flat=0.95,
                                                                        spec=0.12, spec_exp=30))


@asset(G, "rubbing-heelball-worn", group="pieces", title="Rubbing: the heelball block (worn down)", w=180, h=100,
       row=kit.row(M, "Pieces: the heelball"))
def heelball_worn(a: Art):
    """The heelball worn down: a short stub of black wax with a slanted, scuffed working face; scale between
    this and the whole block to show what wax is left."""
    a.path("M30,30 L86,26 L104,80 L30,84Z", fill="#1d1a17",
           filter=kit.material(a, bevel=6, blur=4, tex=0.5, freq=0.1, flat=0.95, spec=0.12, spec_exp=30))


@asset(G, "rubbing-stroke", group="pieces", title="Rubbing: one wax stroke (brush stamp)", w=128, h=64,
       row=kit.row(M, "Pieces: a stroke"))
def stroke(a: Art):
    """One short heelball stroke in one direction, ragged at its ends with paper showing in its grain: the
    stamp the page lays along the player's drag (as a mask or a mark)."""
    a.path("M8,40 C30,22 90,18 120,24 L118,40 C90,38 40,44 10,52Z", fill=HEEL)
    a.hatch(0, 0, 128, 64, angle=8, spacing=4, stroke=PAPER, stroke_width=0.8, jitter=1.2,
            clip=a.clip('<path d="M8,40 C30,22 90,18 120,24 L118,40 C90,38 40,44 10,52Z"/>'))


@asset(G, "rubbing-tear", group="pieces", title="Rubbing: a tear in the sheet", w=200, h=200, row=kit.row(M, "Pieces: a tear"))
def tear(a: Art):
    """A tear where a stroke was held too long: a ragged slit with lifted paper edges and the dark of the
    metal under it."""
    pts = kit.crack_pts(a, 30, 100, 150, 0, 9, 0.5)
    up = [(x, y - 8 - a.rng.uniform(0, 6)) for x, y in pts]
    lo = [(x, y + 8 + a.rng.uniform(0, 6)) for x, y in pts]
    a.path(kit.P(up + lo[::-1], True), fill="#2a2622")
    a.path(kit.P(up), fill="none", stroke="#ffffff", stroke_width=3)
    a.path(kit.P(lo), fill="none", stroke="#cfc9bb", stroke_width=3)
    for x, y in up[1:-1] + lo[1:-1]:                       # paper fibres at the torn edges
        a.line(x, y, x + a.rng.uniform(-5, 5), y + a.rng.uniform(-6, 6), stroke="#ffffff", stroke_width=1)


@asset(G, "rubbing-garland", group="pieces", title="Rubbing: a garland over the plate", w=400, h=140,
       row=kit.row(M, "Pieces: garlands to lift"))
def garland(a: Art):
    """A garland the player lifts off the door before rubbing: a swag of dried leaves and paper flowers drawn
    in the rubbing's two inks, black leaves with white veins and white flowers outlined in black."""
    for k in range(15):
        t = k / 14
        x, y = 20 + t * 360, 30 + 70 * math.sin(t * math.pi)
        rot = -40 + t * 80
        a.ellipse(x, y, 22, 10, fill=HEEL, transform=f"rotate({f(rot)} {f(x)} {f(y)})")
        a.line(x - 16, y, x + 16, y, stroke=PAPER, stroke_width=1.4, transform=f"rotate({f(rot)} {f(x)} {f(y)})")
        if k % 3 == 1:
            for j in range(5):
                tt = 2 * math.pi * j / 5
                a.circle(x + 9 * math.cos(tt), y + 14 + 9 * math.sin(tt), 6, fill=PAPER, stroke=HEEL, stroke_width=1.5)
    a.path("M8,20 C120,140 280,140 392,20", fill="none", stroke=HEEL, stroke_width=3)


@asset(G, "rubbing-turn", group="pieces", title="Rubbing: the brass's turn handle", w=96, h=180, row=kit.row(M, "Pieces: turn the brass"))
def turn(a: Art):
    """The handle at the brass's edge that turns it on its pins: a worn grey iron grip and a curved arrow
    scratched in white, in the page's two inks."""
    a.rect(30, 40, 36, 130, rx=16, fill="#5a554e", filter=kit.material(a, bevel=5, blur=3, flat=0.95, spec=0.3))
    a.path("M22,64 A28,28 0 1 1 74,64", fill="none", stroke=PAPER, stroke_width=4)
    a.path("M74,64 l-13,-2 l10,-10Z", fill=PAPER)
