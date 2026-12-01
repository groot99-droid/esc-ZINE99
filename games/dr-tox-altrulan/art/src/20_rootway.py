"""Root-way (2D, scroll): carved stone frieze.

A long limestone frieze in low relief read left to right: towers as carved pillars, vines carved as ropes
that swell into bridges, the band in file, a meander border marking the way (docs/graphic_styles.json).
Everything is raised from one stone and lit from the upper left; nothing is painted but the one amber
bead (the sacrament's colour) on the keeper's staff and the progress marker. The band are faceless robe
glyphs cut as a frieze cuts a procession; no child is carved. The Ghost is only wet footprints. A heard
crack is a small wordless panel in the frieze's upper register (DESIGN.md section 10, Rests)."""
import math

from artkit import Art, asset, f, sibling

kit = sibling(__file__, "_kit")
G, M = kit.G, "rootway"
FIELD, RAISED, DEEP = "#D6CCB6", kit.LIME, "#BDB29A"
STILLSTONE = "#B9AF9A"


def carve(a, depth=4.0, tex=0.55):
    return kit.material(a, bevel=depth, blur=max(1.2, depth * .55), tex=tex, freq=0.05, flat=0.95)


def shadow(a, d, dx=5, dy=6, op=0.25):
    a.path(d, fill="#3a3224", opacity=op, transform=f"translate({dx} {dy})")


def field(a, x=0, y=0, w=None, h=None, color=FIELD):
    kit.stone(a, color, x, y, w, h, tex=0.8, freq=0.03, flat=0.96)
    kit.mottle(a, x, y, a.w if w is None else w, a.h if h is None else h, kit.LIME3, 0.22, 0.01)


def rope(a, d, width, color=RAISED, twist="#a89c84", depth=4):
    """A vine carved as a rope: a rounded band with a twist cut across it."""
    a.open("g", filter=carve(a, depth, 0.4))
    a.path(d, fill="none", stroke=color, stroke_width=width, stroke_linecap="round")
    a.path(d, fill="none", stroke=twist, stroke_width=width * .8, stroke_dasharray=f"{f(width * .22)} {f(width * .5)}",
           stroke_linecap="butt", opacity=0.7)
    a.close()


# ---- parallax layers ---------------------------------------------------------------------------
def far_towers(a, kind):
    field(a)
    a.open("g", filter=carve(a, 1.6, 0.3), opacity="0.85")
    x = 40
    while x < a.w - 60:
        w = a.rng.uniform(70, 130)
        h = a.rng.uniform(250, 460) if kind == "city" else a.rng.uniform(80, 200)
        if kind == "city":
            a.rect(x, 640 - h, w, h, fill="#d1c7b0")
            for j in range(1, int(h / 40)):
                a.rect(x + 8, 640 - h + j * 40, w - 16, 4, fill="#c4b9a1")
        else:
            a.ellipse(x + w / 2, 640, w * .8, h * .5, fill="#d1c7b0")
        x += w + a.rng.uniform(40, 120)
    a.close()
    if kind == "face":                                # the Mountain's face: a grid of old mullions, overgrown
        a.open("g", filter=carve(a, 2.2, 0.4))
        for k in range(0, a.w, 96):
            a.rect(k, 0, 10, 720, fill="#d1c7b0")
        for j in range(60, 720, 120):
            a.rect(0, j, a.w, 8, fill="#d1c7b0")
        a.close()
        for k in range(18):
            x0 = a.rng.uniform(0, a.w)
            a.path(f"M{x0},0 C{x0 + 40},200 {x0 - 40},420 {x0 + 20},720", fill="none", stroke="#c9bea6", stroke_width=6,
                   opacity=0.8)


@asset(G, "rootway-city-far", group="backdrops", title="Root-way: the city, far layer (frieze ground)", w=2560, h=720,
       row=kit.row(M, "Backdrops: parallax, Root-way 1 (the city)"))
def city_far(a: Art):
    """The frieze's sunk ground for Root-way 1: pale limestone, pitted and weathered, with distant towers cut
    in the shallowest relief, banded where their floors were. Tiles left to right; the slowest layer."""
    far_towers(a, "city")


@asset(G, "rootway-city-mid", group="backdrops", title="Root-way: the city, middle layer (carved roofs)", w=2560, h=720,
       row=kit.row(M, "Backdrops: parallax, Root-way 1 (the city)"))
def city_mid(a: Art):
    """A transparent middle layer: the breathing city's low roofs and domes cut in deeper relief along the
    foot of the frieze, arches in their walls, small round bosses where the fungus lights grow."""
    a.open("g", filter=carve(a, 4.5, 0.5))
    x = 0
    while x < a.w:
        w = a.rng.uniform(120, 220)
        h = a.rng.uniform(70, 150)
        a.rect(x, 640 - h, w, h, fill="#ddd3bd")
        a.path(f"M{x},{640 - h} Q{x + w / 2},{640 - h - w * .4} {x + w},{640 - h}Z", fill="#e2d9c4")
        for k in range(int(w / 50)):
            ax = x + 20 + k * 50
            a.path(f"M{ax},{640} L{ax},{640 - h * .45} A14,14 0 0 1 {ax + 28},{640 - h * .45} L{ax + 28},{640}Z", fill="#c9bea6")
        for k in range(3):
            a.circle(x + a.rng.uniform(10, w - 10), 640 - h - a.rng.uniform(0, w * .2), 6, fill="#efe8d6")
        x += w + a.rng.uniform(30, 90)
    a.close()


def near_fronds(a, top=True):
    a.open("g", filter=carve(a, 5, 0.4))
    x = 0
    while x < a.w:
        base = 640
        for k in range(a.rng.randint(3, 5)):
            t = math.radians(-90 + a.rng.uniform(-50, 50))
            L = a.rng.uniform(70, 150)
            ex, ey = x + L * math.cos(t), base + L * math.sin(t)
            a.path(f"M{x},{base} Q{(x + ex) / 2 + 20},{(base + ey) / 2} {ex},{ey} Q{(x + ex) / 2 - 10},{(base + ey) / 2 + 8} {x + 10},{base}Z",
                   fill="#e6dec9")
        x += a.rng.uniform(260, 520)
    if top:
        x = a.rng.uniform(100, 300)
        while x < a.w:
            a.path(f"M{x},0 C{x + 20},60 {x - 30},120 {x + 10},{a.rng.uniform(150, 230)}", fill="none", stroke="#e6dec9",
                   stroke_width=14, stroke_linecap="round")
            x += a.rng.uniform(500, 900)
    a.close()


@asset(G, "rootway-city-near", group="backdrops", title="Root-way: the city, near layer (fronds)", w=2560, h=720,
       row=kit.row(M, "Backdrops: parallax, Root-way 1 (the city)"))
def city_near(a: Art):
    """A transparent near layer: carved fronds rising from the frieze's foot and a few vine tendrils
    hanging from its top, in the highest relief, moving fastest."""
    near_fronds(a)


@asset(G, "rootway-face-far", group="backdrops", title="Root-way: the Mountain's face, far layer", w=2560, h=720,
       row=kit.row(M, "Backdrops: parallax, Root-way 2 (the face)"))
def face_far(a: Art):
    """The frieze's ground for Root-way 2, up the Mountain's face: the tower's old mullion grid cut in
    shallow relief and overgrown with carved tendrils, the city far below as low mounds at the foot."""
    far_towers(a, "face")


@asset(G, "rootway-face-mid", group="backdrops", title="Root-way: the Mountain's face, middle layer (roots)", w=2560,
       h=720, row=kit.row(M, "Backdrops: parallax, Root-way 2 (the face)"))
def face_mid(a: Art):
    """A transparent middle layer: thick roots carved as ropes climbing up and to the right across the
    face, the way the band goes."""
    for k in range(7):
        x0 = k * 380 + a.rng.uniform(-40, 40)
        d = f"M{x0},720 C{x0 + 120},520 {x0 + 160},320 {x0 + 340},{a.rng.uniform(-20, 60)}"
        rope(a, d, a.rng.uniform(16, 24), color="#ddd3bd", depth=4)


@asset(G, "rootway-face-near", group="backdrops", title="Root-way: the Mountain's face, near layer (fronds)", w=2560,
       h=720, row=kit.row(M, "Backdrops: parallax, Root-way 2 (the face)"))
def face_near(a: Art):
    """A transparent near layer for the climb: carved fronds at the foot and hanging tendrils at the top."""
    near_fronds(a)


@asset(G, "rootway-border", group="ui", title="Root-way: the meander border (tiles)", w=1280, h=80,
       row=kit.row(M, "Progress: the meander border"))
def border(a: Art):
    """The frieze's foot: a Greek-key meander carved along a moulding, read left to right; it tiles, and the
    amber marker travels along it."""
    a.rect(0, 0, 1280, 80, fill=DEEP, filter=carve(a, 2, 0.6))
    a.rect(0, 0, 1280, 8, fill=kit.LIME, filter=carve(a, 2, 0.3))
    a.open("g", filter=carve(a, 3.5, 0.3))
    kit.meander(a, 6, 44, 1280, size=36, color=kit.LIME, sw=8)
    a.close()


@asset(G, "rootway-marker", group="ui", title="Root-way: the amber progress marker", w=64, h=64,
       row=kit.row(M, "Progress: the meander border"))
def marker(a: Art):
    """The marker on the meander: a round boss of amber set in a bronze ring, the only colour on the frieze."""
    a.circle(34, 36, 26, fill="#3a3224", opacity=0.3)
    a.circle(32, 32, 26, fill=kit.BRONZE, filter=kit.material(a, bevel=4, blur=2, flat=0.92, spec=0.8))
    a.circle(32, 32, 17, fill=kit.AMBER, filter=kit.material(a, bevel=4, blur=2, flat=0.92, spec=1.2, spec_exp=28))


def breath_panel(a, swell):
    a.rect(0, 0, 320, 72, fill=DEEP, filter=carve(a, 2, 0.5))
    a.open("g", filter=carve(a, 3.5, 0.3))
    for k, r in enumerate((20, 34, 48, 62) if swell else (14, 22)):
        a.ellipse(160, 36, r * 2.1, r * .48, fill="none", stroke=kit.LIME, stroke_width=6 - k)
    a.rect(0, 0, 320, 6, fill=kit.LIME)
    a.rect(0, 66, 320, 6, fill=kit.LIME)
    a.close()


@asset(G, "rootway-breath-in", group="ui", title="Root-way: upper register, the in-breath", w=320, h=72,
       row=kit.row(M, "The breath cycle"))
def breath_in(a: Art):
    """A panel of the frieze's upper register for the in-breath: carved ripples swelling out wide from a
    centre, four rings deep."""
    breath_panel(a, True)


@asset(G, "rootway-breath-out", group="ui", title="Root-way: upper register, the out-breath", w=320, h=72,
       row=kit.row(M, "The breath cycle"))
def breath_out(a: Art):
    """The same panel for the out-breath: two small ripples drawn in close to the centre."""
    breath_panel(a, False)


# ---- pieces ------------------------------------------------------------------------------------
def tower(a, still):
    stonec = STILLSTONE if still else "#DCD2BC"
    d = kit.P([(30, 720), (36, 110), (56, 80), (164, 80), (184, 110), (190, 720)], True)
    if still:
        d = kit.P([(30, 720), (36, 120), (60, 92), (90, 110), (120, 78), (164, 96), (184, 120), (190, 720)], True)
    shadow(a, d)
    a.open("g", filter=carve(a, 6, 0.8 if still else 0.55))
    a.path(d, fill=stonec)
    a.rect(20, 60 if not still else 70, 180, 24, fill=stonec)
    a.close()
    a.open("g", filter=kit.material(a, bevel=2, blur=1, incise=True, flat=0.9))
    for y in range(140, 700, 56):
        a.rect(48, y, 124, 5, fill="#a99e85")
    a.rect(106, 120, 8, 580, fill="#a99e85")
    a.close()
    if still:
        for y0 in (210, 380, 540):                    # broken floors: dark openings the band climbs through
            a.path(f"M60,{y0} L150,{y0 - 6} L160,{y0 + 40} L66,{y0 + 46}Z", fill="#5e5544",
                   filter=kit.material(a, bevel=3, blur=1.5, incise=True))
        kit.crack(a, 140, 100, 200, 95, 2.5, "#6a604e")
        a.open("g", filter=carve(a, 3, 0.4))           # the dry vine hanging straight down
        a.path("M190,130 L196,640", fill="none", stroke="#c8bea8", stroke_width=10, stroke_linecap="round")
        for y in range(160, 640, 40):
            a.line(190, y, 202, y + 10, stroke="#c8bea8", stroke_width=4)
        a.close()
    else:
        for y in (230, 470):                          # vine nodes at the spans' ends
            for x in (24, 196):
                a.circle(x, y, 13, fill="#cbbf9f", filter=carve(a, 4, 0.5))
        rope(a, "M40,130 C80,180 140,200 180,260 C140,320 80,330 40,400", 14, color="#d9d0b9", depth=3)


@asset(G, "rootway-tower-live", group="pieces", title="Root-way: a Glass Mountain, breathing (pillar)", w=220, h=720,
       row=kit.row(M, "Pieces: towers"))
def tower_live(a: Art):
    """A tower as a carved pillar: a moulded capital, its floors and centre mullion cut in, a carved vine
    wound up it, and four round vine nodes at its edges (two each side, at 230 and 470) where spans tie on
    and the keeper braces her staff. Transparent behind."""
    tower(a, False)


@asset(G, "rootway-tower-still", group="pieces", title="Root-way: a Still Mountain (dry, broken floors)", w=220, h=720,
       row=kit.row(M, "Pieces: towers"))
def tower_still(a: Art):
    """A Still Mountain, a tower the Breath did not reach: the same pillar in a greyer, more pitted stone,
    its capital broken, a crack down it, three broken floors open as dark gaps the band climbs through, and
    its vine hanging straight and dry. It never swells."""
    tower(a, True)


def vine(a, kind):
    if kind == "swollen":
        d = "M10,70 C120,10 300,10 410,70"
        rope(a, d, 34, color="#e2d9c3", depth=6)
        a.path("M60,52 C150,20 270,20 360,52", fill="none", stroke="#f2ecdc", stroke_width=4, opacity=0.6)
    elif kind == "slack":
        d = "M10,70 C110,220 310,220 410,70"
        rope(a, d, 18, color="#d9d0b9", depth=4)
    else:
        d = "M10,70 C90,250 330,250 410,70"
        rope(a, d, 11, color="#c4b9a3", depth=3)
        for k in range(6):
            t = (k + 1) / 7
            x = 10 + 400 * t
            y = 70 + 4 * 150 * t * (1 - t) * 1.05
            a.line(x, y, x + 6, y + 14, stroke="#9d927b", stroke_width=3)
    for x in (10, 410):
        a.circle(x, 70, 14, fill="#cbbf9f", filter=carve(a, 4, 0.5))


@asset(G, "rootway-vine-swollen", group="pieces", title="Root-way: a vine span, swollen into a bridge (in-breath)",
       w=420, h=240, row=kit.row(M, "Pieces: vine spans"))
def vine_swollen(a: Art):
    """A vine span on the in-breath, carved as a thick twisted rope risen into a shallow bridge between two
    nodes (at 10,70 and 410,70), its upper face lit and walkable."""
    vine(a, "swollen")


@asset(G, "rootway-vine-slack", group="pieces", title="Root-way: a vine span, slack (out-breath)", w=420, h=240,
       row=kit.row(M, "Pieces: vine spans"))
def vine_slack(a: Art):
    """The same span on the out-breath: a thinner rope sagging deep between its nodes, a gap nobody can
    cross until the next breath."""
    vine(a, "slack")


@asset(G, "rootway-vine-dry", group="pieces", title="Root-way: a dry span (a Still Mountain's)", w=420, h=240,
       row=kit.row(M, "Pieces: vine spans"))
def vine_dry(a: Art):
    """A dry span from a Still Mountain: a thin rope hanging slack and split, never swelling."""
    vine(a, "dry")


@asset(G, "rootway-node-brace", group="pieces", title="Root-way: a vine node with the keeper's staff braced", w=96, h=160,
       row=kit.row(M, "Pieces: brace"))
def node_brace(a: Art):
    """A vine node with a staff planted in it: the brace that holds a span swollen one breath longer; the
    staff's head carries the amber bead."""
    a.circle(48, 128, 22, fill="#cbbf9f", filter=carve(a, 5, 0.5))
    a.open("g", filter=carve(a, 3, 0.2))
    a.path("M44,130 L58,18", fill="none", stroke="#d9d0b9", stroke_width=9, stroke_linecap="round")
    a.close()
    a.circle(59, 14, 8, fill=kit.AMBER, filter=kit.material(a, bevel=3, blur=1.5, spec=1))


@asset(G, "rootway-ledge", group="pieces", title="Root-way: a rest ledge", w=320, h=96, row=kit.row(M, "Pieces: rests"))
def ledge(a: Art):
    """A rest: a broad carved ledge on a tower's side with a moulded lip and a bench cut into it, where the
    band sits for one breath."""
    d = "M0,30 L320,30 L300,96 L20,96Z"
    shadow(a, d)
    a.open("g", filter=carve(a, 5, 0.6))
    a.path(d, fill="#DCD2BC")
    a.rect(0, 18, 320, 16, fill="#e4dbc6")
    a.close()
    a.rect(30, 50, 260, 8, fill="#a99e85", filter=kit.material(a, bevel=2, blur=1, incise=True))


@asset(G, "rootway-root-ladder", group="pieces", title="Root-way: a ladder of roots up the face", w=180, h=600,
       row=kit.row(M, "Pieces: the face"))
def root_ladder(a: Art):
    """A ladder of roots on the Mountain's face: two thick carved roots climbing, rungs of smaller roots
    across them, for Root-way 2's long ascents."""
    for x in (40, 140):
        rope(a, f"M{x},600 C{x + 18},420 {x - 18},200 {x + 6},0", 22, color="#ddd3bd", depth=5)
    for k in range(9):
        y = 560 - k * 64
        rope(a, f"M42,{y} Q90,{y + 14} 138,{y - 6}", 10, color="#d4caB3", depth=3)


@asset(G, "rootway-face-ledge", group="pieces", title="Root-way: a ledge on the face", w=360, h=120,
       row=kit.row(M, "Pieces: the face"))
def face_ledge(a: Art):
    """One of Root-way 2's four ledges: a broken floor-edge of the tower jutting from the face, overgrown at
    its lip, carved with a rough top and a sheared under-side."""
    d = "M0,40 L360,30 L330,70 L280,120 L120,104 L30,80Z"
    shadow(a, d)
    a.open("g", filter=carve(a, 6, 0.9))
    a.path(d, fill="#d4caB3")
    a.close()
    rope(a, "M10,36 C100,20 260,24 350,30", 10, color="#c9c08f", depth=3)


@asset(G, "rootway-crown", group="pieces", title="Root-way: the broken crown with its bell frame (the goal)", w=560,
       h=400, row=kit.row(M, "Pieces: the face"))
def crown(a: Art):
    """Root-way 2's goal: the tower's broken crown carved as a jagged parapet, a timber bell frame standing
    in it with six bells hung, the whole in relief."""
    d = kit.P([(0, 400), (0, 220), (60, 170), (110, 210), (170, 150), (260, 190), (330, 140), (420, 200), (500, 160),
               (560, 210), (560, 400)], True)
    shadow(a, d)
    a.open("g", filter=carve(a, 6, 0.8))
    a.path(d, fill="#DCD2BC")
    a.close()
    a.open("g", filter=carve(a, 4, 0.3))
    a.path("M120,250 L140,40 L420,40 L440,250", fill="none", stroke="#d9cfb7", stroke_width=14)
    a.rect(130, 64, 300, 14, fill="#d9cfb7")
    for k in range(6):
        bx = 160 + k * 48
        a.path(kit.bell_d(bx, 112, 20), fill="#e6dec9")
    a.close()


@asset(G, "rootway-footprints", group="pieces", title="Root-way: the Ghost's wet footprints on a span", w=200, h=60,
       row=kit.row(M, "Pieces: the Ghost"))
def footprints(a: Art):
    """The Ghost going ahead: four wet footprints dark on the carved stone of a span, rising to the right,
    showing which span will swell first. Nothing else of him."""
    for k in range(4):
        x, y = 30 + k * 46, 44 - k * 8
        a.ellipse(x, y, 13, 7, fill="#7c8c88", opacity=0.55, transform=f"rotate({-12 + (k % 2) * 10} {x} {y})")
        a.ellipse(x - 3, y - 2, 4, 2, fill="#f0f4f2", opacity=0.7)


# ---- the band (faceless relief glyphs) ---------------------------------------------------------
def figure(a, d, extra=None, keeper=False):
    shadow(a, d, 4, 5, 0.3)
    a.open("g", filter=carve(a, 5, 0.35))
    a.path(d, fill="#E6DCC4" if keeper else "#DDD3BC")
    if extra:
        extra()
    a.close()


def staff(x0, y0, x1, y1, a):
    a.path(f"M{x0},{y0} L{x1},{y1}", fill="none", stroke="#d9cfb7", stroke_width=6, stroke_linecap="round")


def fig_asset(id, title, doc, draw, w=140, h=200):
    def fn(a: Art):
        draw(a)
    fn.__doc__ = doc
    asset(G, id, group="figures", title=title, w=w, h=h, row=kit.row(M, "Figures: the band (relief glyphs)"))(fn)


def keeper_walk(a):
    figure(a, kit.robe_d(64, 198, 1.62, lean=3), lambda: staff(100, 196, 112, 18, a), keeper=True)
    a.circle(113, 14, 7, fill=kit.AMBER, filter=kit.material(a, bevel=3, blur=1.5, spec=1))


def keeper_brace(a):
    figure(a, kit.robe_d(56, 198, 1.6, lean=12), lambda: staff(126, 198, 96, 40, a), keeper=True)
    a.circle(95, 36, 7, fill=kit.AMBER, filter=kit.material(a, bevel=3, blur=1.5, spec=1))


def keeper_sit(a):
    figure(a, kit.seated_d(50, 170, 1.55), lambda: staff(124, 198, 112, 30, a), keeper=True)
    a.circle(111, 26, 7, fill=kit.AMBER, filter=kit.material(a, bevel=3, blur=1.5, spec=1))


fig_asset("rootway-keeper", "Root-way: the keeper (walking)",
          "The keeper as the frieze carves her: a faceless robed glyph in a slightly paler stone, leaning into her "
          "walk, a staff in the lead with the amber bead at its head. Feet on the bottom edge.", keeper_walk)
fig_asset("rootway-keeper-brace", "Root-way: the keeper (bracing)",
          "The keeper bracing: the same glyph leaning back, her staff driven down at a slant into a node ahead of "
          "her, the amber bead high.", keeper_brace)
fig_asset("rootway-keeper-sit", "Root-way: the keeper (sitting at a rest)",
          "The keeper sitting at a rest, knees forward, her staff upright beside her.", keeper_sit)
fig_asset("rootway-pilgrim-a", "Root-way: a pilgrim (walking, upright)",
          "A pilgrim of the band as a frieze carves one: a faceless robed glyph walking upright, a bedroll at the "
          "shoulder. Feet on the bottom edge.",
          lambda a: figure(a, kit.robe_d(70, 198, 1.55), lambda: a.ellipse(84, 70, 18, 12, fill="#d4cab2")))
fig_asset("rootway-pilgrim-b", "Root-way: a pilgrim (walking, hooded and bowed)",
          "A second pilgrim glyph, hood drawn forward and head a little bowed, a pack low on the back.",
          lambda a: figure(a, kit.robe_d(68, 198, 1.5, stoop=6), lambda: a.rect(76, 90, 24, 40, rx=8, fill="#d4cab2")))
fig_asset("rootway-pilgrim-slow", "Root-way: the slowest pilgrim (stooped, with a stick)",
          "The slowest pilgrim, as Agathe walks: a stooped robed glyph with a short stick, last in the file.",
          lambda a: figure(a, kit.robe_d(66, 198, 1.4, stoop=14), lambda: staff(104, 198, 96, 120, a)))
fig_asset("rootway-pilgrim-carry", "Root-way: a pilgrim carrying another",
          "One robed glyph carrying another on the back, as Bram carries Agathe the last stretch if a span was "
          "not braced: two faceless shapes, one bowed under the other.",
          lambda a: figure(a, kit.robe_d(64, 198, 1.5, stoop=12) + " " + kit.robe_d(52, 120, 0.72, lean=-18)), w=150)
fig_asset("rootway-pilgrim-sit", "Root-way: a pilgrim (sitting at a rest)",
          "A pilgrim glyph sitting on a rest ledge, knees forward, hands hidden in the robe.",
          lambda a: figure(a, kit.seated_d(50, 172, 1.5)))


# ---- crack panels (the upper register, wordless) ------------------------------------------------
def panel(a, scene):
    a.rect(0, 0, 260, 170, fill=DEEP, filter=carve(a, 3, 0.6))
    a.rect(14, 14, 232, 142, fill="#cdc2aa", filter=kit.material(a, bevel=3, blur=1.6, incise=True, tex=0.5, freq=0.05))
    if scene:
        a.open("g", filter=carve(a, 3.5, 0.3))
        scene(a)
        a.close()


def panel_asset(key, title, doc, scene):
    def fn(a: Art):
        panel(a, scene)
    fn.__doc__ = doc
    asset(G, f"rootway-crack-{key}", group="cards", title=title, w=260, h=170,
          row=kit.row(M, "Rests: a heard crack (upper register panel)"))(fn)


C = "#e6dec9"
panel_asset("blank", "Root-way: crack panel, uncarved",
            "A recessed panel in the frieze's upper register, its face still blank: a rest where nobody was heard.", None)
panel_asset("chair", "Root-way: crack panel, a chair that holds her (Agathe)",
            "A small wordless panel: a high-backed chair with straps at its arms, a thin line running up to a stand "
            "beside it, and a window beyond onto a level plain. Nobody in the chair.",
            lambda a: (a.path("M70,140 L70,40 L110,40 L110,96 L150,96 L150,140", fill="none", stroke=C, stroke_width=8),
                       a.rect(66, 100, 90, 10, fill=C), a.line(170, 140, 170, 46, stroke=C, stroke_width=5),
                       a.path("M170,50 Q150,70 130,98", fill="none", stroke=C, stroke_width=2.5),
                       a.rect(186, 36, 46, 60, fill="none", stroke=C, stroke_width=5), a.line(186, 76, 232, 76, stroke=C,
                                                                                       stroke_width=3)))
panel_asset("cough", "Root-way: crack panel, warm stale air (Bram)",
            "A small wordless panel: a low ceiling with a vent in it, and heavy curls of air falling from the vent "
            "onto an empty pallet.",
            lambda a: (a.rect(30, 30, 200, 12, fill=C), a.rect(110, 42, 40, 14, fill=C),
                       *[a.path(f"M{118 + k * 10},{60 + k * 4} q-16,20 0,36 q16,16 0,34", fill="none", stroke=C,
                                stroke_width=5) for k in range(3)],
                       a.rect(50, 132, 160, 14, rx=6, fill=C)))
panel_asset("stamp", "Root-way: crack panel, a stamp and forms; a queue beyond glass (Lucan)",
            "A small wordless panel: a hand-stamp lifted over a stack of forms on a desk, and behind a pane of glass a "
            "row of small upright shapes waiting.",
            lambda a: (a.rect(30, 110, 120, 12, fill=C), *[a.rect(44 + k * 4, 96 - k * 6, 60, 8, fill=C) for k in range(3)],
                       a.rect(62, 40, 26, 20, fill=C), a.rect(70, 60, 10, 18, fill=C), a.rect(58, 78, 34, 8, fill=C),
                       a.line(166, 30, 166, 146, stroke=C, stroke_width=4),
                       *[a.rect(180 + k * 14, 100, 9, 40, rx=4, fill=C) for k in range(4)]))
panel_asset("floodlight", "Root-way: crack panel, floodlight white and a line of shields (Zora)",
            "A small wordless panel: a floodlight on a mast pouring a wedge of light down onto a row of tall shields "
            "standing edge to edge.",
            lambda a: (a.line(46, 146, 46, 34, stroke=C, stroke_width=6), a.rect(36, 30, 24, 14, fill=C),
                       a.path("M58,40 L230,100 L230,130 L70,48Z", fill=C, opacity=0.6),
                       *[a.rect(92 + k * 28, 96, 22, 50, rx=4, fill=C) for k in range(5)]))
panel_asset("chant", "Root-way: crack panel, a chant cut up by wind (Iskra)",
            "A small wordless panel: a banner on a pole torn into strips by wind lines streaming across it.",
            lambda a: (a.line(60, 146, 60, 30, stroke=C, stroke_width=6),
                       *[a.path(f"M62,{38 + k * 16} q40,{-6 + k * 3} 80,0 q20,-4 {40 + k * 8},2", fill="none", stroke=C,
                                stroke_width=7) for k in range(4)],
                       *[a.line(150, 44 + k * 22, 236, 40 + k * 22, stroke=C, stroke_width=2.5) for k in range(4)]))
