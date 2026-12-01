GAME: dr-tox-fall  GOOD 0 / OK 3 / POOR 2

| location | rating | one-line verdict |
| --- | --- | --- |
| bloom-district | POOR | Empty grey canyon between two plain blocks; none of the reference's dense shed market or rooftop; rooftop tile is a flat plain |
| relief-hall | OK | Cold teal tube-lit hall matches the mood; 60 m empty box, props tiny, queue tile blocked by a black dispenser |
| salvage-settlement | OK | Freeway deck on piers over a plain reads; no dusk, glow, tube lights or clutter; raid tile blocked by laundry |
| snakehead-fortress | OK | Amber lamp pool matches in spirit; bench/workshop tiles are unreadable close-ups; rite/following are a bright white room, not the cavern |
| spire-gala | POOR | No glass wall, lit columns, teal city or table field; four of five tiles show grey wall, a rail or a mirror |

## bloom-district (POOR)
- overview: a canyon of two featureless blocks, a few stalls and a truck far off; the reference is a dense rooftop-to-street market of sheds with pipes, rust and smoke. Palette (grey, hazy) is roughly right.
- s3_bloom_morning: stalls (models) read at a believable size, but the walls are blank slabs and the scene is a flat, beige-grey fog; the broadcast and roof cameras the note mentions are not visible.
- s3_bloom_after: truck at the end of the street is readable; left edge has a stall cut off by the frame; otherwise empty street.
- s3_bloom_rooftop: the note wants the source block roof, rig, drone, rail, and truck leaving. The tile shows a small rig cart and drone on an endless flat beige plain: no roof edge, no rail, no street, no truck. Reads as a desert, nothing like the reference's rooftop vantage.
- Tint and haze are a uniform tan across the sheet; the reference is cold blue-grey with orange rust accents.

## relief-hall (OK)
- Layout: the reference is a short bay seen through an open shutter, with a locker row, rails and numbered board. The build is a long box; rails and dispensers are tiny dots in a huge floor. The tube lights and cold grey-teal match.
- s3_relief_queue: the left third is a near-black dispenser model with white speckle, looking like a texture or lighting failure; the rest of the frame is empty floor with a few rails.
- s3_relief_standoff: a warm glow at the back (the clinic table) is nice and distinct; two rails in the foreground are good scale; floor is nearly blown out to pale grey.
- s3_relief_dawn: back door, board on left wall, distant props too small to judge. The floor is very bright and flat.
- No numbered board close to camera, no sandbags or buckets are visible; the shutter is not readable in any tile.

## salvage-settlement (OK)
- Overview: freeway deck on two piers with sheds and drums reads as the reference's silhouette, but it is a clean grey plain with no horizon glow, rubble, tube lights or towers. Sky is flat grey.
- s3_settlement_day: deck, pier, shelters, relief-hall-like tower on the right; lots of empty ground. Camera fix worked (not black).
- s3_settlement_raid: laundry-line model fills the frame; floodlight truck and raid are not visible; the scene is a bright pale ground and a flat blue-grey sky, not dusk. The laundry reads as hanging cloth, not a figure.
- s3_settlement_haze, s3_settlement_lost: both show a tower prop (floodlight/vent stack) and shelters; they read well and the sepia haze/rust tone suits the notes. Drums are small and hard to see.

## snakehead-fortress (OK)
- Overview: warm amber pool in a cold room, a partition and a bench far off; the breach, glass cells, filing cabinets and cavern rock of the reference are absent.
- s3_fortress_lamp: best tile; bench with bottles, a lamp and blocks read clearly, warm and dark. The ComfyUI shapes are rough but sensible.
- s3_fortress_bench: extreme close-up of lamp and flasks, geometry faceted and melted, hard to recognise; the lit area clips.
- s3_fortress_workshop: a single dark mechanical lump (gauntlet-vise) with no names board or bench in frame; it reads as machinery, not a figure.
- s3_fortress_rite: cots in rows is right, but the room is a bright pale cream box with a cold white skylight slab, not a lantern-lit cavern; a pale box sits at the back.
- s3_fortress_clinic: cots in warm light with long shadows, good and moody.
- s3_fortress_following: cots are tiny and distant; the large partition boxes dominate the right; floor is blown cream; "cavern hall full" and the blades on cloth are not visible.

## spire-gala (POOR)
- Overview: a pale cream room with a grey back wall and a few tiny tables and two column props; the reference is a tall teal-lit glass hall with lit columns and dozens of round tables. The opaque-looking back wall and no sky/city lose the whole mood; warm floor only partly matched.
- s3_gala_annex: a large mirror prop on a white-grey backdrop; chair, monitor and annex not in frame; reads as a studio shot.
- s3_gala_floor: a table with a cloth in the foreground, a stage, lectern and rail at the back, in a flat cream room. Reasonable scale for the table, but no crowd of tables or columns.
- s3_gala_balcony and s3_gala_leash: both show only a balcony rail against a flat blue-grey wall; no hall, no clean-air column, no plate and no doctor. They are nearly identical and carry no staging.
- s3_gala_bond: the best of the group: stage, lectern and a column prop to the right, tables on the left; still pale and empty.

## Top fixes
1. spire-gala, all scenes and overview: the far wall reads as an opaque grey slab. Make `glass-north` (and the side glass) emissive/transmissive or give the sky/city piece a lit teal image in the driver; smallest change: show `city-below` and a cool emissive backdrop for the glass, and cut the world gain 4.
2. spire-gala / s3_gala_balcony, s3_gala_leash: camera sees only the rail and a flat wall. Turn the camera toward the hall (or move it onto the balcony looking back at the clean-air column) and raise the camera so the column and tables appear in frame; build-file diff on camera look_at.
3. bloom-district / s3_bloom_rooftop: the frame is an empty plain. Move the camera to the roof edge (z about 12 to 14) looking down at the street and the truck, with the rig and rail in the foreground; build-file diff for camera location and target.
4. bloom-district, overview and s3_bloom_morning: add cheap clutter (shed boxes, awnings, pipes) to the blockout, or at least a cold blue-grey tint and rust accents to match the reference; the two block faces are blank.
5. relief-hall / s3_relief_queue: the near-black dispenser at left spoils the frame. Nudge the camera right/back or drop `dispenser-4` (26, 8) and check its texture for the speckle; also shorten the hall or move the camera nearer the shutter end.
6. snakehead-fortress / s3_fortress_rite and s3_fortress_following: change the cold white skylight and cream floor to a dark floor and lantern light; lower exposure by about 1.5 EV and warm the tint. Move the `partition` boxes out of frame for following.
7. salvage-settlement / s3_settlement_raid: the laundry line covers the frame and the sky is flat blue-grey. Pull the camera back or shift the laundry so the floodlight truck shows; apply the dusk amber world and a horizon strip.
8. snakehead-fortress / s3_fortress_bench and s3_fortress_workshop: pull the cameras back about 1 m so the bench, lamp and names board are identifiable; drop the exposure on the lit parts.

## Content-rule check
No person, creature or gore in any tile; the laundry, mirror, shroud-less props and the gauntlet-vise read as objects, and the arena is not shown (spire-gala and snakehead tiles are empty of figures); Man Eater not applicable.
