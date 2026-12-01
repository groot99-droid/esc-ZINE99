"""The Peal (1D, change ringing): repousse gold.

A gold sheet hammered up from behind: bells as domed bosses, the rows of a touch chased in, one bell's path
raised as a ridge, hammer marks over all (docs/graphic_styles.json). One sheet of metal: everything is
raised (repousse) or sunk (chased) in it, and lit low so the hammering shows. A bell's number is punched
as dots, never as a figure, so the page can lay the right count on a boss. No leather, no lapis, no stamped
tools (DESIGN.md section 15, the near styles)."""
import math

from artkit import Art, asset, f, sibling

kit = sibling(__file__, "_kit")
G, M = kit.G, "peal"
GOLD, GOLD2, GOLD3, GOLDDK = kit.GOLD, kit.GOLD2, kit.GOLD3, kit.GOLDDK


def raised(a, bevel=6, spec=0.9):
    return kit.material(a, bevel=bevel, blur=bevel * .8, tex=0.25, freq=0.09, flat=0.92, spec=spec, spec_exp=16)


def chased(a):
    return kit.material(a, bevel=2, blur=0.8, incise=True, flat=0.9, spec=0.5)


def hammered(a, x, y, w, h, n=400):
    """Hammer marks: small shallow dents all over, each lit on its lower right and dark on its upper left."""
    flt = kit.material(a, bevel=1.6, blur=1.4, incise=True, flat=1.0, spec=0.3)
    a.open("g", filter=flt)
    d = []
    for _ in range(n):
        cx, cy = x + a.rng.uniform(0, w), y + a.rng.uniform(0, h)
        rx, ry = a.rng.uniform(5, 10), a.rng.uniform(3, 6)
        d.append(f"M{f(cx - rx)},{f(cy)}a{f(rx)},{f(ry)} 0 1,0 {f(2 * rx)},0a{f(rx)},{f(ry)} 0 1,0 {f(-2 * rx)},0")
    a.path("".join(d), fill=GOLD)
    a.close()


@asset(G, "peal-sheet", group="backdrops", title="The Peal: the gold sheet (hammered, with a chased frame)", w=1280,
       h=720, row=kit.row(M, "Backdrops"))
def sheet(a: Art):
    """The page: one sheet of gold laid on a dark ground, its edge turned, a chased double frame, a band
    across the top left smooth for the bells, and hammer marks over the whole field."""
    a.rect(0, 0, 1280, 720, fill=GOLDDK)
    a.rect(24, 20, 1232, 680, rx=22, fill=GOLD, filter=kit.material(a, bevel=6, blur=5, tex=0.5, freq=0.02, flat=0.95,
                                                                       spec=0.6, spec_exp=10))
    hammered(a, 40, 40, 1200, 640, 520)
    a.open("g", filter=chased(a))
    a.rect(50, 46, 1180, 628, rx=14, fill="none", stroke=GOLD2, stroke_width=4)
    a.rect(64, 60, 1152, 600, rx=10, fill="none", stroke=GOLD2, stroke_width=2)
    a.line(64, 236, 1216, 236, stroke=GOLD2, stroke_width=3)
    a.close()


@asset(G, "peal-bell", group="pieces", title="The Peal: a bell (domed boss, unnumbered)", w=160, h=160,
       row=kit.row(M, "Pieces: the bells"))
def bell(a: Art):
    """A bell hammered up as a domed boss from the sheet, its crown and lip raised, a sheen along its shoulder;
    unnumbered: lay peal-dot punches under its lip for its place (1 the treble to 6 the tenor)."""
    a.path(kit.bell_d(80, 82, 64), fill=GOLD, filter=raised(a, 9, 1.0))
    a.path(f"M{80 - 50},{82 + 30} Q80,{82 + 40} {80 + 50},{82 + 30}", fill="none", stroke=GOLD2, stroke_width=3,
           filter=chased(a))


@asset(G, "peal-bell-muffled", group="pieces", title="The Peal: the tenor, half-muffled", w=160, h=160,
       row=kit.row(M, "Pieces: the bells"))
def bell_muffled(a: Art):
    """The tenor half-muffled for the close when the store is spent: the same boss with its clapper bound, a
    band of hammered texture wrapped across the mouth and a chased tie, the gold there dulled."""
    a.path(kit.bell_d(80, 82, 64), fill=GOLD, filter=raised(a, 9, 1.0))
    a.rect(26, 118, 108, 22, rx=8, fill=GOLD2, filter=raised(a, 4, 0.2))
    hammered(a, 26, 118, 108, 22, 30)
    a.path("M80,118 L80,96 M70,100 L90,100", stroke=GOLDDK, stroke_width=4, filter=chased(a))


@asset(G, "peal-dot", group="pieces", title="The Peal: a punched dot (a bell's number, counted)", w=24, h=24,
       row=kit.row(M, "Pieces: the bells"))
def dot(a: Art):
    """One punched dot, sunk into the gold: count them under a bell for its number."""
    a.circle(12, 12, 6, fill=GOLD2, filter=chased(a))


@asset(G, "peal-row", group="ui", title="The Peal: a row strip (chased rule, blank)", w=720, h=56,
       row=kit.row(M, "The rows: a touch"))
def row_strip(a: Art):
    """One row of a touch: a chased rule under a slightly raised band of gold, blank, for the row's bells to be
    chased in as numerals or dots, one place per bell."""
    a.rect(4, 6, 712, 42, rx=6, fill=GOLD, filter=raised(a, 3, 0.4))
    hammered(a, 4, 6, 712, 42, 40)
    a.line(20, 50, 700, 50, stroke=GOLD2, stroke_width=3, filter=chased(a))


@asset(G, "peal-ridge-node", group="ui", title="The Peal: a node of the raised ridge (the treble's path)", w=48, h=48,
       row=kit.row(M, "The rows: the raised ridge"))
def ridge_node(a: Art):
    """A node of the raised ridge that traces one bell's path through the rows: a small domed boss. Join nodes
    with a gold stroke 10 wide under the same light."""
    a.circle(24, 24, 15, fill=GOLD3, filter=raised(a, 5, 1.0))


def call_plate(a, text):
    a.rect(6, 6, 228, 76, rx=12, fill=GOLD, filter=raised(a, 6, 0.7))
    a.open("g", filter=chased(a))
    kit.label(a, 120, 60, text, size=40, family="serif", fill=GOLD2, anchor="middle", font_weight="bold", letter_spacing="6",
              fit=kit.fitw(text, 40, 180, .75))
    a.close()


@asset(G, "peal-call-plain", group="ui", title="The Peal: the call PLAIN", w=240, h=88, row=kit.row(M, "Calls"))
def call_plain(a: Art):
    """A raised gold plaque with the call PLAIN chased into it."""
    call_plate(a, "PLAIN")


@asset(G, "peal-call-bob", group="ui", title="The Peal: the call BOB", w=240, h=88, row=kit.row(M, "Calls"))
def call_bob(a: Art):
    """A raised gold plaque with the call BOB chased into it."""
    call_plate(a, "BOB")


@asset(G, "peal-punch", group="ui", title="The Peal: the punched mark where the next call goes", w=48, h=48,
       row=kit.row(M, "Calls"))
def punch(a: Art):
    """The punch mark at the row where the next call goes: a deep round punch with a chased ring round it."""
    a.circle(24, 24, 18, fill="none", stroke=GOLD2, stroke_width=3, filter=chased(a))
    a.circle(24, 24, 9, fill=GOLDDK, filter=chased(a))


@asset(G, "peal-pair-hint", group="ui", title="The Peal: the pair the method wants (glow in the gold)", w=200, h=80,
       row=kit.row(M, "Hints"))
def pair_hint(a: Art):
    """The hint in Peal 1: a soft brightening of the gold over two neighbouring places, as if burnished, with a
    small chased arc between them for the swap."""
    a.ellipse(100, 44, 96, 34, fill=a.radial([(0, "#fff4cc", 0.75), (1, "#fff4cc", 0)]))
    a.path("M60,30 Q100,6 140,30", fill="none", stroke=GOLD2, stroke_width=3, filter=chased(a))


@asset(G, "peal-sally", group="pieces", title="The Peal: the sally (the rope's grip, in gold)", w=80, h=420,
       row=kit.row(M, "Pieces: the rope"))
def sally(a: Art):
    """The bell rope at the side of the page, worked into the gold like everything else: a twisted rope
    raised from the sheet, thickening into the sally's tufted grip, its bands told by chased rings."""
    a.open("g", filter=raised(a, 5, 0.8))
    a.path("M40,0 L40,220", fill="none", stroke=GOLD, stroke_width=10)
    a.rect(22, 220, 36, 150, rx=16, fill=GOLD)
    a.path("M40,370 L40,410", fill="none", stroke=GOLD, stroke_width=10)
    a.close()
    a.open("g", filter=chased(a))
    for k in range(10):
        a.line(34, 12 + k * 20, 46, 22 + k * 20, stroke=GOLD2, stroke_width=2)
    for k in range(6):
        a.line(24, 236 + k * 24, 56, 236 + k * 24, stroke=GOLD2, stroke_width=3)
    a.close()
