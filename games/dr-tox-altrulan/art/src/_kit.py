"""Dr. Tox: Altrulan: palette and shared drawing helpers for the code-drawn art.

The register is the bible's for this phase: "Sculptural, textured, non-comic illustration style" (Part I).
Every surface is made by hand and heavy, lit softly from the upper left so relief reads. The palette is
DESIGN.md section 15: limestone and lime plaster, terracotta and cream slip, bronze and brass, matte
verdigris (never luminous), gold leaf, vine and moss, fungus light (pale blue-white, never green), amber
(the sacrament and the votive), cold gray-teal (the Age, only where it shows through), painted sky (the
Sky-Daughter), rust and ochre (the Ochre Sower). Luminous green appears nowhere.

`material()` is the one relief tool: a filter that lights the alpha of whatever it is put on (a bevel)
and, if asked, a seeded noise (a texture), and multiplies that light into the shape's own colours, with an
optional specular sheen for metal and wet glaze. Raised (carving, casting, repousse) or sunk (incised
letters, chased lines). Each mode file keeps its own look; these are shapes, lettering and light only.

Nobody is shown as a person: the band of pilgrims are faceless carved or painted robe-glyphs, the dead and
the gods are relief shapes, glyphs, empty plinths and objects, Dr. Tox is never a figure (the Caged is a
cage and an amber light), Reese and Cally only the myth's glyphs (halos; the sky; a key), and no child is
drawn. The Ghost is shown only as his hands, wet footprints and ripples, as DESIGN.md section 14 has it.
"""
import math

from artkit import f

G = "dr-tox-altrulan"

LIME, LIME2, LIME3 = "#E8E0CF", "#CFC4AE", "#A89C84"       # limestone and lime plaster
LIMEDK = "#7E735F"                                            # the shadow side of carved stone
TERRA, TERRA2, SLIP = "#B5653A", "#8E4A2C", "#E9D9BC"      # terracotta and cream slip
TERRADK = "#5E2F1C"
BRONZE, BRONZE2, BRONZE3 = "#A07A3C", "#6B5530", "#C9A25E"  # bronze and brass
BRONZEDK = "#3A2D18"
VERDI, VERDI2 = "#5E8A80", "#3F635B"                        # matte verdigris
GOLD, GOLD2, GOLD3 = "#D9B45A", "#A9852F", "#F3DE9A"       # gold leaf, repousse shadow and light
GOLDDK = "#6E5418"
VINE, MOSS = "#5F6B3A", "#8C8F55"
FUNGUS = "#CFE6EA"
AMBER, AMBER2 = "#D99A2B", "#F2C14E"
TEAL, TEAL2, TEAL3 = "#5E7375", "#8A9A99", "#C4CDCB"       # the Age, only through cracks and on the brass's back
CONCRETE = "#6f7c7b"
SKY = "#7FA9D6"
RUST, OCHRE = "#9C4A2A", "#C98F3B"
SINOPIA, TERREVERTE, LAPIS = "#9A4A30", "#8A957A", "#3F5E8C"
HEEL, PAPER = "#151311", "#F4F1E8"
INK = "#1d1a16"
NIGHT = "#141210"

# (name, chapter id, place, emblem)
CHAPTERS = (("The Cave", "c1_cave", "SNAKEHEAD"),
            ("The Bells", "c2_bells", "THE GLASS MOUNTAINS"),
            ("The Breathing City", "c3_city", "THE BREATHING CITY"),
            ("The Mountain", "c4_mountain", "THE GLASS MOUNTAINS"),
            ("The Shrine", "c5_shrine", "THE LIGHT BRINGER'S SHRINE"),
            ("The Ascent", "c6_ascent", "THE LIGHT BRINGER'S SHRINE"))
ROMAN = ("I", "II", "III", "IV", "V", "VI")
CAPTION = "THE SEVENTH YEAR OF THE BREATH"


def row(mode, what):
    """The art.json `row`: the web module that owns the asset, then what it answers."""
    return f"{mode} | {what}"


def P(pts, closed=False):
    return "M" + " L".join(f"{f(x)},{f(y)}" for x, y in pts) + ("Z" if closed else "")


def label(a, x, y, s, size=24, family="serif", fill=INK, anchor="start", fit=None, **kw):
    """Vector lettering with a generic family. fit=width squeezes the line to that width exactly."""
    if fit:
        kw["textLength"] = f(fit)
        kw["lengthAdjust"] = "spacingAndGlyphs"
    a.text(x, y, s, size=size, family=family, fill=fill, text_anchor=anchor, **kw)


def fitw(s, size, width, k=0.62):
    """The fit width to pass to label() when s would run past width at this size, else None."""
    return width if len(s) * size * k > width else None


def wrap(s, n):
    out, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > n:
            out.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        out.append(cur)
    return out


# ---- light and surface -------------------------------------------------------------------------
def material(a, bevel=4.0, blur=2.5, tex=0.0, freq=0.05, octaves=3, elev=50, az=225, flat=0.92, spec=0.0,
             spec_exp=18, spec_color="#fff6dc", incise=False, ttype="fractalNoise"):
    """A relief filter: returns 'url(#id)'. Put it on a <g> (a.open('g', filter=...)) or a shape.

    bevel  height of the shape's edge (alpha, blurred by `blur`); negative light for `incise`.
    tex    how much seeded noise roughens the surface (0 = smooth), at `freq`.
    flat   brightness of a flat face (1 = the fill as given); edges facing the light go to 1, away darker.
    spec   strength of a specular sheen (metal, wet glaze)."""
    fid = a.uid("mat")
    e = math.sin(math.radians(elev))
    slope = flat / e
    s = -bevel if incise else bevel
    parts = [f'<filter id="{fid}" x="-6%" y="-6%" width="112%" height="112%" color-interpolation-filters="sRGB">',
             f'<feGaussianBlur in="SourceAlpha" stdDeviation="{f(blur)}" result="b"/>']
    hin = "b"
    if tex:
        parts.append(f'<feTurbulence type="{ttype}" baseFrequency="{f(freq) if freq >= 0.1 else freq}" numOctaves="{octaves}" '
                     f'seed="{a.rng.randint(1, 997)}" result="n"/>')
        parts.append(f'<feComposite in="n" in2="b" operator="arithmetic" k1="0" k2="{f(tex)}" k3="1" k4="0" result="h"/>')
        hin = "h"
    parts.append(f'<feDiffuseLighting in="{hin}" surfaceScale="{f(s)}" diffuseConstant="1" lighting-color="#ffffff" '
                 f'result="L"><feDistantLight azimuth="{az}" elevation="{elev}"/></feDiffuseLighting>')
    parts.append(f'<feComponentTransfer in="L" result="L2"><feFuncR type="linear" slope="{slope:.3f}"/>'
                 f'<feFuncG type="linear" slope="{slope:.3f}"/><feFuncB type="linear" slope="{slope:.3f}"/>'
                 f'</feComponentTransfer>')
    parts.append('<feBlend in="SourceGraphic" in2="L2" mode="multiply" result="m"/>')
    out = "m"
    if spec:
        parts.append(f'<feSpecularLighting in="{hin}" surfaceScale="{f(s)}" specularConstant="{f(spec)}" '
                     f'specularExponent="{spec_exp}" lighting-color="{spec_color}" result="S">'
                     f'<feDistantLight azimuth="{az}" elevation="{max(12, elev - 28)}"/></feSpecularLighting>')
        parts.append('<feComposite in="m" in2="S" operator="arithmetic" k1="0" k2="1" k3="1" k4="0" result="ms"/>')
        out = "ms"
    parts.append(f'<feComposite in="{out}" in2="SourceAlpha" operator="in"/></filter>')
    a.defn("".join(parts))
    return f"url(#{fid})"


def grain(a, strength=0.3, freq=1.0, x=0, y=0, w=None, h=None, clip=None):
    """Grain laid over what is drawn (the Age's film grain inside a crack, or stone dust)."""
    fid = a.uid("grain")
    a.defn(f'<filter id="{fid}" x="0" y="0" width="100%" height="100%">'
           f'<feTurbulence type="fractalNoise" baseFrequency="{f(freq)}" numOctaves="2" seed="{a.seed % 997}"/>'
           f'<feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 {f(strength)} 0"/></filter>')
    kw = {"clip_path": clip} if clip else {}
    a.rect(x, y, a.w if w is None else w, a.h if h is None else h, filter=f"url(#{fid})", **kw)


def mottle(a, x, y, w, h, color, opacity=0.35, freq=0.012, octaves=3, clip=None):
    """Soft clouded colour (plaster damp, patina blooms, stone weathering): noise thresholded to `color`."""
    fid = a.uid("mot")
    a.defn(f'<filter id="{fid}" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">'
           f'<feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="{octaves}" seed="{a.rng.randint(1, 997)}"/>'
           f'<feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 2.6 -1.1"/>'
           f'<feComposite in="SourceGraphic" operator="in"/></filter>')
    kw = {"clip_path": clip} if clip else {}
    a.open("g", opacity=f(opacity), **kw)
    a.rect(x, y, w, h, fill=color, filter=f"url(#{fid})")
    a.close()


def stone(a, color=LIME, x=0, y=0, w=None, h=None, tex=0.9, freq=0.035, flat=0.95, **kw):
    """A dressed stone ground with a lit, pitted surface."""
    w = a.w if w is None else w
    h = a.h if h is None else h
    a.rect(x, y, w, h, fill=color, filter=material(a, bevel=1.5, blur=1, tex=tex, freq=freq, flat=flat), **kw)


# ---- shapes ------------------------------------------------------------------------------------
def robe_pts(x, y, s=1.0, stoop=0.0, lean=0.0):
    """A faceless robed glyph, feet at (x, y), 110 units tall at s=1: a hood, shoulders, a robe to the
    ground. No face, no hands: a figure as a frieze or a fresco gives one, a shape and nothing more."""
    h = 110 * s
    st = stoop * s
    return [(x - 7 * s + st + lean, y - h + st * .4), (x + 1 * s + st + lean, y - h - 3 * s + st * .4),
            (x + 9 * s + st + lean, y - h + 1 * s + st * .4), (x + 11 * s + st * .8 + lean, y - h + 15 * s),
            (x + 7 * s + st * .6 + lean * .8, y - h + 22 * s), (x + 17 * s + st * .4 + lean * .6, y - h + 34 * s),
            (x + 20 * s, y - 30 * s), (x + 25 * s, y), (x - 21 * s, y), (x - 16 * s, y - 34 * s),
            (x - 14 * s + lean * .6, y - h + 34 * s), (x - 7 * s + lean * .8, y - h + 22 * s),
            (x - 11 * s + lean, y - h + 12 * s)]


def robe_d(x, y, s=1.0, stoop=0.0, lean=0.0):
    return P(robe_pts(x, y, s, stoop, lean), True)


def seated_d(x, y, s=1.0):
    """A faceless robed glyph sitting on a ledge, knees forward, seat at (x, y)."""
    return P([(x - 6 * s, y - 72 * s), (x + 3 * s, y - 75 * s), (x + 10 * s, y - 70 * s), (x + 11 * s, y - 58 * s),
              (x + 16 * s, y - 48 * s), (x + 18 * s, y - 22 * s), (x + 40 * s, y - 20 * s), (x + 44 * s, y + 18 * s),
              (x + 32 * s, y + 20 * s), (x + 30 * s, y), (x - 18 * s, y), (x - 16 * s, y - 46 * s),
              (x - 12 * s, y - 60 * s)], True)


def bell_d(bx, by, r):
    """A bell, crown at the top, mouth at by + 0.72 r."""
    return (f"M{f(bx - r * .45)},{f(by - r * .7)} Q{f(bx)},{f(by - r * 1.05)} {f(bx + r * .45)},{f(by - r * .7)} "
            f"L{f(bx + r * .6)},{f(by + r * .3)} Q{f(bx + r * .75)},{f(by + r * .62)} {f(bx + r)},{f(by + r * .72)} "
            f"L{f(bx - r)},{f(by + r * .72)} Q{f(bx - r * .75)},{f(by + r * .62)} {f(bx - r * .6)},{f(by + r * .3)}Z")


def jar_d(cx, by, w, h, neck=0.42):
    """A rounded jar with a short neck, base centre at (cx, by)."""
    n = w * neck / 2
    return (f"M{f(cx - n)},{f(by - h)} L{f(cx + n)},{f(by - h)} L{f(cx + n)},{f(by - h * .9)} "
            f"C{f(cx + w * .62)},{f(by - h * .84)} {f(cx + w * .58)},{f(by - h * .2)} {f(cx + w * .3)},{f(by)} "
            f"L{f(cx - w * .3)},{f(by)} C{f(cx - w * .58)},{f(by - h * .2)} {f(cx - w * .62)},{f(by - h * .84)} "
            f"{f(cx - n)},{f(by - h * .9)}Z")


def halo(a, cx, cy, rings=(30, 46, 62), color=GOLD, sw=6, rays=0, **kw):
    """Aleglethan's halos: concentric rings (the hard-light panes remembered), with optional rays."""
    for r in rings:
        a.circle(cx, cy, r, fill="none", stroke=color, stroke_width=sw, **kw)
    for k in range(rays):
        t = 2 * math.pi * k / rays
        r0, r1 = rings[-1] + sw, rings[-1] + sw + 22
        a.line(cx + r0 * math.cos(t), cy + r0 * math.sin(t), cx + r1 * math.cos(t), cy + r1 * math.sin(t),
               stroke=color, stroke_width=sw * .6, stroke_linecap="round", **kw)


def cage_glyph(a, cx, cy, s=1.0, color=INK, orb=AMBER, sw=4):
    """The Caged, as scripture draws him: never a figure. A small barred cage with an amber light in it."""
    w, h = 44 * s, 60 * s
    a.ellipse(cx, cy - h / 2, w / 2, 7 * s, fill="none", stroke=color, stroke_width=sw)
    a.ellipse(cx, cy + h / 2, w / 2, 7 * s, fill="none", stroke=color, stroke_width=sw)
    a.circle(cx, cy + 4 * s, 13 * s, fill=orb)
    for k in range(5):
        x = cx - w / 2 + k * w / 4
        a.line(x, cy - h / 2, x, cy + h / 2, stroke=color, stroke_width=sw * .8)
    a.line(cx, cy - h / 2 - 7 * s, cx, cy - h / 2 - 18 * s, stroke=color, stroke_width=sw)
    a.circle(cx, cy - h / 2 - 22 * s, 4 * s, fill="none", stroke=color, stroke_width=sw * .7)


def hand_d(x, y, s=1.0, flip=False, spread=1.0):
    """One open hand, palm out, wrist at (x, y), fingers up, about 90 units tall at s=1."""
    k = -1 if flip else 1
    sp = spread

    def X(dx):
        return x + k * dx * s

    def Y(dy):
        return y - dy * s
    pts = [(X(-16), Y(0)), (X(-18), Y(30)), (X(-30 - 6 * sp), Y(44)), (X(-34 - 8 * sp), Y(56)), (X(-28 - 8 * sp), Y(58)),
           (X(-17), Y(48)), (X(-19 - 4 * sp), Y(78)), (X(-14 - 4 * sp), Y(82)), (X(-9 - 2 * sp), Y(56)), (X(-7 - 1 * sp), Y(88)),
           (X(-1), Y(90)), (X(1), Y(58)), (X(6 + 1 * sp), Y(86)), (X(12 + 2 * sp), Y(84)), (X(11 + 1 * sp), Y(55)),
           (X(18 + 4 * sp), Y(76)), (X(23 + 4 * sp), Y(72)), (X(18), Y(44)), (X(17), Y(0))]
    return P(pts, True)


def toad_stamp(a, cx, cy, r, color=TERRADK, sw=2.5):
    """The toad, only as a stamp pressed in a clay seal (DESIGN.md section 20): seen from above, a squat
    warty body and four bent legs, a few incised lines and dots. No face."""
    body = (f"M{f(cx)},{f(cy - r * .42)} C{f(cx + r * .36)},{f(cy - r * .42)} {f(cx + r * .4)},{f(cy + r * .32)} {f(cx)},{f(cy + r * .38)} "
            f"C{f(cx - r * .4)},{f(cy + r * .32)} {f(cx - r * .36)},{f(cy - r * .42)} {f(cx)},{f(cy - r * .42)}Z")
    a.path(body, fill="none", stroke=color, stroke_width=sw)
    for sx in (-1, 1):
        a.path(f"M{f(cx + sx * r * .26)},{f(cy - r * .16)} l{f(sx * r * .22)},{f(-r * .1)} l{f(sx * r * .02)},{f(-r * .16)}",
               fill="none", stroke=color, stroke_width=sw * .8, stroke_linecap="round", stroke_linejoin="round")
        a.path(f"M{f(cx + sx * r * .28)},{f(cy + r * .2)} l{f(sx * r * .2)},{f(r * .04)} l{f(-sx * r * .04)},{f(r * .2)}",
               fill="none", stroke=color, stroke_width=sw * .8, stroke_linecap="round", stroke_linejoin="round")
    for k in range(7):
        t = a.rng.uniform(0, 2 * math.pi)
        rr = a.rng.uniform(r * .04, r * .22)
        a.circle(cx + rr * math.cos(t), cy + rr * 1.3 * math.sin(t), sw * .4, fill=color)


def meander(a, x0, y, w, size=40, color=LIME3, sw=6, **kw):
    """A Greek key border, repeating every size * 1.3 units."""
    x = x0
    step = size * 1.3
    while x < x0 + w - step * .7:
        a.path(f"M{f(x)},{f(y + size * .5)} l0,{f(-size)} l{f(size)},0 l0,{f(size * .75)} l{f(-size * .55)},0 "
               f"l0,{f(-size * .4)} l{f(size * .2)},0", fill="none", stroke=color, stroke_width=sw, stroke_linejoin="miter", **kw)
        a.line(x, y + size * .5, x + step, y + size * .5, stroke=color, stroke_width=sw, **kw)
        x += step


def crack_pts(a, x, y, length, angle, segs=7, wob=0.45):
    """A wandering crack: points from (x, y) along `angle` (degrees)."""
    pts = [(x, y)]
    t = math.radians(angle)
    step = length / segs
    for _ in range(segs):
        t += a.rng.uniform(-wob, wob)
        x += step * math.cos(t)
        y += step * math.sin(t)
        pts.append((x, y))
    return pts


def crack(a, x, y, length, angle, width=3.0, color="#4f463a", branches=2, depth=0, light=None):
    """A branching plaster or stone crack: a dark hairline with a lit lower lip."""
    pts = crack_pts(a, x, y, length, angle)
    if light:
        a.path(P([(px + 1.2, py + 1.4) for px, py in pts]), fill="none", stroke=light, stroke_width=width * .6,
               stroke_linecap="round", stroke_linejoin="round", opacity=0.8)
    a.path(P(pts), fill="none", stroke=color, stroke_width=width, stroke_linecap="round", stroke_linejoin="round")
    if depth < 2:
        for _ in range(branches):
            i = a.rng.randint(1, len(pts) - 2)
            bx, by = pts[i]
            crack(a, bx, by, length * a.rng.uniform(.3, .5), angle + a.rng.choice((-1, 1)) * a.rng.uniform(30, 70),
                  width * .6, color, branches=1, depth=depth + 1, light=light)
    return pts
