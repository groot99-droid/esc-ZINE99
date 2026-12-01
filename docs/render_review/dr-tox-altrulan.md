GAME: dr-tox-altrulan  GOOD 0 / OK 3 / POOR 1

| location | rating | one-line verdict |
| --- | --- | --- |
| glass-mountains | OK | Overview has the right dusk gradient, three towers and two masts; towers are flat slabs, the climb tile is an empty yellow wedge. |
| light-bringers-shrine | OK | Warm daylight and the altar/scales/book tiles read well; door and drum tiles are bare walls, end_kept is a tiny prop in a blown-out grey field. |
| metabolic-city | POOR | An empty grey-green hall with a few tiny stalls; none of the reference's vines, roots, arch, plaque or glowing fungus read. |
| snakehead-holy-site | OK | Amber lamp, cold tank glow and hard falloff match the mood; the corridor and shaft of the reference are missing and two tiles are near-black. |

## glass-mountains (OK)
- overview: sky gradient (gold at the horizon, navy above) and the two vine masts in front of three towers match the reference's palette and layout. Towers are plain tan boxes with no glass, windows or vines, the middle one a flat yellow slab. The bell crown is out of frame. The winding road is a thin grey strip, and the way-stone is not visible.
- s3_mountains_foot: shows the road running between two masts, but the three towers are pale grey translucent wedges and the vine face is a flat olive slab. The camera is not inside a wall. Masts read as the lattice-and-lamp-head models and look good.
- s3_pilgrims_gather: the best tile. Way-stone and handcart sit sensibly on a pale plaza, with a mast behind. The plaza and ground are featureless white and cut off at the edge. No floating that I can see.
- s3_mountains_climb: a flat olive-yellow slab filling most of the frame with a grey wedge beside it. It does not show glass under vines or a ladder of roots. I rate this tile POOR. One mast fragment is cropped at the left edge.
- s3_summit_night: a lit stone bench on a dark floor in a warm pool with a faint scaffold shadow above. It is moody and plausible, but the band and the bell frame the note names are not in frame, and most of the tile is black.
- s3_mountains_summit: the six-bell frame model reads well, centred and well sized. It sits in a flat beige void; there is no dawn sky and no city below.

## light-bringers-shrine (OK)
- overview: warm tone matches the reference. Steel plate-door at left, altar, scales and cushions on a round plaster floor are placed as in the reference. The statue and fresco are deliberately left out. The relief slab is a blank grey box floating above the door, the stair and fresco ring are missing, and the glass drum behind reads as a grey wall.
- s3_shrine_door: camera looks up at a big pale slab (the halo relief), with the door only at the very bottom edge. The note's subject (halos, plate, door) is barely in frame. The door is cropped.
- s3_shrine_drum: an empty curved cream wall and floor. The note says "scripture ring round the glass; the Scales on the altar", and none of it is in frame. The warmth is right, but the tile is effectively empty.
- s3_shrine_altar: GOOD tile. Altar, scales, basin and cushions are at believable sizes with warm falloff, and nothing floats or intersects. The scales are a model, not a box.
- s3_shrine_book: the open-book model fills the frame and faces the camera (the render-time lectern fix works). It looks soft and decimated, and the lectern is cropped; it is a close and plausible tile.
- s3_end_kept: the camera sits above the cap, but the tile is a small bell-frame model in the centre of a nearly blank pale grey floor, apparently blown out. There are no pilgrims (correct) and no plaster or stair context. The wall was omitted at render time to avoid the lid.
- s3_end_stamp: the dark door model fills the whole frame, which is near black and low-contrast. The door is not shown open and the plate is not distinguishable.

## metabolic-city (POOR)
- overview: a bare grey-green hall with a long mezzanine slab overhead, three tiny stalls and a lamp strip at the far left. The reference is a vine-draped, root-filled glass vault with a stone arch, hanging banners, a brass plaque at the right and glowing blue mushrooms at the left. Only the colour family (grey-green, cool) and the idea of a mezzanine over market stalls survive. This does not read as the reference.
- s3_city_gate: a wide empty room with three stalls on the horizon, almost no detail, and a bright lamp strip. The note asks for "walls breathing; vines over the glass; fungus light". None of it reads. The tile is mostly empty wall and floor.
- s3_city_market: a single small stall/memorial on a grey floor in a flat grey room. The memorial brass is a model at the right size, but it is isolated and the tile is empty. The note says "the fungus-light market"; there are no stalls or fungus.
- s3_city_night: the stone bench model is lit by a spot with a bowl partly cropped at the right. It is the only tile with mood and it matches the note's bench and bowl, but the dark flat room has no vines or glow.
- The dress notes say vegetation (vine, fungus) is deferred, and `fungus-lamp` is still a box proxy. That explains the emptiness, but the result is far from the reference.

## snakehead-holy-site (OK)
- overview: the best match on mood. A warm amber lamp over a bench at the left, a cold shaft and tank at the right, dark falloff. The corridor walls are flat grey boxes without the carved reliefs, the breach and the stone texture. The reference card was a text card (left out for figure imagery), so this was judged by eye against the written lighting only.
- s3_cave_tank: the ghost-tank model fills the frame at the centre (the notes already flag this). It reads as a dark opaque drum with ribbons, not a glass tank with cold light inside. The cold wall light is right.
- s3_cave_corridor: a plain beige corridor box with a stool at the far end and a small dark object at the bottom edge. The framing is correct and the stool reads, but the walls are flat and the repeat-pattern gate failed.
- s3_cave_store: the shelf with four box proxies on it and a jar at the right. The boxes read as toad jars on the shelf, but the notes say they float about 0.12 m above its top. Amber warmth is right, the frame is mostly flat wall, and the shelf is cropped at the left.
- s3_end_two_readings: the lectern's back fills the foreground and the tank is behind it. It reads as an over-the-shoulder view, as the notes say. The lectern's top is a blocky blob.
- s3_end_last_toad: the shelf has no toads, which suits "the shelf empty", and one jar at the right. It is a very dark, yellow-brown frame with only the shelf outline readable, and probably too dark.

## Top fixes
1. metabolic-city, overview and s3_city_gate: the room is empty. Smallest change: add roots/vine ribs and a stone arch plus the plaque slab as blockout pieces (or at least open the glass vault ribs) to the build file, and give the `fungus-lamp` proxies a bright cyan emissive so the fungus shelf reads. Raise `overview_world` saturation toward green-gold.
2. glass-mountains, s3_mountains_climb: camera at [0, 8, 1.8] looking at [0, 24, 30] shows only a flat slab. Smallest change: put a vine-node or root-ladder model strip on the face (or add `vine-node` props along it), and tilt look_at up so the glass window grid is in frame.
3. light-bringers-shrine, s3_shrine_drum: the tile is empty. Smallest change: aim `look_at` at the altar and scripture ring, e.g. `[-10, -5, 2]` to about `[-6, -2, 1.6]`, and keep the scripture ring in the blockout for this scene.
4. light-bringers-shrine, s3_shrine_door: the camera cuts the door off. Smallest change: lower look_at z to about 3.0 and move the camera back a metre so the door, plate and halo slab are all in frame.
5. light-bringers-shrine, s3_end_kept: the tile reads as a blown-out grey void. Smallest change: lower the camera to z 21 inside the wall (the lasting fix from the refinement notes, `outer-wall` as an open ring) and drop the exposure about 1 EV.
6. snakehead-holy-site, s3_end_last_toad and s3_cave_store: near-black, and toad-jar boxes float. Smallest change: apply the proposed `toad-jar` location z of 1.03, and add about +1 EV to s3_end_last_toad in the rig.
7. snakehead-holy-site, s3_cave_corridor: flat beige box. Smallest change: add a relief-free rock/stone texture preset to the corridor walls (the G8 repeat-pattern failure) and warm the lamp's falloff; no figure relief should be added.
8. glass-mountains, overview and s3_mountains_foot: towers are flat slabs. Smallest change: apply the proposed `look_at` [0, 24, 40] for s3_mountains_foot, and raise the glass alpha or add a window-grid material so the towers read as glass.

## Content-rule check
No person, creature or gore in any tile, and no figure imagery was left in the sheets (both figure-bearing references were replaced by text cards). The Dr. Tox arena is not part of this game's sheets. Man Eater is not part of this game.
