"""The Mill (1D, morris): cast bronze with patina.

A morris board cast as a bronze plaque with raised bosses at its points; polished bronze pieces against the
same casting gone dark with matte verdigris (docs/graphic_styles.json). One metal, cast: the board's lines
are raised ribs, the points bosses, the pieces cast discs; patina sits in the low places and never glows.
His pieces are the same casting as hers, gone dark. The Ghost is shown only as his two hands, cast, at the
plaque's edge (DESIGN.md section 11)."""
import math

from artkit import Art, asset, f, sibling

kit = sibling(__file__, "_kit")
G, M = kit.G, "mill"
BR, BR2, BR3, BRDK = kit.BRONZE, kit.BRONZE2, kit.BRONZE3, kit.BRONZEDK
VERDI, VERDI2 = kit.VERDI, kit.VERDI2


def cast(a, bevel=5, spec=0.7, tex=0.5):
    return kit.material(a, bevel=bevel, blur=bevel * .6, tex=tex, freq=0.07, flat=0.92, spec=spec, spec_exp=20)


def patina(a, x, y, w, h, amount=0.45):
    kit.mottle(a, x, y, w, h, VERDI, amount, 0.02)
    kit.mottle(a, x, y, w, h, BRDK, amount * .6, 0.04)


# board geometry: the points, in the 720 x 720 plaque, centre (360, 360)
def squares(n):
    return (300, 200, 100) if n == 9 else (280, 140)


def board_points(n):
    pts = []
    for s in squares(n):
        for dx, dy in ((-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0)):
            pts.append((360 + dx * s, 360 + dy * s))
    return pts


def board(a, n):
    a.rect(14, 18, 700, 700, rx=26, fill="#000", opacity=0.4)
    a.rect(6, 6, 700, 700, rx=26, fill=BR2, filter=cast(a, 8, 0.4, 0.8))
    a.rect(30, 30, 652, 652, rx=14, fill=BR, filter=kit.material(a, bevel=5, blur=3, tex=0.9, freq=0.05, incise=True, flat=0.92))
    patina(a, 30, 30, 652, 652, 0.4)
    ss = squares(n)
    a.open("g", filter=cast(a, 4, 0.9, 0.3))
    for s in ss:
        a.rect(356 - s, 356 - s, 2 * s, 2 * s, fill="none", stroke=BR3, stroke_width=12)
    inner, outer = ss[-1], ss[0]
    for a_, b_ in (((356, 356 - outer), (356, 356 - inner)), ((356, 356 + inner), (356, 356 + outer)),
                   ((356 - outer, 356), (356 - inner, 356)), ((356 + inner, 356), (356 + outer, 356))):
        a.line(*a_, *b_, stroke=BR3, stroke_width=12)
    for x, y in board_points(n):
        a.circle(x - 4, y - 4, 20, fill=BR3)
    a.close()


@asset(G, "mill-board-nine", group="pieces", title="The Mill: nine men's morris board (bronze plaque)", w=720, h=720,
       row=kit.row(M, "Pieces: the boards"))
def board_nine(a: Art):
    """Nine men's morris (The Mill 2, the crown): a square bronze plaque cast with three nested squares as raised
    ribs, joined at their midpoints, every one of the 24 points a raised boss; verdigris in the low field.
    Points sit at 56, 156, 256, 356, 456, 556 and 656 on each axis (square half-sides 300, 200, 100 round 356)."""
    board(a, 9)


@asset(G, "mill-board-six", group="pieces", title="The Mill: six men's morris board (bronze plaque)", w=720, h=720,
       row=kit.row(M, "Pieces: the boards"))
def board_six(a: Art):
    """Six men's morris (The Mill 1, the city): the same casting with two nested squares (half-sides 280 and 140
    round 356) and their 16 bosses."""
    board(a, 6)


def piece(a, his):
    a.circle(50, 54, 38, fill="#000", opacity=0.4)
    a.circle(46, 46, 38, fill=VERDI if his else BR3, filter=cast(a, 6, 0.25 if his else 1.0, 0.6 if his else 0.3))
    a.circle(46, 46, 24, fill="none", stroke=VERDI2 if his else BR, stroke_width=3)
    if his:
        kit.mottle(a, 8, 8, 76, 76, "#7fa59b", 0.35, 0.08, clip=a.clip('<circle cx="46" cy="46" r="38"/>'))


@asset(G, "mill-piece-hers", group="pieces", title="The Mill: her piece (polished bronze)", w=96, h=96,
       row=kit.row(M, "Pieces: the men"))
def piece_hers(a: Art):
    """The keeper's piece: a cast bronze disc polished bright from handling, a raised ring on its face."""
    piece(a, False)


@asset(G, "mill-piece-his", group="pieces", title="The Mill: his piece (bronze gone to verdigris)", w=96, h=96,
       row=kit.row(M, "Pieces: the men"))
def piece_his(a: Art):
    """The Ghost's piece: the same casting gone dark with matte verdigris, bluish-green and dull; never glowing."""
    piece(a, True)


@asset(G, "mill-bar", group="ui", title="The Mill: a mill (raised bar over three in a row)", w=640, h=48,
       row=kit.row(M, "Marks: a mill"))
def mill_bar(a: Art):
    """A mill marked: a long raised bronze bar, polished bright, laid along three points in a row (for the
    nine board's outer side, 600 between end points; scale it to the row)."""
    a.rect(10, 10, 620, 26, rx=13, fill=BR3, filter=cast(a, 5, 1.2, 0.2))


@asset(G, "mill-hint", group="ui", title="The Mill: a boss marked (place or move here)", w=96, h=96,
       row=kit.row(M, "Marks: a point"))
def mill_hint(a: Art):
    """A point marked as playable: a polished ring cast round a boss, a step brighter than the board."""
    a.circle(48, 48, 34, fill="none", stroke=BR3, stroke_width=7, filter=cast(a, 3, 1.0, 0.2))


def hands(a, signing):
    a.rect(0, 150, a.w, 50, fill=BR2, filter=cast(a, 5, 0.4, 0.8))
    patina(a, 0, 150, a.w, 50, 0.4)
    a.open("g", filter=cast(a, 6, 0.6, 0.4))
    if signing:
        a.path(kit.hand_d(110, 186, 1.6, spread=1.4), fill=VERDI, transform="rotate(-14 110 186)")
        a.path(kit.hand_d(220, 186, 1.6, flip=True, spread=0.4), fill=VERDI, transform="rotate(10 220 186)")
    else:
        a.path(kit.hand_d(110, 236, 1.3, spread=0.1), fill=VERDI)
        a.path(kit.hand_d(220, 236, 1.3, flip=True, spread=0.1), fill=VERDI)
    a.close()


@asset(G, "mill-hands-sign", group="figures", title="The Mill: his hands, signing (cast)", w=330, h=200,
       row=kit.row(M, "Figures: the Ghost's hands"))
def hands_sign(a: Art):
    """The Ghost at the plaque's edge, only his hands: two open hands cast in bronze gone to verdigris, raised
    from the border and shaped in a sign. Nothing else of him."""
    hands(a, True)


@asset(G, "mill-hands-rest", group="figures", title="The Mill: his hands, at rest on the edge", w=330, h=200,
       row=kit.row(M, "Figures: the Ghost's hands"))
def hands_rest(a: Art):
    """His hands at rest: the two verdigris hands sunk below the plaque's border, only the fingers showing over it."""
    hands(a, False)


@asset(G, "mill-ground", group="backdrops", title="The Mill: the cast ground round the board, with a verse border",
       w=1280, h=720, row=kit.row(M, "Backdrops"))
def ground(a: Art):
    """The page round the board: one dark bronze casting with a raised frame and a long border at the foot
    left smooth for her verse to be cast in as she recites; patina blooms in the low ground."""
    a.rect(0, 0, 1280, 720, fill=BRDK, filter=kit.material(a, bevel=2, blur=2, tex=1.0, freq=0.03, flat=0.92))
    patina(a, 0, 0, 1280, 720, 0.28)
    a.rect(12, 12, 1256, 696, rx=18, fill="none", stroke=BR2, stroke_width=14, filter=cast(a, 5, 0.6, 0.5))
    a.rect(60, 626, 1160, 64, rx=10, fill=BR2, filter=cast(a, 4, 0.5, 0.6))
    for k in range(40):
        a.circle(36 + k * 31.5, 36, 4, fill=BR3, filter=cast(a, 2, 0.6, 0))


@asset(G, "mill-lamp", group="pieces", title="The Mill: the oil lamp (bronze)", w=200, h=160, row=kit.row(M, "Pieces: by the board"))
def lamp(a: Art):
    """The oil lamp the Mill is played by: a cast bronze lamp with a long nozzle and a small flame, a little
    halo of warm light; the flame is the only warm colour that is not the metal."""
    a.circle(160, 50, 60, fill=a.radial([(0, kit.AMBER2, 0.5), (1, kit.AMBER2, 0)]))
    a.path("M20,120 C20,80 120,70 150,96 L182,84 L176,104 L150,116 C120,140 30,142 20,120Z", fill=BR, filter=cast(a, 6, 0.8))
    a.path("M176,84 Q170,60 180,40 Q192,64 184,84Z", fill=kit.AMBER2)
    a.rect(60, 70, 40, 10, rx=4, fill=BR2)


@asset(G, "mill-bowl", group="pieces", title="The Mill: the Ghost's bowl (ripples, nobody in it)", w=240, h=140,
       row=kit.row(M, "Pieces: by the board"))
def bowl(a: Art):
    """The Ghost's bowl filled for the night: a cast bronze bowl of clear water whose surface rings outward
    from nothing, the only sign he is there."""
    a.path("M10,50 Q120,150 230,50Z", fill=BR, filter=cast(a, 6, 0.7))
    a.ellipse(120, 50, 110, 22, fill="#b8ccc8", filter=kit.material(a, bevel=2, blur=2, flat=0.97, spec=0.6))
    for r in (14, 30, 48, 68):
        a.ellipse(132, 50, r, r * .2, fill="none", stroke="#e9f1ef", stroke_width=2, opacity=0.8)
