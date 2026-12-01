"""Shared art: the title lettering and the loading screen's pieces, six chapter cards, the HUD in the myth
register (the readings balance, capped at 60 and never a number; the Toads and the lulls; the Book; the
verb prompt; the Ghost's sign caption; the Word as liturgy) and four ending lettering plates.

These belong to no mode, so they keep the game's own register rather than one of the six mode styles:
dressed limestone stelae with V-cut capitals, letters gilded where they are holy, and objects in sunk
relief (cut down into the face, unlike the frieze's raised carving), lit by the one amber votive. DESIGN.md
section 14: one verb prompt in the shrine's incised capitals, a carved caption at every chapter, the Ghost's
signs as lower-case captions under his hands, and the Book as the only place the balance can be read.
Section 12: there is no HUD meter and luminous green appears nowhere. Endings lead with their cost."""
import math

from artkit import Art, asset, f, sibling

kit = sibling(__file__, "_kit")
G = kit.G
INK, AMBER, GOLD = kit.INK, kit.AMBER, kit.GOLD
STELE, STELE2 = "#DCD3BF", "#C7BCA4"
CUT = "#8a7f69"           # the shadowed floor of a V-cut letter
CUT2 = "#574d3d"          # the same, for small letters, which need more contrast


def stele(a, color=STELE, tex=0.9, vig=0.35):
    kit.stone(a, color, tex=tex, freq=0.03)
    kit.mottle(a, 0, 0, a.w, a.h, kit.LIME3, 0.25, 0.008)
    if vig:
        a.vignette(vig, "#2a2418")


def tablet(a, x, y, w, h, color=STELE, rx=6, bevel=5, shadow=True):
    if shadow:
        a.rect(x + 6, y + 8, w, h, rx=rx, fill="#000", opacity=0.28)
    a.rect(x, y, w, h, rx=rx, fill=color, filter=kit.material(a, bevel=bevel, blur=3, tex=0.7, freq=0.04, flat=0.96))


def incised(a, x, y, s, size, anchor="start", gilt=False, fit=None, spacing=None, fill=None, weight="normal", **kw):
    """V-cut capitals: the letter sunk into the stone, its floor in shadow; gilt fills it with leaf."""
    small = size <= 30
    flt = kit.material(a, bevel=2.2 if size > 40 else 1.4, blur=0.9 if size > 40 else 0.5, incise=True, flat=0.9,
                       spec=(0.35 if small else 0.9) if gilt else 0, spec_exp=14)
    a.open("g", filter=flt)
    col = ("#9a7420" if small else GOLD) if gilt else (CUT2 if small else CUT)
    kit.label(a, x, y, s, size=size, family="serif", fill=fill or col, anchor=anchor, fit=fit,
              letter_spacing=spacing if spacing is not None else f(size * .12), font_weight=weight, **kw)
    a.close()


def sunk(a, flt=None):
    a.open("g", filter=flt or kit.material(a, bevel=3, blur=1.6, incise=True, flat=0.92))


# ---- title and loading -------------------------------------------------------------------------
@asset(G, "title-altrulan", group="title", title="Title lettering: Dr. Tox: Altrulan", w=1200, h=420,
       row=kit.row("loading", "Title lettering"))
def title_altrulan(a: Art):
    """The title cut into a dressed limestone stele: DR. TOX in V-cut capitals, and under it ALTRULAN in
    larger capitals gilded into the cut, between two incised rules; a small amber votive bead burns in a
    socket at the centre of the lower rule, and a line names the series and the episode."""
    stele(a, vig=0.45)
    a.circle(600, 300, 340, fill=a.radial([(0, kit.AMBER2, 0.22), (1, kit.AMBER2, 0)]))
    incised(a, 600, 120, "DR. TOX", 92, anchor="middle", spacing="18")
    a.line(170, 156, 1030, 156, stroke=CUT, stroke_width=3)
    incised(a, 600, 292, "ALTRULAN", 150, anchor="middle", gilt=True, spacing="16", fit=1000, weight="bold")
    for y in (322,):
        a.rect(170, y, 410, 4, fill=CUT)
        a.rect(620, y, 410, 4, fill=CUT)
    a.circle(600, 324, 16, fill="#5a4a34")
    a.circle(600, 324, 11, fill=AMBER)
    a.circle(597, 320, 4, fill=kit.AMBER2)
    incised(a, 600, 382, "EPISODE 4 OF 4  ·  THE EPIC OF ALTRULAN", 22, anchor="middle", spacing="6")


@asset(G, "title-episodes", group="title", title="Episode strip: Rise, Fall and Finale played, Altrulan open",
       w=1200, h=180, row=kit.row("loading", "Episode menu strip"))
def title_episodes(a: Art):
    """Four small stone tablets side by side: RISE, FALL and FINALE played, their letters plain cut with a
    small incised PLAYED; ALTRULAN open, its letters gilded and an amber votive glow on its face."""
    a.rect(0, 0, 1200, 180, fill="#2b261e")
    kit.mottle(a, 0, 0, 1200, 180, "#4a4234", 0.5, 0.02)
    for i, name in enumerate(("RISE", "FALL", "FINALE", "ALTRULAN")):
        x = 30 + i * 290
        open_ = i == 3
        tablet(a, x, 28, 270, 124, color=STELE if open_ else STELE2)
        if open_:
            a.rect(x, 28, 270, 124, rx=6, fill=a.radial([(0, kit.AMBER2, 0.4), (1, kit.AMBER2, 0)], cy=0.8))
        incised(a, x + 135, 70, f"EPISODE {i + 1}", 15, anchor="middle", spacing="4")
        incised(a, x + 135, 120, name, 36 if len(name) < 7 else 32, anchor="middle", gilt=open_, spacing="3", weight="bold")
        if not open_:
            incised(a, x + 135, 142, "PLAYED", 11, anchor="middle", spacing="3")


@asset(G, "loading-mountains", group="backdrops", title="Loading backdrop: the Glass Mountains at dawn, seventh year",
       w=1600, h=900, row=kit.row("loading", "Loading screen backdrop"))
def loading_mountains(a: Art):
    """The Glass Mountains at dawn in the seventh year of the Breath, painted as textured relief: three old
    towers on the dust plain with their faces furred in vines like cliffs, their broken crowns holding bell
    frames; between them the breathing city with pale fungus-light points; far right the shrine's glass
    drum with a faint gilded ring above it; the plain road coming in from the foreground. Warm dawn gold,
    lime and moss; nothing of the Age's gray-teal shows."""
    a.rect(0, 0, 1600, 900, fill=a.gradient([(0, "#cdbf9c"), (0.45, "#e9d8a8"), (0.62, "#efe1bb"), (1, "#a89c84")]))
    a.circle(1180, 520, 520, fill=a.radial([(0, "#fff2c8", 0.8), (0.5, kit.GOLD3, 0.25), (1, kit.GOLD3, 0)]))
    # far towers, faint
    a.open("g", opacity="0.45", filter=kit.material(a, bevel=2, blur=2, tex=0.6, freq=0.02, flat=0.97))
    for x, w, h in ((80, 120, 360), (1360, 140, 300), (1500, 90, 220)):
        a.rect(x, 640 - h, w, h, fill="#b8ad91")
    a.close()
    # the shrine drum far right
    a.open("g", filter=kit.material(a, bevel=3, blur=2, tex=0.5, freq=0.03, flat=0.95))
    a.rect(1190, 470, 220, 170, fill="#c9bfa6")
    a.ellipse(1300, 470, 110, 24, fill="#d9d0b8")
    a.close()
    kit.halo(a, 1300, 430, rings=(70, 96, 122), color=kit.GOLD3, sw=4, opacity="0.55")
    # the three Glass Mountains: a lit face and a shadowed flank, vines furring both like a cliff
    towers = ((330, 200, 560, 60), (600, 190, 660, 54), (860, 170, 500, 48))
    for k, (x, w, h, dep) in enumerate(towers):
        top = 660 - h
        brk = [(x, top + 40), (x + w * .2, top + 10), (x + w * .35, top + 36), (x + w * .55, top), (x + w * .7, top + 30),
               (x + w, top + 18)]
        side = kit.P([(x + w, 660), (x + w, top + 18), (x + w + dep, top + 34), (x + w + dep, 660)], True)
        face = kit.P([(x, 660)] + brk + [(x + w, 660)], True)
        a.path(side, fill="#8a876c", filter=kit.material(a, bevel=3, blur=3, tex=1.0, freq=0.03, flat=0.85))
        a.path(face, fill="#c4bfa3", filter=kit.material(a, bevel=6, blur=4, tex=1.2, freq=0.025, flat=0.97))
        for d_, x0, ww in ((face, x, w), (side, x + w, dep)):
            a.open("g", clip_path=a.clip(f'<path d="{d_}"/>'))
            kit.mottle(a, x0, top, ww, h, kit.VINE, 0.8, 0.016)
            kit.mottle(a, x0, top, ww, h, kit.MOSS, 0.6, 0.03)
            for j in range(1, 14):
                a.line(x0, top + j * h / 14, x0 + ww, top + j * h / 14, stroke="#efe9d4", stroke_width=1.3, opacity=0.3)
            a.close()
        for j in range(7):                                 # vine ropes hanging down the face
            vx = x + 14 + j * (w - 28) / 6
            sw = a.rng.uniform(5, 9)
            a.path(f"M{vx},{top + 36} C{vx + 16},{top + h * .3} {vx - 16},{top + h * .62} {vx + 4},{660}", fill="none",
                   stroke="#4c5630", stroke_width=sw, opacity=0.85)
        bx = x + w * .55                                   # the bell frame in the broken crown
        a.path(f"M{bx - 36},{top + 30} L{bx - 30},{top - 26} L{bx + 30},{top - 26} L{bx + 36},{top + 30}", fill="none",
               stroke="#5a4628", stroke_width=6)
        a.path(kit.bell_d(bx, top - 4, 15), fill=kit.BRONZE, stroke="#5a4628", stroke_width=2)
    # breathing vine bridges, swollen, slung across the gaps between towers
    for x1, x2, y, sag in ((530, 600, 360, 40), (790, 860, 430, 30), (530, 600, 520, 50), (790, 860, 560, 34)):
        a.path(f"M{x1},{y} Q{(x1 + x2) / 2},{y + sag} {x2},{y}", fill="none", stroke="#4c5630", stroke_width=16)
        a.path(f"M{x1},{y - 3} Q{(x1 + x2) / 2},{y + sag - 3} {x2},{y - 3}", fill="none", stroke=kit.MOSS, stroke_width=5,
               opacity=0.7)
    # city at the foot, fungus points
    a.open("g", filter=kit.material(a, bevel=3, blur=2, tex=0.8, freq=0.04, flat=0.95))
    x = 160
    while x < 1420:
        w_, h = a.rng.uniform(34, 80), a.rng.uniform(26, 96)
        a.rect(x, 660 - h, w_, h, fill=a.rng.choice(("#a99e83", "#b8ad91", "#9d9478")))
        a.path(f"M{x - 4},{660 - h + 4} Q{x + w_ / 2},{660 - h - w_ * .45} {x + w_ + 4},{660 - h + 4}Z", fill=kit.MOSS)
        x += w_ + a.rng.uniform(2, 14)
    a.close()
    for k in range(40):
        x, y = a.rng.uniform(180, 1380), a.rng.uniform(590, 650)
        a.circle(x, y, a.rng.uniform(2, 4), fill=kit.FUNGUS, opacity=0.9)
    # the plain and the road
    a.rect(0, 660, 1600, 240, fill=a.gradient([(0, "#cbbd98"), (1, "#8d8169")]))
    kit.mottle(a, 0, 660, 1600, 240, "#7a6e58", 0.5, 0.01)
    a.path("M700,900 L780,660 L820,660 L980,900Z", fill="#ddd0ae", opacity=0.55)
    for k in range(7):                                     # old floodlight masts become trellises
        x = 120 + k * 210
        if 560 < x < 1000:
            continue
        a.line(x, 760, x, 640, stroke="#5f6b3a", stroke_width=5)
        a.path(f"M{x},{650} q-18,30 0,60 q18,30 0,60", fill="none", stroke=kit.VINE, stroke_width=4)
    kit.grain(a, 0.22, 0.9)
    a.vignette(0.4, "#2a2418")


def breath_strip(a, amp_fn, gilt, bead_x, title):
    a.rect(0, 0, 1200, 140, fill=STELE2, filter=kit.material(a, bevel=4, blur=3, tex=0.8, freq=0.04, flat=0.95))
    kit.mottle(a, 0, 0, 1200, 140, kit.LIME3, 0.3, 0.02)
    a.rect(0, 0, 1200, 8, fill=kit.LIME3, opacity=0.6)
    a.rect(0, 132, 1200, 8, fill=kit.LIME3, opacity=0.6)
    pts = []
    for i in range(0, 241):
        x = 120 + i * 4.5
        pts.append((x, 78 - amp_fn(i / 240) * math.sin(i / 240 * 2 * math.pi * 6)))
    flt = kit.material(a, bevel=2.4, blur=1.2, incise=True, flat=0.9, spec=0.9 if gilt else 0)
    a.open("g", filter=flt)
    a.path(kit.P(pts), fill="none", stroke=GOLD if gilt else CUT2, stroke_width=9, stroke_linecap="round",
           stroke_linejoin="round")
    a.close()
    incised(a, 22, 84, title, 17, spacing="2", fit=90)
    a.circle(bead_x, 78 - amp_fn((bead_x - 120) / 1080) * math.sin((bead_x - 120) / 1080 * 2 * math.pi * 6), 9,
             fill=AMBER, stroke="#6b5530", stroke_width=2)


@asset(G, "loading-breath-still", group="ui", title="Loading line: the breath stilled", w=1200, h=140,
       row=kit.row("loading", "Animated element: the breath line, first state"))
def breath_still(a: Art):
    """The trilogy's monitor line become scripture: a long line cut into a limestone strip, level and still
    but for one last slow rise at its start, an amber bead at the left; "his heart was stilled, and the
    Breath came down". The line the loading screen starts on."""
    breath_strip(a, lambda t: 26 * max(0.0, 1 - t * 7), False, 128, "THE BREATH")


@asset(G, "loading-breath-rising", group="ui", title="Loading line: the breath rising", w=1200, h=140,
       row=kit.row("loading", "Animated element: the breath line, second state"))
def breath_rising(a: Art):
    """The same strip with the cut line swelling into slow even waves from the left, the city breathing
    again, the amber bead half way along."""
    breath_strip(a, lambda t: 30 * min(1.0, t * 1.6) * (1 - max(0.0, t - .62) * 2.4), False, 600, "THE BREATH")


@asset(G, "loading-breath-even", group="ui", title="Loading line: the breath even, gilded", w=1200, h=140,
       row=kit.row("loading", "Animated element: the breath line, last state"))
def breath_even(a: Art):
    """The strip as the bar fills: one slow even wave the whole length, its cut gilded, the amber bead at
    the right end: the breath steady, as a true peal makes it. Never green."""
    breath_strip(a, lambda t: 28, True, 1076, "THE BREATH")


# ---- chapter cards -----------------------------------------------------------------------------
def emblem(a, i, cx, cy):
    """One object per chapter, in sunk relief inside a round-headed niche."""
    D = "#7b705a"           # the cut floor
    if i == 0:      # the bench as altar with the amber lamp kept lit; the tall tank of clear water
        a.circle(cx - 90, cy - 40, 200, fill=a.radial([(0, kit.AMBER2, 0.55), (0.5, AMBER, 0.2), (1, AMBER, 0)]))
        sunk(a)
        a.rect(cx - 220, cy + 60, 260, 26, fill=D)
        a.rect(cx - 205, cy + 86, 18, 100, fill=D)
        a.rect(cx + 7, cy + 86, 18, 100, fill=D)
        a.path(f"M{cx - 150},{cy + 60} L{cx - 140},{cy - 20} L{cx - 40},{cy - 20} L{cx - 30},{cy + 60}Z", fill="#8d826b")
        a.path(f"M{cx - 140},{cy - 60} L{cx - 40},{cy - 60} L{cx - 64},{cy - 100} L{cx - 116},{cy - 100}Z", fill=D)
        a.rect(cx + 80, cy - 170, 120, 356, rx=10, fill="#8d826b")
        for k in range(5):
            y = cy - 120 + k * 60
            a.path(f"M{cx + 92},{y} q27,-10 54,0 t48,0", fill="none", stroke="#c9bfa6", stroke_width=4)
        a.close()
        a.ellipse(cx - 90, cy - 56, 26, 10, fill=AMBER)
        a.circle(cx - 90, cy - 50, 9, fill=kit.AMBER2)
    elif i == 1:    # a bell frame with four bells in a broken crown
        sunk(a)
        a.path(f"M{cx - 210},{cy + 180} L{cx - 200},{cy - 120} L{cx - 150},{cy - 170} L{cx - 60},{cy - 140} "
               f"L{cx + 40},{cy - 190} L{cx + 130},{cy - 150} L{cx + 210},{cy - 160} L{cx + 210},{cy + 180}", fill="none",
               stroke=D, stroke_width=14)
        a.rect(cx - 180, cy - 90, 360, 16, fill=D)
        for k in range(4):
            bx = cx - 135 + k * 90
            a.line(bx, cy - 74, bx, cy - 50, stroke=D, stroke_width=8)
            a.path(kit.bell_d(bx, cy, 40 - k * 3), fill="#8d826b")
        a.close()
        for k in range(4):
            a.circle(cx - 135 + k * 90, cy + 30, 5, fill=kit.GOLD)
    elif i == 2:    # a tower wrapped in vines, breathing: arcs either side
        sunk(a)
        a.rect(cx - 70, cy - 190, 140, 380, fill="#8d826b")
        for k in range(4):
            y = cy - 150 + k * 90
            a.path(f"M{cx - 70},{y} C{cx - 20},{y + 40} {cx + 20},{y - 10} {cx + 70},{y + 30}", fill="none", stroke=D,
                   stroke_width=12)
        for s in (-1, 1):
            for r in (110, 150, 190):
                a.path(f"M{cx + s * r},{cy - r * .7} Q{cx + s * (r + 40)},{cy} {cx + s * r},{cy + r * .7}", fill="none",
                       stroke=D, stroke_width=6)
        a.close()
        for k in range(14):
            a.circle(cx + a.rng.uniform(-60, 60), cy + a.rng.uniform(-170, 170), 4, fill=kit.FUNGUS)
    elif i == 3:    # a ladder of roots up a glass face to a crown with its bell frame
        sunk(a)
        a.path(f"M{cx - 160},{cy + 190} L{cx - 120},{cy - 160} L{cx + 120},{cy - 180} L{cx + 160},{cy + 190}Z", fill="#8d826b")
        for s in (-1, 1):
            a.path(f"M{cx + s * 30},{cy + 190} C{cx + s * 60},{cy + 60} {cx + s * 10},{cy - 60} {cx + s * 34},{cy - 170}",
                   fill="none", stroke=D, stroke_width=12)
        for k in range(8):
            y = cy + 160 - k * 42
            a.line(cx - 36, y, cx + 38, y - 6, stroke=D, stroke_width=8)
        a.path(f"M{cx - 60},{cy - 172} L{cx - 50},{cy - 230} L{cx + 50},{cy - 236} L{cx + 60},{cy - 180}", fill="none",
               stroke=D, stroke_width=10)
        a.close()
        a.path(kit.bell_d(cx, cy - 200, 18), fill=kit.GOLD)
    elif i == 4:    # the halos over an old door, a small plain plate under garlands
        sunk(a)
        a.rect(cx - 110, cy - 20, 220, 210, fill="#8d826b")
        a.rect(cx - 100, cy - 10, 96, 200, fill=D)
        a.rect(cx + 4, cy - 10, 96, 200, fill=D)
        a.rect(cx - 34, cy + 110, 68, 30, fill="#8d826b")
        for k in range(9):
            t = k / 8
            a.circle(cx - 110 + t * 220, cy + 96 + 20 * math.sin(t * math.pi), 13, fill="#8d826b")
        a.close()
        kit.halo(a, cx, cy - 100, rings=(46, 72, 98), color=kit.GOLD, sw=9, rays=16)
    else:           # the basin on the altar, the Scales level, a shaft of light from the cap
        a.path(f"M{cx - 60},{cy - 230} L{cx + 60},{cy - 230} L{cx + 150},{cy + 190} L{cx - 150},{cy + 190}Z",
               fill=a.gradient([(0, "#fff6dc"), (1, "#fff6dc")]), opacity=0.35)
        sunk(a)
        a.rect(cx - 200, cy + 110, 400, 70, fill=D)
        a.path(f"M{cx - 110},{cy + 110} Q{cx},{cy + 170} {cx + 110},{cy + 110}Z", fill="#8d826b")
        a.rect(cx - 6, cy - 120, 12, 200, fill=D)
        a.rect(cx - 150, cy - 128, 300, 12, fill=D)
        for x in (cx - 140, cx + 140):
            a.line(x, cy - 116, x - 30, cy - 50, stroke=D, stroke_width=4)
            a.line(x, cy - 116, x + 30, cy - 50, stroke=D, stroke_width=4)
            a.path(f"M{x - 46},{cy - 50} Q{x},{cy - 20} {x + 46},{cy - 50}Z", fill=D)
        a.close()
        a.ellipse(cx, cy + 114, 90, 10, fill=AMBER, opacity=0.9)


def chapter(i):
    name, cid, place = kit.CHAPTERS[i]

    def draw(a: Art):
        stele(a, vig=0.5)
        nx, ny, nw, nh = 700, 90, 480, 560        # the niche
        a.path(f"M{nx},{ny + nh} L{nx},{ny + 200} A{nw / 2},{nw / 2 - 40} 0 0 1 {nx + nw},{ny + 200} L{nx + nw},{ny + nh}Z",
               fill="#cfc4ad", filter=kit.material(a, bevel=7, blur=4, incise=True, tex=0.6, freq=0.04, flat=0.9))
        emblem(a, i, nx + nw / 2, ny + 330)
        tablet(a, 70, 80, 560, 70, color=STELE)
        incised(a, 350, 126, kit.CAPTION, 22, anchor="middle", spacing="3", fit=kit.fitw(kit.CAPTION, 22, 520, .78))
        incised(a, 72, 440, f"CHAPTER {kit.ROMAN[i]}", 34, gilt=True, spacing="8", weight="bold")
        nm = name.upper()
        sz = 84 if len(nm) <= 10 else 60
        incised(a, 68, 536, nm, sz, spacing="3", weight="bold", fit=kit.fitw(nm, sz, 600, .74))
        if place != nm:
            incised(a, 72, 592, place, 22, spacing="4", fit=kit.fitw(place, 22, 590, .8))
        a.rect(72, 628, 560, 3, fill=CUT)
    draw.__doc__ = (f"Chapter card {i + 1}, {name}: a dressed limestone stele with a carved caption, THE SEVENTH YEAR OF "
                    f"THE BREATH, the chapter's number gilded and its name in V-cut capitals over the place, and in a "
                    f"round-headed niche one object cut in sunk relief: "
                    + ("the bench as altar with the amber lamp kept lit, and the tall tank of clear water." if i == 0 else
                       "four bells hung in a frame in a tower's broken crown." if i == 1 else
                       "a tower wrapped in vines, the breath's arcs either side, fungus-light points." if i == 2 else
                       "a ladder of roots up a glass face to a crown with a bell." if i == 3 else
                       "Aleglethan's gilded halos over an old double door, a small plain plate under a garland." if i == 4 else
                       "the basin on the altar with its amber, the Scales level above, a shaft of light from the cap."))
    asset(G, f"chapter-{i + 1}", group="chapters", title=f"Chapter {kit.ROMAN[i]}: {name}", w=1280, h=720,
          row=kit.row("shared", f"Chapter card ({cid})"))(draw)


for _i in range(6):
    chapter(_i)


# ---- HUD ---------------------------------------------------------------------------------------
@asset(G, "hud-prompt", group="ui", title="Verb prompt tablet (blank)", w=360, h=96, row=kit.row("shared", "HUD: the verb prompt"))
def hud_prompt(a: Art):
    """A small dressed stone tablet with a bevelled edge and an incised border, blank: the one verb prompt
    of the 3D layer is laid over it in incised capitals."""
    tablet(a, 6, 6, 344, 80)
    a.rect(20, 18, 316, 56, rx=3, fill="none", stroke=CUT, stroke_width=2, opacity=0.7)


@asset(G, "hud-caption", group="ui", title="Carved caption bar (blank)", w=640, h=96, row=kit.row("shared", "HUD: captions"))
def hud_caption(a: Art):
    """A long limestone caption bar with rounded ends and an incised rule, blank, for carved captions."""
    tablet(a, 6, 8, 624, 78, rx=36)
    a.line(50, 74, 590, 74, stroke=CUT, stroke_width=2)


@asset(G, "hud-caption-year", group="ui", title="Caption: The seventh year of the Breath", w=640, h=96,
       row=kit.row("shared", "HUD: captions"))
def hud_caption_year(a: Art):
    """The carved caption every chapter opens on: THE SEVENTH YEAR OF THE BREATH cut into a limestone bar."""
    tablet(a, 6, 8, 624, 78, rx=36)
    incised(a, 318, 58, kit.CAPTION, 24, anchor="middle", spacing="3", fit=540)


@asset(G, "hud-sign", group="ui", title="The Ghost's sign caption (blank, under his hands)", w=560, h=96,
       row=kit.row("shared", "HUD: the Ghost's signs"))
def hud_sign(a: Art):
    """The strip a sign is captioned on: a band of still water seen side-on, two small open hands cut in
    sunk relief at its left, and a blank pale field for the sign in lower case."""
    a.rect(4, 10, 552, 76, rx=8, fill="#d8e3e2", filter=kit.material(a, bevel=3, blur=2, tex=0.4, freq=0.03, flat=0.97))
    for k in range(4):
        a.path(f"M{20 + k * 6},{30 + k * 14} q20,-6 40,0 t40,0 t40,0", fill="none", stroke="#a9bfbd", stroke_width=2)
    sunk(a)
    a.path(kit.hand_d(54, 80, 0.62), fill="#8fa6a3")
    a.path(kit.hand_d(96, 80, 0.62, flip=True), fill="#8fa6a3")
    a.close()
    a.rect(140, 22, 400, 52, rx=4, fill="#eef2ef", opacity=0.8)


@asset(G, "hud-readings", group="ui", title="Readings: hers full, his groove to level (no number)", w=480, h=72,
       row=kit.row("shared", "HUD: the readings balance"))
def hud_readings(a: Art):
    """Two grooves cut side by side in a limestone bar, for the pause menu's Book: the upper is hers, gilded
    its whole length; the lower is the Ghost's reading, empty, ending flush with hers at a stop (60, level
    with her memory and never past it), with one small notch two thirds along (40, where the Book offers a
    second column). No numbers. Fill the lower groove with hud-readings-fill cropped to balance / 60."""
    tablet(a, 4, 4, 472, 64, rx=8, shadow=False)
    flt = kit.material(a, bevel=2.5, blur=1.2, incise=True, flat=0.9, spec=0.8)
    a.open("g", filter=flt)
    a.rect(28, 18, 424, 12, rx=6, fill=GOLD)
    a.rect(28, 42, 424, 12, rx=6, fill="#9e937c")
    a.close()
    a.rect(452, 12, 6, 48, fill=CUT)
    a.path("M311,40 l-5,-8 l10,0Z", fill=CUT)
    a.path("M311,56 l-5,8 l10,0Z", fill=CUT)


@asset(G, "hud-readings-fill", group="ui", title="Readings: the Ghost's reading (groove fill)", w=424, h=12,
       row=kit.row("shared", "HUD: the readings balance"))
def hud_readings_fill(a: Art):
    """The lower groove's fill: still pale water with a light ripple along it, to lay into hud-readings at
    (28, 42) and crop from the left to balance / 60 of its width."""
    a.rect(0, 0, 424, 12, rx=6, fill="#cfe0de")
    for k in range(10):
        a.path(f"M{k * 44},6 q11,-3 22,0 t22,0", fill="none", stroke="#9fb9b6", stroke_width=1.5)
    a.rect(0, 0, 424, 4, rx=2, fill="#f2f7f6", opacity=0.6)
    a.rect(0, 9, 424, 3, fill="#7d9996", opacity=0.4)


def book(a, cols, ruled=False, closed=False):
    a.rect(0, 0, a.w, a.h, fill="#2b261e")
    kit.mottle(a, 0, 0, a.w, a.h, "#4a4234", 0.5, 0.02)
    if closed:
        a.rect(60, 30, 240, 180, rx=8, fill="#6b4a2c", filter=kit.material(a, bevel=6, blur=4, tex=0.8, freq=0.05, flat=0.95))
        a.rect(84, 52, 192, 136, rx=4, fill="none", stroke="#a07a3c", stroke_width=3)
        kit.halo(a, 180, 120, rings=(16, 26, 36), color=kit.BRONZE3, sw=3)
        a.rect(60, 30, 18, 180, fill="#4e3520")
        return
    a.path("M20,40 Q100,24 178,40 L178,214 Q100,198 20,214Z", fill="#efe6cf",
           filter=kit.material(a, bevel=3, blur=3, tex=0.3, freq=0.06, flat=0.97))
    a.path("M182,40 Q260,24 340,40 L340,214 Q260,198 182,214Z", fill="#efe6cf",
           filter=kit.material(a, bevel=3, blur=3, tex=0.3, freq=0.06, flat=0.97))
    a.rect(176, 36, 8, 182, fill="#8d7a5c")

    def lines(x0, x1, color, n=11, jag=False):
        for k in range(n):
            y = 60 + k * 13.5
            ww = (x1 - x0) * (0.6 + 0.4 * a.rng.random())
            if jag:
                pts = [(x0 + t * ww / 10, y + a.rng.uniform(-1.4, 1.4)) for t in range(11)]
                a.path(kit.P(pts), fill="none", stroke=color, stroke_width=2.2, stroke_linecap="round")
            else:
                a.line(x0, y, x0 + ww, y, stroke=color, stroke_width=2.6, stroke_linecap="round", stroke_dasharray="9 3 4 3")
    lines(34, 168, "#5a4a34")                          # the shrine's hand, left page
    if cols == 1:
        lines(196, 330, "#5a4a34")
        if ruled:
            a.line(262, 50, 262, 204, stroke="#b9a88a", stroke_width=1.2, opacity=0.8)
    else:
        lines(196, 256, "#5a4a34", jag=False)
        a.line(262, 50, 262, 204, stroke="#a08c6c", stroke_width=1.4)
        lines(270, 332, "#3f5e7a", jag=True)              # her own hand, right column


@asset(G, "hud-book-closed", group="ui", title="The Book, closed", w=360, h=240, row=kit.row("shared", "HUD: the Book"))
def hud_book_closed(a: Art):
    """The keeper's Book closed: a leather-covered board with a bronze border and a small halo boss."""
    book(a, 1, closed=True)


@asset(G, "hud-book-open", group="ui", title="The Book, open: scripture (balance under 40)", w=360, h=240,
       row=kit.row("shared", "HUD: the Book"))
def hud_book_open(a: Art):
    """The Book open in the pause menu: both pages in the shrine's even hand, one column; the balance under
    40 shows as nothing at all."""
    book(a, 1)


@asset(G, "hud-book-ruled", group="ui", title="The Book, open: a second column faintly ruled (balance 40 or more)",
       w=360, h=240, row=kit.row("shared", "HUD: the Book"))
def hud_book_ruled(a: Art):
    """The Book open with its right-hand page faintly ruled down the middle for a second column, the only
    sign that the Ghost's reading has reached 40: never a number."""
    book(a, 1, ruled=True)


@asset(G, "hud-book-both", group="ui", title="The Book, open: two columns written", w=360, h=240,
       row=kit.row("shared", "HUD: the Book"))
def hud_book_both(a: Art):
    """The Book written both ways: the shrine's hand on the left page and the left column, and on the right
    column, in a darker blue-black, the keeper's own uneven hand."""
    book(a, 2)


def icon_ground(a, dark=False):
    a.rect(4, 4, 88, 88, rx=10, fill="#3a3329" if dark else STELE,
           filter=kit.material(a, bevel=3, blur=2, tex=0.6, freq=0.06, flat=0.95))


def toad_jar(a, sealed=False, empty=False, broken=False, last=False):
    icon_ground(a, dark=True)
    body = kit.jar_d(48, 84, 50, 62)
    a.path(body, fill="#6b3b22" if empty else ("#c4831f" if not last else "#9c6418"),
           filter=kit.material(a, bevel=4, blur=2.5, tex=0.3, freq=0.08, flat=0.9, spec=0 if empty else 0.55, spec_exp=30))
    if empty:
        a.ellipse(48, 24, 11, 4, fill="#1f150e")
    if sealed or broken:
        a.line(26, 44, 70, 44, stroke="#5a4636", stroke_width=3)
        a.line(26, 50, 70, 50, stroke="#5a4636", stroke_width=3)
        if broken:
            a.path("M37,22 L47,14 L45,24Z", fill="#a99e8a")
            a.path("M50,13 L60,22 L50,26Z", fill="#a99e8a")
        else:
            a.circle(48, 21, 11, fill="#a99e8a", stroke="#5a4636", stroke_width=2)
            a.circle(48, 21, 5, fill="none", stroke="#5a4636", stroke_width=1.5)


@asset(G, "hud-toad-open", group="ui", title="The store: an open Toad (with lulls in it)", w=96, h=96,
       row=kit.row("shared", "HUD: the Toads and lulls"))
def hud_toad_open(a: Art):
    """One of the open Toads: an amber-glazed jar with a short neck, its glaze catching the light."""
    toad_jar(a)


@asset(G, "hud-toad-empty", group="ui", title="The store: an open Toad, empty", w=96, h=96,
       row=kit.row("shared", "HUD: the Toads and lulls"))
def hud_toad_empty(a: Art):
    """An open Toad poured out: the same jar unglazed dark clay, its mouth black."""
    toad_jar(a, empty=True)


@asset(G, "hud-toad-last", group="ui", title="The store: the Last Toad, sealed", w=96, h=96,
       row=kit.row("shared", "HUD: the Toads and lulls"))
def hud_toad_last(a: Art):
    """The Last Toad: a darker amber jar bound with cord and stopped with a clay disc pressed with a toad."""
    toad_jar(a, sealed=True, last=True)


@asset(G, "hud-toad-last-broken", group="ui", title="The store: the Last Toad, its seal broken", w=96, h=96,
       row=kit.row("shared", "HUD: the Toads and lulls"))
def hud_toad_last_broken(a: Art):
    """The Last Toad with its clay seal broken in two pieces above the cord: there will never be more."""
    toad_jar(a, broken=True, last=True)


@asset(G, "hud-lull", group="ui", title="One lull (a bead of amber in a socket)", w=48, h=48,
       row=kit.row("shared", "HUD: the Toads and lulls"))
def hud_lull(a: Art):
    """One lull, the invented unit, as a counter: a small bead of amber glaze sitting in a socket cut in stone."""
    a.circle(24, 24, 20, fill=STELE2, filter=kit.material(a, bevel=3, blur=2, incise=True, flat=0.9))
    a.circle(24, 24, 13, fill=AMBER, filter=kit.material(a, bevel=4, blur=2, flat=0.92, spec=1.2, spec_exp=26))


@asset(G, "hud-lull-spent", group="ui", title="One lull spent (an empty socket)", w=48, h=48,
       row=kit.row("shared", "HUD: the Toads and lulls"))
def hud_lull_spent(a: Art):
    """A spent lull: the stone socket empty, a faint amber stain in its floor."""
    a.circle(24, 24, 20, fill=STELE2, filter=kit.material(a, bevel=3, blur=2, incise=True, flat=0.9))
    a.circle(24, 24, 12, fill="#a8946c", opacity=0.6)
    a.circle(24, 24, 13, fill="none", stroke=CUT, stroke_width=1.2)


@asset(G, "hud-store", group="ui", title="The store's shelf: four places and the Last Toad's stand", w=600, h=150,
       row=kit.row("shared", "HUD: the Toads and lulls"))
def hud_store(a: Art):
    """The shelf of the Toads as the menu shows it: a stone shelf with four shallow places cut for the open
    Toads and, set apart on the right, a small stand for the Last Toad. Lay hud-toad-* icons on the places
    and hud-lull beads along the incised groove under them."""
    a.rect(0, 0, 600, 150, fill="#2b261e")
    kit.mottle(a, 0, 0, 600, 150, "#4a4234", 0.5, 0.02)
    tablet(a, 10, 96, 420, 30, color=STELE2, rx=3)
    for k in range(4):
        a.ellipse(62 + k * 104, 104, 40, 8, fill="#8d826b", filter=kit.material(a, bevel=2, blur=1, incise=True))
    tablet(a, 470, 90, 110, 22, color=STELE2, rx=3)
    tablet(a, 500, 112, 50, 30, color=STELE2, rx=2)
    a.rect(20, 136, 400, 6, rx=3, fill=CUT, opacity=0.8)


def word_tablet(a, text, rings=False):
    tablet(a, 6, 8, 228, 80)
    if rings:
        for k in range(3):
            a.circle(78 + k * 42, 48, 14, fill="none", stroke=GOLD, stroke_width=5,
                     filter=kit.material(a, bevel=2, blur=1, incise=True, spec=0.8))
        return
    incised(a, 120, 62, text, 38, anchor="middle", gilt=True, spacing="6", weight="bold", fit=kit.fitw(text, 38, 190, .8))


@asset(G, "hud-word-hope", group="ui", title="The shrine's greeting: HOPE", w=240, h=96, row=kit.row("shared", "HUD: the Word as liturgy"))
def hud_word_hope(a: Art):
    """The shrine's greeting when Aleglethan's verse is that he said Hope: HOPE gilded into a small tablet."""
    word_tablet(a, "HOPE")


@asset(G, "hud-word-breath", group="ui", title="The shrine's greeting: BREATH", w=240, h=96,
       row=kit.row("shared", "HUD: the Word as liturgy"))
def hud_word_breath(a: Art):
    """The shrine's greeting when his verse is that he kept silence: BREATH gilded into a small tablet."""
    word_tablet(a, "BREATH")


@asset(G, "hud-word-name", group="ui", title="The Name: three empty rings, never said", w=240, h=96,
       row=kit.row("shared", "HUD: the Word as liturgy"))
def hud_word_name(a: Art):
    """The Name as scripture writes it when a hero said it at the Door: three empty gilded rings cut in a
    tablet, a holy word of three sounds, never written out and never said."""
    word_tablet(a, "", rings=True)


@asset(G, "hud-footprints", group="ui", title="The Ghost's wet footprints", w=96, h=96, row=kit.row("shared", "HUD: the Ghost"))
def hud_footprints(a: Art):
    """All that shows of the Ghost on the move: four wet footprints going up and to the right on dry stone,
    dark with water, a bead of light in each."""
    icon_ground(a)
    for k, (x, y) in enumerate(((26, 76), (42, 62), (52, 46), (68, 32))):
        rot = -30 + (k % 2) * 12
        a.ellipse(x, y, 7, 11, fill="#6f8c8a", opacity=0.75, transform=f"rotate({rot} {x} {y})")
        a.circle(x - 2, y - 3, 2, fill="#e9f1f0", opacity=0.8)


# ---- ending lettering plates -------------------------------------------------------------------
ENDINGS = (
    ("the-stamp", "The Stamp",
     "Truth; the peace cracks. A name the plinth-born know in their mouths now sits under the scripture.",
     (("THE KEEPER", "said three letters, and stays at the door"), ("THE GHOST", "beside her, unseen, at the door"),
      ("THE CROWD", "as many went home unsettled as heard it")),
     "the truth is stamped on the equipment, and no one inside the program reads it"),
    ("the-last-toad", "The Last Toad",
     "Every pilgrim this year ascended; no pilgrim ascends again.",
     (("THE KEEPER", "meets next year's pilgrims at an empty shelf"), ("THE GHOST", "beside her, unseen, at Snakehead"),
      ("THE STORE", "spent; the Last Toad's seal broken")),
     "he is the only person who can make more of it"),
    ("two-readings", "Two Readings",
     "The keeper carries both alone; she can say neither to anyone without the other.",
     (("THE KEEPER", "two columns in one book, and nobody to read the second"),
      ("THE GHOST", "his hands go still in the water, resting"), ("THE BOOK", "neither column a lie; neither corrects the other")),
     ""),
    ("scripture-kept", "Scripture Kept",
     "Peace; the Age only as myth. The names under the plaster stay under it.",
     (("THE KEEPER", "sits on the stair below the cap with the crowd"), ("THE GHOST", "beside her, unseen, on the stair"),
      ("THE PLASTER", "smooth where she mended it")),
     "they aren't lying, they genuinely remember it that way now"),
)


def ending_image(a, slug):
    """The ending's last image, small and still, in a niche on the left. Nobody is shown."""
    clip = a.clip('<rect x="40" y="40" width="520" height="595" rx="6"/>')
    a.open("g", clip_path=clip)
    if slug == "the-stamp":             # grey daylight: the plate bare, wax on its letters, the stair emptying
        a.rect(40, 40, 520, 595, fill="#a7a9a2")
        kit.mottle(a, 40, 40, 520, 595, "#8a8d86", 0.6, 0.012)
        a.rect(120, 110, 360, 330, fill="#7d827f", filter=kit.material(a, bevel=5, blur=3, tex=0.6, freq=0.05, flat=0.95))
        a.line(300, 110, 300, 440, stroke="#5b605d", stroke_width=4)
        a.rect(220, 300, 160, 60, rx=3, fill="#b9a26a", filter=kit.material(a, bevel=3, blur=1.5, flat=0.95, spec=0.6))
        a.open("g", filter=kit.material(a, bevel=2.4, blur=1, flat=0.95))
        kit.label(a, 300, 347, "RCC", size=46, family="sans-serif", fill="#b9a26a", anchor="middle", font_weight="bold",
                  letter_spacing="6")
        a.close()
        for k in range(5):
            x = 236 + k * 30 + a.rng.uniform(-6, 6)
            a.path(f"M{x},{312 + a.rng.uniform(0, 8)} q6,10 2,{30 + a.rng.uniform(0, 8)}", fill="none", stroke=kit.HEEL,
                   stroke_width=3, opacity=0.35, stroke_linecap="round")
        for k in range(6):                         # the stair going down, empty
            a.rect(40, 470 + k * 28, 520, 28, fill="#9c9e97" if k % 2 else "#b3b5ae")
        a.path("M140,470 q20,-12 40,0 q20,12 40,0", fill="none", stroke="#6f7a4a", stroke_width=6)
    elif slug == "the-last-toad":       # the amber lamp alone; the broken seal; the empty shelf
        a.rect(40, 40, 520, 595, fill="#120d08")
        a.circle(300, 250, 300, fill=a.radial([(0, kit.AMBER2, 0.7), (0.4, AMBER, 0.25), (1, AMBER, 0)]))
        a.path("M240,170 L360,170 L336,120 L264,120Z", fill="#3a2c1c")
        a.line(300, 120, 300, 40, stroke="#3a2c1c", stroke_width=5)
        a.ellipse(300, 172, 60, 10, fill=kit.AMBER2)
        a.rect(80, 430, 440, 22, fill="#4a3826", filter=kit.material(a, bevel=3, blur=2, tex=0.7, freq=0.05, flat=0.92))
        for k in range(4):
            a.ellipse(140 + k * 106, 432, 34, 6, fill="#2a1e12")
        for k, (x, r) in enumerate(((250, -18), (344, 22))):
            a.open("g", transform=f"rotate({r} {x} 520)")
            a.path(f"M{x - 34},520 A34,34 0 0 1 {x + 34},520 L{x + 10},{512} L{x - 4},{524}Z", fill="#a99e8a",
                   filter=kit.material(a, bevel=3, blur=1.5, tex=0.5, freq=0.08, flat=0.9))
            a.close()
        kit.toad_stamp(a, 300, 506, 26, color="#5a4636", sw=1.6)
    elif slug == "two-readings":        # the open Book, two columns, one lamp, the tank's water still
        a.rect(40, 40, 520, 595, fill="#0e1517")
        a.rect(330, 40, 230, 595, fill=a.gradient([(0, "#bcd8db"), (1, "#6f9296")]), opacity=0.55)
        for k in range(8):
            a.line(340, 90 + k * 64, 550, 90 + k * 64, stroke="#e2f0f1", stroke_width=1.5, opacity=0.3)
        a.circle(150, 250, 170, fill=a.radial([(0, kit.AMBER2, 0.5), (1, AMBER, 0)]))
        a.rect(140, 200, 20, 40, fill="#3a2c1c")
        a.ellipse(150, 196, 12, 18, fill=kit.AMBER2)
        a.path("M80,420 Q190,396 300,420 L300,560 Q190,540 80,560Z", fill="#e8dfc8")
        a.path("M304,420 Q414,396 520,420 L520,560 Q414,540 304,560Z", fill="#e8dfc8")
        for k in range(8):
            y = 440 + k * 14
            a.line(96, y, 280, y, stroke="#5a4a34", stroke_width=2.4, stroke_dasharray="10 3 5 3")
            a.line(320, y, 400, y, stroke="#5a4a34", stroke_width=2.4, stroke_dasharray="10 3 5 3")
            pts = [(420 + t * 9, y + a.rng.uniform(-1.3, 1.3)) for t in range(11)]
            a.path(kit.P(pts), fill="none", stroke="#3f5e7a", stroke_width=2.2)
        a.line(410, 430, 410, 556, stroke="#a08c6c", stroke_width=1.4)
    else:                               # the cap from above: still even light, the pilgrims small in it, the city round
        a.rect(40, 40, 520, 595, fill="#6d7148")
        kit.mottle(a, 40, 40, 520, 595, kit.VINE, 0.7, 0.02)
        for r, c in ((250, "#cfc4ae"), (200, "#e3dac5"), (150, "#efe8d6")):
            a.circle(300, 330, r, fill=c, filter=kit.material(a, bevel=4, blur=3, tex=0.4, freq=0.04, flat=0.97))
        a.circle(300, 330, 140, fill="#fffaf0", opacity=0.75)
        for k in range(8):
            t = 2 * math.pi * k / 8
            a.circle(300 + 92 * math.cos(t), 330 + 92 * math.sin(t), 11, fill="#bdb29a")
        for k in range(12):
            t = 2 * math.pi * k / 12 + 0.2
            a.path(kit.bell_d(300 + 228 * math.cos(t), 330 + 228 * math.sin(t), 11), fill=kit.BRONZE)
    a.close()


def ending(slug, name, cost, leads, line):
    def draw(a: Art):
        stele(a, STELE2, vig=0.55)
        a.rect(34, 34, 532, 607, rx=8, fill="#7b705a", filter=kit.material(a, bevel=6, blur=3, incise=True, flat=0.9))
        ending_image(a, slug)
        incised(a, 610, 88, "ENDING  ·  PROPOSED", 20, spacing="6")
        nm = name.upper()
        incised(a, 606, 160, nm, 58, gilt=True, spacing="2", weight="bold", fit=kit.fitw(nm, 58, 550, .74))
        y = 214
        incised(a, 610, y, "THE COST", 17, spacing="6")
        y += 36
        for ln in kit.wrap(cost, 42)[:3]:
            kit.label(a, 610, y, ln, size=24, family="serif", fill="#3b3226", fit=kit.fitw(ln, 24, 550, .5))
            y += 32
        y += 14
        a.line(610, y - 12, 1150, y - 12, stroke=CUT, stroke_width=2)
        for who, state in leads:
            kit.label(a, 610, y + 16, who, size=14, family="serif", fill="#7a5a24", font_weight="bold", letter_spacing="3")
            kit.label(a, 764, y + 16, state, size=19, family="serif", fill="#3b3226", fit=kit.fitw(state, 19, 390, .47))
            y += 38
        if line:
            for k, ln in enumerate(kit.wrap(f"“{line}”", 50)[:2]):
                kit.label(a, 610, 588 + k * 30, ln, size=22, family="serif", fill="#6e5418", font_style="italic",
                          fit=kit.fitw(ln, 22, 550, .47))
            kit.label(a, 1150, 650, "the bible, Part III" if slug != "the-last-toad" else "the bible, Part VI, Dr. Tox §2",
                      size=15, family="serif", fill=CUT2, anchor="end")
    draw.__doc__ = (f"Ending lettering plate for {name}, a proposed ending (none in Altrulan is as written): the ending's "
                    f"last image small and still in a niche on the left; on the right its name gilded into a limestone "
                    f"stele, the cost first, then where the keeper, the Ghost and one more thing stand"
                    f"{', and the bible line the card quotes' if line else ''}. Nobody is shown.")
    asset(G, f"ending-{slug}", group="endings", title=f"Ending: {name}", w=1200, h=675,
          row=kit.row("loading", "Ending lettering plates (menu spoilers)"))(draw)


for _e in ENDINGS:
    ending(*_e)
