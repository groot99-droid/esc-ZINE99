"""Fresco walk (2D, scroll): buon fresco on cracked plaster.

Earth pigments laid into wet lime plaster in day patches with visible seams; branching cracks, and where
plaster has flaked, the cold grey concrete of the Age beneath (docs/graphic_styles.json). The pigments are
the old wall-painter's few: sinopia red, yellow ochre, terre verte, a little lapis, vine black, lime white,
and gold only as ochre. Paint sits soft-edged in the plaster and is roughened by it. The panels paint the
scripture's verses (DESIGN.md section 5); nobody is painted as a person: the Suit-Demons are blocks on the
Mountains, the Caged a cage with an amber light, Aleglethan his halos round an empty centre, the
Sky-Daughter a field of sky, the Doorwarden a key, the Watchers empty outlines, crowds rows of lamps.

Inside a crack the Age shows in its own look, gray-teal and film grain, the only place it appears
(section 10): his painted lines, an RCC plate, the hub's glass and the rest. Never a body, never a wound."""
import math

from artkit import Art, asset, f, sibling

kit = sibling(__file__, "_kit")
G, M = kit.G, "fresco"
PLASTER, PLASTER2, WET = "#EDE4D0", "#E2D7BF", "#C9BEA6"
SIN, OCH, TV, LAP, BLK, GLD = kit.SINOPIA, kit.OCHRE, kit.TERREVERTE, kit.LAPIS, "#3a3530", "#C9A44A"


def pigment(a, rough=3.0):
    """Open a group whose shapes read as pigment in plaster: edges roughened, softened a little."""
    fid = a.uid("pig")
    a.defn(f'<filter id="{fid}" x="-5%" y="-5%" width="110%" height="110%">'
           f'<feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves="2" seed="{a.rng.randint(1, 997)}" result="n"/>'
           f'<feDisplacementMap in="SourceGraphic" in2="n" scale="{f(rough)}" result="d"/>'
           f'<feGaussianBlur in="d" stdDeviation="0.7"/></filter>')
    a.open("g", filter=f"url(#{fid})", opacity="0.9")


def plaster(a, x=0, y=0, w=None, h=None, color=PLASTER):
    w = a.w if w is None else w
    h = a.h if h is None else h
    a.rect(x, y, w, h, fill=color, filter=kit.material(a, bevel=1, blur=1, tex=0.7, freq=0.05, flat=0.98))


def bloom(a, x=0, y=0, w=None, h=None):
    """Lime bloom and damp over painted plaster: the wall's age on top of the paint."""
    w = a.w if w is None else w
    h = a.h if h is None else h
    kit.mottle(a, x, y, w, h, "#ffffff", 0.22, 0.015)
    kit.mottle(a, x, y, w, h, "#b9a98a", 0.15, 0.008)
    kit.grain(a, 0.12, 0.8, x, y, w, h)


def seams(a, xs, y0, y1, color="#c8bca2"):
    for x in xs:
        pts = [(x + a.rng.uniform(-14, 14), y0 + k * (y1 - y0) / 8) for k in range(9)]
        a.path(kit.P(pts), fill="none", stroke=color, stroke_width=2, opacity=0.9)


# ---- backdrops ---------------------------------------------------------------------------------
def wall(a, drum):
    plaster(a, color=PLASTER2 if drum else PLASTER)
    pigment(a, 2)
    a.rect(0, 0, a.w, 44, fill=SIN if not drum else LAP, opacity=0.75)        # the upper band
    a.rect(0, 44, a.w, 8, fill=OCH, opacity=0.8)
    a.rect(0, 560, a.w, 10, fill=OCH, opacity=0.8)
    a.rect(0, 570, a.w, 150, fill=TV if not drum else SIN, opacity=0.55)    # the dado
    for x in range(40, a.w, 160):                                           # painted marbling in the dado
        a.path(f"M{x},590 q30,40 70,20 t70,40", fill="none", stroke=BLK, stroke_width=2, opacity=0.25)
    for x in range(0, a.w, 640):                                            # painted frames for the scenes
        a.rect(x + 50, 80, 540, 450, fill="none", stroke=SIN, stroke_width=6, opacity=0.6)
    a.close()
    seams(a, range(300, a.w, 420), 0, 720)
    if drum:                                                                # the drum's curve, and lamp light
        a.rect(0, 0, a.w, a.h, fill=a.gradient([(0, "#000"), (0.5, "#000"), (1, "#000")], x2=1, y2=0), opacity=0.0)
        for x in range(0, a.w, 640):
            a.rect(x, 0, 640, 720, fill=a.gradient([(0, "#3a3020"), (0.5, "#fff6dc"), (1, "#3a3020")], x2=1, y2=0),
                   opacity=0.16)
        for x in range(320, a.w, 640):
            a.circle(x, 600, 150, fill=a.radial([(0, kit.AMBER2, 0.3), (1, kit.AMBER2, 0)]))
    bloom(a)


@asset(G, "fresco-corridor-wall", group="backdrops", title="Fresco walk: the corridor wall (Fresco 1)", w=2560, h=720,
       row=kit.row(M, "Backdrops: parallax, Fresco 1 (the corridor)"))
def corridor_wall(a: Art):
    """The corridor at Snakehead plastered as scripture: lime plaster in day patches with their seams
    showing, a sinopia band at the top, a terre verte dado painted as marble at the foot, and empty painted
    frames every 640 units where the scene panels hang. Tiles left to right; the back layer."""
    wall(a, False)


@asset(G, "fresco-drum-wall", group="backdrops", title="Fresco walk: the drum's scripture ring (Fresco 2)", w=2560, h=720,
       row=kit.row(M, "Backdrops: parallax, Fresco 2 (the drum)"))
def drum_wall(a: Art):
    """The plaster ring inside the shrine's drum: the same day-patched plaster with a lapis band above and a
    sinopia dado, the wall shading as it curves away between frames, oil-lamp light pooled low."""
    wall(a, True)


@asset(G, "fresco-scaffold", group="backdrops", title="Fresco walk: the scaffold (two planks, front layer)", w=2560,
       h=720, row=kit.row(M, "Backdrops: the scaffold"))
def scaffold(a: Art):
    """A transparent front layer: the scaffold of two planks, upper at 330 and lower at 640 (their top
    edges), on lashed poles, painted in the same earth colours so it sits in the wall's world."""
    pigment(a, 2.5)
    for x in range(120, a.w, 400):
        a.rect(x, 200, 16, 520, fill="#7a5a3a")
        for y in (330, 640):
            a.path(f"M{x - 6},{y + 22} l28,10 M{x - 6},{y + 32} l28,-10", stroke="#c9b07a", stroke_width=4)
    for y in (330, 640):
        a.rect(0, y, a.w, 22, fill="#9a7650")
        a.rect(0, y + 18, a.w, 6, fill="#5e432a")
        for x in range(0, a.w, 220):
            a.line(x, y + 2, x, y + 20, stroke="#5e432a", stroke_width=2)
    a.close()


@asset(G, "fresco-daylight", group="ui", title="Fresco walk: the moving band of daylight", w=420, h=720,
       row=kit.row(M, "The daylight band (the giornata's clock)"))
def daylight(a: Art):
    """The band of daylight that moves along the wall: a soft warm shaft, brightest in its middle, fading
    to nothing at both edges. Lay it over the wall with screen or normal blending; behind it the plaster
    dries."""
    a.rect(0, 0, 420, 720, fill=a.gradient([(0, "#fff6dc"), (1, "#fff6dc")], x2=1, y2=0), opacity=0.0)
    a.rect(0, 0, 420, 720, fill=a.radial([(0, "#fff8e2", 0.55), (0.6, "#fff3d0", 0.25), (1, "#fff3d0", 0)], cx=0.5, cy=0.4,
                                         r=0.6))
    for k in range(5):
        a.line(80 + k * 60, 0, 40 + k * 60, 720, stroke="#fffaf0", stroke_width=30, opacity=0.04)


@asset(G, "fresco-wet-patch", group="pieces", title="Fresco walk: the day's wet plaster (giornata)", w=420, h=480,
       row=kit.row(M, "The giornata"))
def wet_patch(a: Art):
    """The day's patch of fresh plaster ahead of her: a darker, wetter, irregular patch with a sheen and a
    trowelled edge, still unpainted; mend only while it is under the light."""
    d = kit.P([(20, 30), (200, 10), (400, 40), (410, 260), (390, 470), (180, 450), (10, 470), (30, 250)], True)
    a.path(d, fill=WET, filter=kit.material(a, bevel=3, blur=6, tex=0.5, freq=0.04, flat=0.9))
    a.path(d, fill="none", stroke="#c2b69e", stroke_width=3)
    for k in range(6):
        a.path(f"M{60 + k * 50},{80 + k * 30} q60,-20 120,0", fill="none", stroke="#f2ecdc", stroke_width=3, opacity=0.5)


# ---- scene panels ------------------------------------------------------------------------------
def panel_bg(a):
    plaster(a)
    seams(a, (a.rng.uniform(150, 330),), 0, a.h)


def panel_frame(a):
    pigment(a, 2)
    a.rect(8, 8, a.w - 16, a.h - 16, fill="none", stroke=SIN, stroke_width=8)
    a.close()
    bloom(a)


def panel(key, title, doc, scene, row="Scene panels: the scripture"):
    def fn(a: Art):
        panel_bg(a)
        pigment(a)
        scene(a)
        a.close()
        panel_frame(a)
    fn.__doc__ = doc
    asset(G, f"fresco-panel-{key}", group="cards", title=title, w=480, h=360, row=kit.row(M, row))(fn)


def mountains(a, xs=((90, 240), (220, 290), (350, 210)), base=320):
    for x, h in xs:
        a.poly([(x - 60, base), (x - 40, base - h), (x + 40, base - h), (x + 60, base)], fill=TV)
        for j in range(1, 6):
            a.line(x - 42, base - h + j * h / 6, x + 42, base - h + j * h / 6, stroke=PLASTER, stroke_width=2, opacity=0.6)


def scene_demons(a):
    a.rect(16, 16, 448, 328, fill="#d8c9a6", opacity=0.6)
    mountains(a, ((90, 190), (220, 230), (350, 170)))
    for x, h in ((90, 190), (220, 230), (350, 170)):
        top = 320 - h
        a.rect(x - 24, top - 44, 48, 44, fill=BLK)                   # a seated block in a suit
        a.path(f"M{x - 10},{top - 44} L{x},{top - 20} L{x + 10},{top - 44}Z", fill=PLASTER)
        a.circle(x, top - 58, 14, fill=SIN)
        for s in (-1, 1):                                             # horns, the demon's mark
            a.path(f"M{x + s * 8},{top - 68} l{s * 8},-14", stroke=SIN, stroke_width=4)
    for k in range(12):                                               # the air they sold: small sinopia coins
        a.circle(40 + k * 36, 334, 6, fill=SIN)


def scene_caged(a):
    a.rect(16, 16, 448, 328, fill="#e2cf9e", opacity=0.5)
    a.path("M40,344 Q240,180 440,344Z", fill=TV)                     # the hill and the cave mouth
    a.path("M190,344 Q240,280 290,344Z", fill=BLK)
    for k in range(5):
        a.path(f"M240,{280 - k * 30} q-20,-15 0,-30", fill="none", stroke=OCH, stroke_width=5, opacity=0.8)
    kit.cage_glyph(a, 240, 110, 1.4, color=SIN, orb=kit.AMBER)
    a.circle(240, 116, 60, fill=a.radial([(0, kit.AMBER2, 0.5), (1, kit.AMBER2, 0)]))


def scene_shapes(a):
    for k in range(5):                                                # blank niches: his shapes, many and no two alike
        x = 40 + k * 84
        a.path(f"M{x},300 L{x},120 A34,34 0 0 1 {x + 68},120 L{x + 68},300Z", fill="#d2c2a0")
        a.path(f"M{x},300 L{x},120 A34,34 0 0 1 {x + 68},120 L{x + 68},300Z", fill="none", stroke=SIN, stroke_width=3)
        a.rect(x - 4, 300, 76, 12, fill=OCH)
    a.rect(30, 40, 420, 30, fill=OCH, opacity=0.5)


def scene_readers(a):
    a.rect(16, 16, 448, 328, fill="#cdb98f", opacity=0.5)
    for r in range(6):                                                # the crowd as rows of lamps
        for k in range(14 - r):
            x = 40 + r * 14 + k * 30
            y = 320 - r * 34
            a.path(f"M{x},{y} l10,-26 l10,26Z", fill=SIN if (k + r) % 3 else BLK)
            a.circle(x + 10, y - 30, 4, fill=kit.AMBER2)


def scene_sower(a):
    a.rect(16, 16, 448, 328, fill="#e0c79a", opacity=0.5)
    mountains(a, ((80, 260),))
    a.rect(56, 34, 48, 26, fill=BLK)
    a.path("M110,60 Q260,10 430,200", fill="none", stroke=kit.RUST, stroke_width=4, stroke_dasharray="2 10",
           stroke_linecap="round")
    for k in range(40):
        t = a.rng.random()
        x, y = 110 + 320 * t, 60 + 140 * t * t - 40 * math.sin(t * math.pi)
        a.circle(x + a.rng.uniform(-14, 14), y + a.rng.uniform(-14, 14), a.rng.uniform(2, 4), fill=kit.OCHRE)
    for x in (300, 360, 420):                                         # the bloom where it fell
        for k in range(6):
            t = k * math.pi / 3
            a.ellipse(x + 14 * math.cos(t), 300 + 14 * math.sin(t), 10, 6, fill=kit.RUST, transform=f"rotate({k * 60} {x + 14 * math.cos(t)} {300 + 14 * math.sin(t)})")


def scene_low(a):
    a.rect(16, 16, 448, 328, fill="#d6c7a4", opacity=0.5)
    mountains(a, ((160, 230), (300, 280)), base=250)
    a.rect(40, 250, 400, 40, fill=SIN, opacity=0.8)                   # the plinth
    for k in range(10):
        a.rect(50 + k * 39, 296, 30, 30, fill=OCH)                    # the Low's roofs under it
    for x in (140, 240, 340):                                         # the Mountains breathing out onto them
        a.path(f"M{x},250 q-14,20 0,40 q14,20 0,40", fill="none", stroke=BLK, stroke_width=4, opacity=0.6)


def scene_halos(a):
    a.rect(16, 16, 448, 328, fill="#e6d8b0", opacity=0.6)
    a.rect(170, 200, 140, 144, fill=TV)                               # the Heart of the Mountain, a drum
    a.ellipse(240, 200, 70, 14, fill="#a8b29a")
    for r in (40, 64, 88, 112, 136):
        a.circle(240, 170, r, fill="none", stroke=GLD, stroke_width=8)
    a.rect(226, 280, 28, 64, fill=BLK)                                # the door he left


def scene_breath(a):
    a.rect(16, 16, 448, 328, fill="#e3d2a8", opacity=0.5)
    mountains(a, ((240, 230),))
    for k in range(6):
        a.path(f"M{120 + k * 50},344 C{120 + k * 50},250 220,120 236,{40 + k * 4}", fill="none", stroke=PLASTER,
               stroke_width=5, opacity=0.8)
    kit.cage_glyph(a, 240, 64, 0.7, color=SIN, orb="#b98a3a")
    for k in range(8):                                                # the Breath coming down
        x = 40 + k * 56
        a.path(f"M{x},70 q10,40 0,80 q-10,40 0,80", fill="none", stroke=LAP, stroke_width=3, opacity=0.6)


def scene_scales(a):
    a.rect(16, 16, 448, 328, fill="#e6d6ae", opacity=0.6)
    a.rect(232, 90, 16, 210, fill=SIN)
    a.rect(110, 84, 260, 12, fill=SIN)
    for x in (130, 350):
        a.line(x, 96, x - 40, 180, stroke=SIN, stroke_width=3)
        a.line(x, 96, x + 40, 180, stroke=SIN, stroke_width=3)
        a.path(f"M{x - 60},180 Q{x},220 {x + 60},180Z", fill=GLD)
    a.rect(180, 300, 120, 24, fill=OCH)


def scene_sky(a):
    a.rect(16, 16, 448, 328, fill=kit.SKY, opacity=0.75)
    for k in range(6):
        a.path(f"M{30 + k * 70},{80 + (k % 2) * 30} q30,-20 60,0 q20,-14 40,4", fill="none", stroke=PLASTER, stroke_width=6,
               opacity=0.7)
    for k in range(5):                                               # the same sheet, printed again and again
        a.rect(150 + k * 14, 160 + k * 14, 120, 150, fill=PLASTER, stroke=LAP, stroke_width=2, opacity=0.9)


def scene_key(a):
    a.rect(16, 16, 448, 328, fill="#d9c9a2", opacity=0.5)
    a.rect(150, 70, 180, 260, fill=TV)                                # the Door
    a.circle(240, 170, 36, fill="none", stroke=GLD, stroke_width=12)  # the key she kept, large
    a.rect(234, 204, 12, 110, fill=GLD)
    a.rect(246, 270, 30, 12, fill=GLD)
    a.rect(246, 296, 22, 12, fill=GLD)


def scene_watchers(a):
    a.rect(16, 16, 448, 328, fill="#d4c39c", opacity=0.5)
    for k in range(4):                                                # four empty outlines
        x = 70 + k * 104
        a.path(kit.robe_d(x, 320, 2.2), fill="none", stroke=SIN, stroke_width=5)
    a.path("M30,60 Q240,10 450,60", fill="none", stroke=OCH, stroke_width=6)


panel("demons", "Fresco walk: the Suit-Demons on their Mountains",
      "A fresco panel: three Glass Mountains in terre verte banded with their floors, and on each top a seated black "
      "block in a suit with a sinopia head and two small horns, the Suit-Demons; a row of small red coins along the "
      "foot, the air they sold. In the Age of Glass the Suit-Demons sat on the Mountains.", scene_demons)
panel("caged", "Fresco walk: the Caged comes up out of the cave",
      "A fresco panel: a green hill with a black cave mouth, ochre breath curling up out of it, and above, never a "
      "figure, a small sinopia cage with an amber light glowing in it: the Caged came up out of the cave with the "
      "amber in his arm.", scene_caged)
panel("shapes", "Fresco walk: his shapes were many (blank niches)",
      "A fresco panel: five painted niches in a row on ochre plinths, each left blank: his shapes were many and no two "
      "alike. With carried shapes, the page lays one in a niche; with none, they stay blank.", scene_shapes)
panel("readers", "Fresco walk: the Readers and the Marchers (a crowd of lamps)",
      "A fresco panel: the crowd as scripture paints it, rows of small sinopia and black cloaks each under a lamp, "
      "massed up the panel. No faces.", scene_readers)
panel("sower", "Fresco walk: the Ochre Sower",
      "A fresco panel in rust and ochre: from a black block on a green Mountain a long arc of ochre seed is sown "
      "across the sky and falls into rust-red blooms at the foot. No figure: the sowing is the arc.", scene_sower)
panel("low", "Fresco walk: the Low breathed what the Mountains breathed out",
      "A fresco panel: two Mountains on a red plinth, small ochre roofs crowded under it, black breath curling down "
      "from the Mountains onto the roofs.", scene_low)
panel("halos", "Fresco walk: Aleglethan's halos round the Heart of the Mountain",
      "A fresco panel: a green-grey drum, the Heart of the Mountain, ringed by five gilded-ochre halos, and in its "
      "foot a small black door: Aleglethan set his halos round the Heart of the Mountain, and left a door. The halos "
      "ring an empty centre: Aleglethan is shown only as his light.", scene_halos, row="Scene panels: the scripture (Fresco 2)")
panel("breath", "Fresco walk: the Caged went up the Mountain on the Breath",
      "A fresco panel: one tall Mountain with pale breath streaming up its sides to a small cage at its peak whose "
      "light has dimmed, and lapis lines of the Breath coming down over everything.", scene_breath,
      row="Scene panels: the scripture (Fresco 2)")
panel("scales", "Fresco walk: he weighed the peace and it was even",
      "A fresco panel: the Scales in sinopia on an ochre plinth, their two ochre-gold pans level.", scene_scales,
      row="Scene panels: the scripture (Fresco 2)")
panel("sky", "Fresco walk: the Sky-Daughter (The First Word only)",
      "A fresco panel in the painted sky's blue with white cloud strokes, and the same pale sheet painted over and "
      "over, overlapping: the Sky-Daughter as scripture keeps her, never as a figure. Fresco 2, only after The "
      "First Word.", scene_sky, row="Scene panels: the scripture (Fresco 2)")
panel("doorwarden", "Fresco walk: the Doorwarden's key",
      "A fresco panel: a terre verte door and over it, large, the ochre-gold key she kept: the Doorwarden, who kept "
      "the key and said Hope. Fresco 2, when The First Word was not played.", scene_key,
      row="Scene panels: the scripture (Fresco 2)")
panel("watchers", "Fresco walk: the Four Watchers (empty outlines)",
      "A fresco panel: four robed outlines in sinopia line with nothing painted inside them, under an ochre arc: the "
      "Four Watchers, or with the Four Taken the same four outlines.", scene_watchers)


@asset(G, "fresco-verse-band", group="ui", title="Fresco walk: a painted verse band (blank)", w=640, h=80,
       row=kit.row(M, "Verses: lettered over a painted band"))
def verse_band(a: Art):
    """A painted banderole for a verse under a panel: an ochre ribbon with forked ends and a sinopia border,
    blank, for the verse in serif capitals."""
    plaster(a)
    pigment(a, 2)
    a.path("M0,14 L60,14 L60,66 L0,66 L22,40Z M640,14 L580,14 L580,66 L640,66 L618,40Z", fill=SIN)
    a.rect(50, 10, 540, 60, fill="#e6cf95")
    a.rect(50, 10, 540, 60, fill="none", stroke=SIN, stroke_width=4)
    a.close()
    bloom(a)


# ---- cracks ------------------------------------------------------------------------------------
def crack_asset(key, seed_angle, n):
    def fn(a: Art):
        for k in range(n):
            kit.crack(a, 150 + a.rng.uniform(-30, 30), 20 + k * 30, 260, seed_angle + a.rng.uniform(-20, 20), 3.5,
                      "#4f463a", branches=2, light="#fbf7ec")
    fn.__doc__ = (f"A crack in the painted plaster, transparent around it: a dark branching hairline with a lit lower "
                  f"lip, {n} main run{'s' if n > 1 else ''}. Lay it over any panel or wall.")
    asset(G, f"fresco-crack-{key}", group="pieces", title=f"Fresco walk: a crack ({key})", w=300, h=300,
          row=kit.row(M, "Cracks"))(fn)


crack_asset("hairline", 90, 1)
crack_asset("branching", 80, 2)
crack_asset("spread", 70, 3)


@asset(G, "fresco-crack-mended", group="pieces", title="Fresco walk: a crack mended (fresh lime)", w=300, h=300,
       row=kit.row(M, "Cracks"))
def crack_mended(a: Art):
    """A crack mended: a band of fresh lime trowelled into it, paler and wetter than the wall, its verse
    repainted while the patch was wet; the line still faintly shows."""
    pts = kit.crack_pts(a, 150, 10, 280, 90)
    a.path(kit.P(pts), fill="none", stroke="#e4dbc6", stroke_width=26, stroke_linecap="round", stroke_linejoin="round",
           filter=kit.material(a, bevel=2, blur=3, tex=0.4, freq=0.06, flat=0.92))
    a.path(kit.P(pts), fill="none", stroke="#d8ccb2", stroke_width=1.5, opacity=0.7)


@asset(G, "fresco-flake", group="pieces", title="Fresco walk: a flaked hole (frame for what is under)", w=320, h=240,
       row=kit.row(M, "Cracks"))
def flake(a: Art):
    """A hole where the plaster has flaked away: a broken edge showing the plaster's thickness in layers,
    its middle transparent, for a fresco-under image to show through."""
    outer = [(10, 30), (120, 4), (240, 14), (312, 70), (300, 190), (200, 236), (60, 226), (6, 140)]
    inner = [(40, 50), (130, 30), (230, 40), (284, 84), (272, 176), (190, 210), (70, 200), (34, 134)]
    d = kit.P(outer, True) + " " + kit.P(inner[::-1], True)
    a.path(d, fill="#e9e0cb", fill_rule="evenodd", filter=kit.material(a, bevel=5, blur=2.5, tex=0.8, freq=0.08, flat=0.95))
    a.path(kit.P(inner, True), fill="none", stroke="#9c9077", stroke_width=4)


# ---- under the cracks: the Age, in its own look -------------------------------------------------
def age(a):
    a.rect(0, 0, a.w, a.h, fill=kit.CONCRETE)
    kit.mottle(a, 0, 0, a.w, a.h, kit.TEAL, 0.6, 0.02)
    kit.mottle(a, 0, 0, a.w, a.h, "#3b4748", 0.35, 0.05)
    for y in range(40, a.h, 60):
        a.line(0, y, a.w, y, stroke="#4b5859", stroke_width=1, opacity=0.4)


def age_end(a):
    kit.grain(a, 0.42, 1.1)
    a.vignette(0.45)


def under(key, title, doc, scene):
    def fn(a: Art):
        age(a)
        scene(a)
        age_end(a)
    fn.__doc__ = doc + " Gray-teal concrete and film grain: the Age's own look, seen only through a crack."
    asset(G, f"fresco-under-{key}", group="documents", title=title, w=320, h=240,
          row=kit.row(M, "Under the cracks: the Age"))(fn)


def painted(a, lines, size=30, y0=110):
    for k, s in enumerate(lines):
        kit.label(a, 160, y0 + k * size * 1.2, s, size=size, family="sans-serif", fill="#111", anchor="middle",
                  font_weight="bold", fit=kit.fitw(s, size, 280, .66), opacity=0.9)


def plate(a, x, y, w, h, text):
    a.rect(x, y, w, h, rx=4, fill="#9aa5a4", stroke="#1b1f20", stroke_width=3)
    for cx, cy in ((x + 8, y + 8), (x + w - 8, y + 8), (x + 8, y + h - 8), (x + w - 8, y + h - 8)):
        a.circle(cx, cy, 3, fill="#1b1f20")
    kit.label(a, x + w / 2, y + h * .5 + h * .2, text, size=h * .52, family="sans-serif", fill="#1b1f20", anchor="middle",
              font_weight="bold", letter_spacing="4")


under("ring", "Under the crack: STAY OUTSIDE THE RING",
      "Behind the plaster, black paint on grey concrete in a hand that is not scripture's: STAY OUTSIDE THE RING.",
      lambda a: painted(a, ["STAY OUTSIDE", "THE RING."], 36, 110))
under("two-marks", "Under the crack: TWO MARKS. NOT THREE.",
      "Behind the plaster, his painted line from the Finale's corridor: TWO MARKS. NOT THREE., with two painted strokes.",
      lambda a: (painted(a, ["TWO MARKS.", "NOT THREE."], 34, 100),
                 a.line(120, 190, 140, 220, stroke="#111", stroke_width=8), a.line(160, 190, 180, 220, stroke="#111", stroke_width=8)))
under("names", "Under the crack: a ring of painted names (one of the 999)",
      "Behind the plaster, part of a painted ring of names in small black marks round a circle, and one place in it "
      "left clear for the one name the page shows in text.",
      lambda a: ([a.rect(160 + 110 * math.cos(t) - 14, 120 + 80 * math.sin(t) - 3, 28, 6, fill="#111", opacity=0.8,
                         transform=f"rotate({math.degrees(t) + 90} {160 + 110 * math.cos(t)} {120 + 80 * math.sin(t)})")
                  for t in [k * 2 * math.pi / 30 for k in range(30) if k not in (7, 8)]],
                 a.rect(110, 108, 100, 22, fill="#c4cdcb", opacity=0.12)))
under("conduit", "Under the crack: an RCC plate on a conduit",
      "Behind the plaster, a steel conduit running across the concrete in brackets, with a riveted plate on it stamped RCC.",
      lambda a: (a.rect(0, 90, 320, 44, fill="#4f5b5c", stroke="#1b1f20", stroke_width=2),
                 [a.rect(x, 82, 14, 60, fill="#2f393a") for x in (40, 270)], plate(a, 110, 150, 110, 50, "RCC")))
under("lacquer", "Under the crack: a black lacquered plate",
      "Behind the Many Shapes panel, a fragment of hard black lacquered plate set into the concrete, faceted and "
      "glossy: what his wounds armoured over into. No body, no wound.",
      lambda a: [a.poly([(100 + k * 26, 60 + (k % 2) * 20), (150 + k * 26, 50), (180 + k * 20, 120), (120 + k * 24, 160)],
                        fill="#0c0d0e", stroke="#5e7375", stroke_width=2, opacity=0.95) for k in range(3)])
under("angels", "Under the crack: the cult's painted angels",
      "Behind the Many Shapes panel, when no shapes were carried: the cult's painted angels, crude black wings sprayed "
      "on the concrete, three pairs.",
      lambda a: [a.path(f"M{x},120 q-50,-40 -70,10 q30,-10 40,10 q-20,0 -26,24 q30,-16 56,-10Z M{x},120 q50,-40 70,10 "
                        f"q-30,-10 -40,10 q20,0 26,24 q-30,-16 -56,-10Z", fill="#111", opacity=0.85, transform=f"translate({x * .3} 40) scale(0.7)") for x in (70, 160, 250)])
under("glass", "Under the crack: the hub's glass, its etched panel code",
      "Behind the drum's plaster, the hub's own glass: a pale pane in a steel frame with a small etched code in one corner.",
      lambda a: (a.rect(30, 20, 260, 200, fill="#c4d2d3", opacity=0.55, stroke="#2f393a", stroke_width=6),
                 a.line(60, 40, 140, 200, stroke="#ffffff", stroke_width=3, opacity=0.4),
                 kit.label(a, 270, 206, "PNL 3-C-117", size=13, family="monospace", fill="#2f393a", anchor="end")))
under("grille", "Under the crack: an air-handler grille",
      "Behind the verse of the Low, a steel air-handler grille set in the concrete, its louvres dark.",
      lambda a: (a.rect(50, 30, 220, 180, fill="#2f393a", stroke="#1b1f20", stroke_width=4),
                 [a.rect(60, 40 + k * 20, 200, 10, fill="#8a9a99") for k in range(8)]))
under("emitter", "Under the crack: a hard-light emitter housing stamped RCC",
      "Behind Aleglethan's halos, the housing of a hard-light emitter, a ribbed steel box with a dead lens, stamped RCC.",
      lambda a: (a.rect(60, 50, 200, 120, rx=8, fill="#4f5b5c", stroke="#1b1f20", stroke_width=3),
                 [a.rect(70 + k * 18, 60, 8, 100, fill="#3b4748") for k in range(4)],
                 a.circle(210, 110, 30, fill="#c4cdcb", stroke="#1b1f20", stroke_width=4),
                 plate(a, 70, 180, 100, 40, "RCC")))
under("pips", "Under the crack: brass pip tokens set in the plaster",
      "Behind the Scales, a short stack of brass pip tokens pressed into the concrete, each stamped with dots.",
      lambda a: [(a.ellipse(160, 170 - k * 18, 60, 16, fill="#8f7a45", stroke="#1b1f20", stroke_width=2),
                  [a.circle(140 + j * 20, 170 - k * 18, 3, fill="#1b1f20") for j in range(k % 3 + 1)]) for k in range(5)])
under("cycle", "Under the crack: CYCLE 41, stencilled",
      "Behind the Sky-Daughter (The First Word only), the stencilled words CYCLE 41 on concrete, the stencil's bridges showing.",
      lambda a: kit.label(a, 160, 140, "CYCLE 41", size=50, family="monospace", fill="#111", anchor="middle",
                          font_weight="bold", fit=280))
under("tract", "Under the crack: a printed tract page",
      "Behind the doctrine's verse, a photocopied tract page pasted on the concrete, its headline in his words, GO HOME., "
      "and blocks of grey type under it.",
      lambda a: (a.rect(70, 20, 180, 210, fill="#dcdcd4", transform="rotate(-4 160 120)"),
                 kit.label(a, 160, 70, "GO HOME.", size=34, family="sans-serif", fill="#111", anchor="middle",
                           font_weight="bold", transform="rotate(-4 160 120)"),
                 [a.rect(90, 96 + k * 16, 140 - (k % 3) * 20, 7, fill="#555", transform="rotate(-4 160 120)") for k in range(7)]))


# ---- the keeper on the scaffold (a painted glyph) and the choices -------------------------------
def keeper(a, pose):
    pigment(a, 2)
    if pose == "lean":
        a.path(kit.robe_d(70, 238, 1.95, lean=24, stoop=8), fill="#6f5a45")
    else:
        a.path(kit.robe_d(70, 238, 1.95), fill="#6f5a45")
    a.path(kit.robe_d(70, 238, 1.95, lean=24 if pose == "lean" else 0, stoop=8 if pose == "lean" else 0), fill="none",
           stroke=SIN, stroke_width=3)
    if pose == "trowel":
        a.path("M96,120 L134,84", stroke="#3d3229", stroke_width=7, stroke_linecap="round")
        a.poly([(128, 72), (152, 78), (142, 98)], fill="#9a8f80")
    a.ellipse(36 if pose != "lean" else 30, 232, 20, 8, fill=PLASTER2, stroke="#6f5a45", stroke_width=3)
    a.close()


for _p, _t, _d in (("walk", "Fresco walk: the keeper (walking)", "The keeper as a painted glyph on the scaffold: a faceless "
                    "umber robe outlined in sinopia, her lime pot at her feet. Feet on the bottom edge."),
                   ("trowel", "Fresco walk: the keeper (mending)", "The keeper mending: the same painted glyph with a trowel "
                    "raised to the wall."),
                   ("lean", "Fresco walk: the keeper (leaning in to look)", "The keeper leaning in to a crack, the glyph "
                    "bent forward toward the wall.")):
    def _fn(a: Art, _p=_p):
        keeper(a, _p)
    _fn.__doc__ = _d
    asset(G, f"fresco-keeper-{_p}" if _p != "walk" else "fresco-keeper", group="figures", title=_t, w=180, h=240,
          row=kit.row(M, "Figures: the keeper"))(_fn)


def cartouche(a, text, color):
    plaster(a)
    pigment(a, 2)
    a.path("M20,48 Q20,12 60,12 L180,12 Q220,12 220,48 Q220,84 180,84 L60,84 Q20,84 20,48Z", fill="#ead9ae")
    a.path("M20,48 Q20,12 60,12 L180,12 Q220,12 220,48 Q220,84 180,84 L60,84 Q20,84 20,48Z", fill="none", stroke=color,
           stroke_width=5)
    a.close()
    kit.label(a, 120, 60, text, size=30, family="serif", fill=color, anchor="middle", font_weight="bold", letter_spacing="4",
              fit=kit.fitw(text, 30, 170, .7))
    bloom(a)


for _k, _t, _c, _d in (("mend", "MEND", SIN, "a sinopia-bordered cartouche lettered MEND (trowel lime in while the patch is wet)"),
                       ("look", "LOOK", kit.TEAL, "a cartouche lettered LOOK in the Age's gray-teal (lean in to the crack)"),
                       ("pass", "PASS", BLK, "a cartouche lettered PASS in vine black (leave the crack as it is)")):
    def _fn(a: Art, _t=_t, _c=_c):
        cartouche(a, _t, _c)
    _fn.__doc__ = f"A choice at a crack, painted on the plaster: {_d}."
    asset(G, f"fresco-prompt-{_k}", group="ui", title=f"Fresco walk: choice {_t}", w=240, h=96,
          row=kit.row(M, "Choices at a crack"))(_fn)
