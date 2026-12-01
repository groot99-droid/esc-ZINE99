# Render fix queue (from the 2026-12-01 review)

Source: `docs/render_review/<game>.md` (per-game reports, each with ranked 'Top fixes'), reviewed from `claude/esc-renders` at 77d5069. **40 locations were rated POOR** (do not read their sheets as the reference look). Work them in the order below: Dr. Tox games first, then the rest by number of poor locations.

Rules (unchanged): never edit a build file, assets.json, designs or data (propose diffs in `renders/<game>/REFINEMENT_NOTES.md`); fixes go in the render driver / dressing layer (`tools/render/dress`, `<game>.dress.json`); each scene keeps its own lights, world, camera and lens unless a diff is proposed; no people/creatures/gore; Man Eater: no figure imagery; commit contact sheets and notes only.

## The patterns behind most of them

1. **No setting.** Flat grey or empty fields with no sky, horizon, water, towers, foliage or backdrop (Dr. Tox plazas and districts, People of the Bark branch, Heartstream heart atrium, Stuffed Ones trails and car, WrymWretch sea floor and sky). Fix once in the dressing layer: a per-location backdrop/sky/horizon dome and ground plane in the reference's palette, then recheck each scene.
2. **Subject out of frame.** Hero tiles that are nearly blank or show the key prop as a speck (Man Eater perimeter and truck cab, Heartstream beast hold, Missing Campsites other-entrance). Propose camera diffs (location / look_at / lens) in the notes; check for a blockout piece in the line of sight.
3. **Broken meshes.** Mangled or shattered models: dr-tox-rise s3_injection_first and s3_archive_fall, dr-tox-finale s3_hub_door. Re-import, check normals and scale; fall back to the named box proxy if a model is unusable; list the model id in the ledger as a problem.
4. **Wrong palette / time of day.** Dark desert (endless-temple deep-desert), mint valley (lira-calyx spore-weaver-valley), teal sea floor (wrymwretch seabed). Match the reference's world colour and light colour in the driver's rig; do not edit the scene's own lights, report the delta.
5. **Content checks to do first.** Look at full size: dr-tox-finale snakehead-overrun / s3_snakehead_bench (pale upright form on an arched stand, left: may read as a small figure) and lira-calyx scorched-biome overview (small dark upright prop right of the pit). Remove or replace with a box proxy if they read as figures.

## The 40 poor locations

| Game | Location | What the reviewer saw |
| --- | --- | --- |
| dr-tox-rise | idaho-river-town | Flat grey void: no storefronts, river or water tower in overview; s3_river_town shows only a bike on an empty plain |
| dr-tox-rise | spire-plaza | Overview is a grey platform corner; no towers, screens, wet plaza or amber room; both tiles are near-blank |
| dr-tox-fall | bloom-district | Empty grey canyon between two plain blocks; none of the reference's dense shed market or rooftop; rooftop tile is a flat plain |
| dr-tox-fall | spire-gala | No glass wall, lit columns, teal city or table field; four of five tiles show grey wall, a rail or a mirror |
| dr-tox-altrulan | metabolic-city | An empty grey-green hall with a few tiny stalls; none of the reference's vines, roots, arch, plaque or glowing fungus read. |
| stuffed-ones | car-interior | two box seats and a white wall: no windshield view, no dashboard, no leather, no road |
| stuffed-ones | creek-trail | no creek, no canopy, no rocks to speak of: flat plane, two pipes and a grey-green wall |
| stuffed-ones | labyrinth | overview is an empty pink room with a rug; the scene tile is a blurry corridor ending in black |
| stuffed-ones | overlook-trail | brown wedge, cone trees, a cylinder log; no rock outcrop, no valley, no sunset sky |
| stuffed-ones | ridge-path | dark brown wedge under a grey void; no sky, no forest, no sandy path line |
| missing-campsites | creek-trail | Tunnel of green slabs and a pole; no creek, bar, rock or cairn visible; reads as a corridor |
| missing-campsites | gravel-clearing | Wedge of green walls and flat plane; no road ribbon, no tents, tiny props; very dark and grey |
| missing-campsites | other-entrance | Booth does not appear in either hero tile; overview near-black; reference card only |
| missing-campsites | other-side-sites | Tent row, table, boulder and stump not visible; green slab wall, stray tiny props; wrong_forest not showing the trunk pattern |
| missing-campsites | van-interior | Cab reads as a cargo box with two box seats; no windscreen view, wheel is a blob, no road beyond, wrong palette (white walls) |
| endless-temple | abyss-edge | Overview is an empty pale-blue field with a thin ledge; no cliff face, cairn or rim light; both tiles near-empty |
| endless-temple | deep-desert | Dark grey-brown dusk instead of bleached cream/gold noon; bones tiny; herd_sighting and xandrix_back are empty bands |
| endless-temple | pantry | The defining jar-filled shelves are empty; no stove, window or table in frame; warm amber only |
| endless-temple | silver-dunes | Moonlit overview is flat navy: no moon, mountains or vines; dunes_day/cairns grey-brown and empty; only evening_camp works |
| lord-of-the-sea | boat-deck | Overview is mostly empty wall and fog; s-deck-dinghy shows a long box and a mast from outside and above, not the deck. |
| lord-of-the-sea | company-lane | The reference's big buoys in a receding line are not there: in the scene tile they are two specks on an empty grey plane. |
| lord-of-the-sea | lamplit-strait | A near-black slab fills the right half; the lighthouse silhouettes and the dusk glow do not read. |
| lord-of-the-sea | spice-mouth | The quay, stair and water edge barely read; one big orange box and a small pavilion dominate a monochrome scene. |
| heartstream | beast-hold | Flat grey, almost featureless; none of the reference's pale pink-lavender mass or red glow above; s3_hold subject is a speck |
| heartstream | bloodstream | Red family right and boulders/raft models good, but the river, canyon walls and pool are not readable; frames show a bank edge and a slab wall |
| heartstream | heart-atrium | Orange/red mood right, but camera looks at floor and ceiling; the fibre columns and yellow glow are not in frame; s3_heart is nearly a flat pink field |
| lira-calyx | harvest-terrace | Washed-out flat yellow plane; no gorge, mountains, river or pond; b3-midlander shows one tiny table on empty yellow |
| lira-calyx | harvester-ridge | Grey blob and flat grey floor; rig tiny and cropped at the top; no planks, trees or cliff read; b2-hearing is a blob on a plane |
| lira-calyx | spore-weaver-valley | Bright mint floor and large white panels; reference is dark with cyan lightning-lit dead trees, none present |
| people-of-the-bark | highridge-square | Plaza is a plain brown slab with two drums; no cobbles, huts, rope or valley; c3_thumb is a featureless brown wall |
| people-of-the-bark | shadow-edge | Does not read as the reference: striped flat panels with a few tiny cubes, no curved shadow edge, no bark wall; c6_edge shows a single cube |
| people-of-the-bark | the-branch | Dark grey cylinder under a navy void: no blue sky, no red foliage, no knot; the knot is a sphere at the end of the branch, props are tiny |
| behind-the-peephole | back-stair | Does not read as the reference: orange box shaft, no brick, no stair rail, no light pools, no chute box visible |
| behind-the-peephole | river-wall | Overview is slabs on grey void; end_open_door tile is empty grey sky over a brown strip, no building, no window |
| wrymwretch | seabed | Flat teal fill; no monolith, no sea floor, no coral; both overview and s_seabed are unreadable |
| wrymwretch | sky-above-realms | Overview and s_first_light/s_end_architect are flat grey fields with one tiny shard; only s_end_dormant shows the six slabs |
| dr-tox-finale | central-hub | Overview is a pale empty room with a glass veil; no lit drum machine, grating or dark industrial mood; s3_hub_door is a frame of shattered triangles. |
| dr-tox-finale | final-arcology | Grey slabs; reference (glass wall, lit atrium, louvred vent, shanties) not recognisable; tiles show wall faces and a bare floor. |
| man-eater | perimeter | Tree line is a tiny clump, no fence or lamp; scene tiles are empty snow or oversized tree trunks. |
| man-eater | truck-cab | Neither overview nor n3_glovebox reads as the cab in the reference; dark blocks, steering wheel a blue disc, no letters or lantern. |

## Top fixes per game (verbatim from each report)

### dr-tox-rise

1. spire-plaza / overview and s3_spire_ceremony: nothing of the place is in frame. Move the overview camera to look back at the platform from the plaza and add the towers and screens to the frame; for s3_spire_ceremony widen the lens and raise the camera so the platform, lectern and the broadcast-screen boxes show. Smallest change: new overview camera eye/look_at in rig.json and a 24 mm lens on ceremony.
2. idaho-river-town / overview and s3_river_town: no horizon, no shopfronts. Give the world a sky gradient and a darker ground (rig tint or sky piece) and point the overview along the street at the brick row with the water tower in frame; add a 5-10 m gap between sky and ground tone. For s3_river_town lower the camera yaw so the shopfronts show behind the bike.
3. snakehead-archive / s3_archive_fall: the cabinet model renders as jagged shredded geometry. Swap that scene back to the cabinet box proxy (or re-run the cabinet model) and check normals; also place the breach and rubble in frame.
4. hospital-room / s3_injection_first: the flask meshes are mangled in close-up. Pull the camera back to about 2 m (the noted [1.3, 0.8, 1.25]) so the vial, syringe and bench read as a whole, or hide the broken glassware for this still.
5. trial-53-arena / s3_arena_after: red wall fills frame and the blades float in it. Turn the camera to look down at the floor halves (about -30 degrees pitch), lower red gain, and scale the blades up (height_m 0.7 or length 0.7 lying flat) so they read. The reference round wall cannot be had without a build-file change; if wanted, a build-file diff: replace the square wall boxes with a ring of 24 wall segments of radius 12 m.
6. printer-room / s3_printer_room: subject not in frame and nearly black. Raise the scene EV by about +1.5 and aim the camera so the terminal and plaque are in view; make sure the vapour slab is flattened ([6, 6, 0.04]) in the overview, as it still reads as a bright blue plinth.
7. sky-room / s3_skyroom_evening: too dark to see the painted wall. Raise the evening EV offset from +1.5 to about +3, and swap the mat to a soft cloth/colour so it reads as a rug.
8. lower-ring-corridor / s3_lower_ring_after: near-blown, sterile. Lower exposure (about -1.0 more) and aim the camera along the corridor at the pens instead of a close-up of the emitter and scaffold.

### dr-tox-fall

1. spire-gala, all scenes and overview: the far wall reads as an opaque grey slab. Make `glass-north` (and the side glass) emissive/transmissive or give the sky/city piece a lit teal image in the driver; smallest change: show `city-below` and a cool emissive backdrop for the glass, and cut the world gain 4.
2. spire-gala / s3_gala_balcony, s3_gala_leash: camera sees only the rail and a flat wall. Turn the camera toward the hall (or move it onto the balcony looking back at the clean-air column) and raise the camera so the column and tables appear in frame; build-file diff on camera look_at.
3. bloom-district / s3_bloom_rooftop: the frame is an empty plain. Move the camera to the roof edge (z about 12 to 14) looking down at the street and the truck, with the rig and rail in the foreground; build-file diff for camera location and target.
4. bloom-district, overview and s3_bloom_morning: add cheap clutter (shed boxes, awnings, pipes) to the blockout, or at least a cold blue-grey tint and rust accents to match the reference; the two block faces are blank.
5. relief-hall / s3_relief_queue: the near-black dispenser at left spoils the frame. Nudge the camera right/back or drop `dispenser-4` (26, 8) and check its texture for the speckle; also shorten the hall or move the camera nearer the shutter end.
6. snakehead-fortress / s3_fortress_rite and s3_fortress_following: change the cold white skylight and cream floor to a dark floor and lantern light; lower exposure by about 1.5 EV and warm the tint. Move the `partition` boxes out of frame for following.
7. salvage-settlement / s3_settlement_raid: the laundry line covers the frame and the sky is flat blue-grey. Pull the camera back or shift the laundry so the floodlight truck shows; apply the dusk amber world and a horizon strip.
8. snakehead-fortress / s3_fortress_bench and s3_fortress_workshop: pull the cameras back about 1 m so the bench, lamp and names board are identifiable; drop the exposure on the lit parts.

### dr-tox-finale

1. central-hub / s3_hub_door: the frame is shattered triangles. Check the hub-door model (flipped normals or a self-intersecting mesh) and the glass proxy at the camera. Smallest change: render this scene with the box proxy for hub-door (drop it from --models for this scene) and, in the build file, move the camera so it is not within 0.5 m of the glass piece.
2. central-hub / overview and s3_hub_gallery, s3_wall_outside: the exposure is too high and the mood is wrong. Driver: lower the central-hub EV by about 1.5 and the tint towards teal, so the floor is not near white. Build file: add a hub-floor material of dark steel (the grate disc is flat), and put the two air-handler models inside the drum footprint (about 3 m from centre) as the notes describe.
3. final-arcology / all scenes: rebuild what the viewer sees. Smallest change: give the plinth overview a camera that looks at the atrium glass at an angle, set glass alpha 0.25 on the wall so the lit atrium shows, and put the shanty-shelter and cistern models in the foreground. The scene tiles need a subject: s3_atrium_inside should look through the cracked panel at the corridor, not at its face (move look_at 6 m to the side of the panel).
4. final-arcology / s3_arcology_plinth: the vent is a bare tan box. Apply the proposed fix to the exhaust-vent size and rebuild the model (ComfyUI ran out of memory), and move the camera down and further back so that shanties and the vent bank show.
5. snakehead-overrun / s3_overrun_after: apply the already proposed look_at [0, 15, 6] so that the hall and lectern show, not the stair box.
6. the-march / s3_perimeter_breach: the camera looks at an unreadable corner. Change the look_at to the atrium glass above the plinth gate, and aim the camera up at it from the plain.
7. central-hub / s3_hub_core, s3_reset_heart, s3_first_word_core: apply the proposed core-table (box 1.6 x 0.8 x 0.9 at [2.5, -2.3, 0.45], steel) so the balance and lamp stand on something, and lower the near-white floor (driver EV or a dark floor material).
8. the-march / s3_march_camp, overview: ground is blown to near white and empty. Lower the EV by 0.7, put shanty-shelter models and tents on the road side and a second handcart in view, and for the overview move the water-tower in front of the camera.

### dr-tox-altrulan

1. metabolic-city, overview and s3_city_gate: the room is empty. Smallest change: add roots/vine ribs and a stone arch plus the plaque slab as blockout pieces (or at least open the glass vault ribs) to the build file, and give the `fungus-lamp` proxies a bright cyan emissive so the fungus shelf reads. Raise `overview_world` saturation toward green-gold.
2. glass-mountains, s3_mountains_climb: camera at [0, 8, 1.8] looking at [0, 24, 30] shows only a flat slab. Smallest change: put a vine-node or root-ladder model strip on the face (or add `vine-node` props along it), and tilt look_at up so the glass window grid is in frame.
3. light-bringers-shrine, s3_shrine_drum: the tile is empty. Smallest change: aim `look_at` at the altar and scripture ring, e.g. `[-10, -5, 2]` to about `[-6, -2, 1.6]`, and keep the scripture ring in the blockout for this scene.
4. light-bringers-shrine, s3_shrine_door: the camera cuts the door off. Smallest change: lower look_at z to about 3.0 and move the camera back a metre so the door, plate and halo slab are all in frame.
5. light-bringers-shrine, s3_end_kept: the tile reads as a blown-out grey void. Smallest change: lower the camera to z 21 inside the wall (the lasting fix from the refinement notes, `outer-wall` as an open ring) and drop the exposure about 1 EV.
6. snakehead-holy-site, s3_end_last_toad and s3_cave_store: near-black, and toad-jar boxes float. Smallest change: apply the proposed `toad-jar` location z of 1.03, and add about +1 EV to s3_end_last_toad in the rig.
7. snakehead-holy-site, s3_cave_corridor: flat beige box. Smallest change: add a relief-free rock/stone texture preset to the corridor walls (the G8 repeat-pattern failure) and warm the lamp's falloff; no figure relief should be added.
8. glass-mountains, overview and s3_mountains_foot: towers are flat slabs. Smallest change: apply the proposed `look_at` [0, 24, 40] for s3_mountains_foot, and raise the glass alpha or add a window-grid material so the towers read as glass.

### stuffed-ones

1. car-interior / a1_car: windscreen and side windows are a white wall, so the road and pines never appear. Give the windscreen piece an emissive or sky-textured plane (a bright pale road-and-forest image or a `sky` piece with warm light) and lower the seats to a cushion shape; the build file diff is to unhide the sky piece behind the windscreen (or set the world colour bright). Driver side: let the car use a bright world.
2. labyrinth / a5_labyrinth: the tile is a blurred corridor ending in black. Change `camera` to look into one of the rooms (a doorway lit warm) from a position 1.5 m back, and give the wall pieces the wallpaper preset; at the driver, raise the exposure and add a warm emissive in the far room so the end is not black.
3. creek-trail / a3_trail_creek: no water or canopy. Add a water plane piece (flat teal, lower than the path) at the bend in frame and aim the camera at the pool and fallen log (`look_at` toward [4.5, 122, 0.4]); in the driver give the ground the gravel preset and the world a green-tinted sky.
4. overlook-trail and ridge-path (both): flat grey backdrop instead of sky and valley. The notes say the valley/ridge are hidden `sky` pieces; unhide or textured gradient them in the driver's world (warm sunset gradient for the overlook, pale overcast white for the ridge) and add the rock outcrop with a rock preset. A pale world colour alone would change both from POOR toward OK.
5. cabin-living-room: ten tiles are near duplicates of a chair, table and blue window rectangle. Give the room its dark log walls and the tall shelf wall at the east, and replace the flat blue window rectangles with a bright emissive window; in the build file `a3_smell` camera should look at the chair with the rabbit (move it closer, lower the floating panel).
6. cabin-kitchen: the overview shows a bare white block where the lower cabinets, fridge and sink stand. Add cabinet front detail (door panels) and darken the wall to log brown, drop overview exposure by about 1.2 EV to match the dim reference; the a5_kitchen_bear pendant shade is oversized, move the camera back 0.8 m.
7. porch-clearing / e_keeper_porch: two posts block the view. Move the camera 1.5 m toward the steps (off the post line) and aim at the drive; a build-file diff is `camera.position` x +1.5 and `look_at` toward the drive.
8. upstairs-hall / c11_cupboard_shut and b8_the_door: the first is empty amber, the second is only a door plane. Move the cupboard camera to look out through the open door crack (add a lit gap) and give the door a visible handle and a dark gap beneath; upstairs-hall overview window is blown out, lower the window emission about 1.5 EV, and replace the round rag-rug with a long runner (or scale it flat) in the hall.

### missing-campsites

1. other-entrance / other_entrance and past_the_window: the booth, the whole subject, is out of frame or tiny in the distance. Aim the camera at the booth: look_at near the booth centre (about [booth_x, booth_y, 1.3]) and bring the camera within about 6 m. Build-file diff to /scenes/other_entrance/camera and /scenes/past_the_window/camera; confirm against the booth prop location.
2. creek-trail / creek_trail: replace the corridor with the reference view: lower the camera over a wide gravel bar, widen the boxes/walls so the creek bend and boulder show, and shorten the 40 m look. Proposed: camera [-140, 4.5, 1.65] with look_at to the creek bend (about [-110, -2, 0.5]) and move the two green slab pieces back by about 15 m; add a water material to the creek.
3. other-side-sites / wrong_forest: apply the already proposed diff (look_at [8, 12, 4]) and bring the five tents, table, boulder and stump into view: raise the camera to about [0, -10, 1.6] with a 20 mm lens and scale up the tent proxies; the bicycle proxy at right should be dropped or hidden in this frame.
4. van-interior / drive_home: show the windscreen view: move the camera behind the seats at about driver eye height, look at the dash and screen, remove the white cabin walls colour (use dark red/brown) and make the seats read as seats; if the windscreen opening is meant to show the road, a plain light-blue emissive plane beyond it would stand in for the road.
5. stairwell / mothers_door: the tile shows only a wall corner. Turn the camera to face Agnes's door: change look_at toward the door piece (check the door location in the build file) and add a lamp near the landing for the warm bulb.
6. gravel-clearing / gravel_morning and overview: raise exposure (overview_ev -1.7 and scene -2.0 read as very dark/grey) by about +1 EV and move the tent, table and ring props nearer the camera so they read; the road is not visible, so the road strip should be extended to a vanishing point between the forest boxes.
7. loop-road overview and tam-flat overview: both near black; raise overview_ev by about +1.5 EV (loop-road) and +1.0 EV (tam-flat), and for tam-flat lower home_apartment from -2.7 to about -3.5 EV, which currently reads washed out.
8. fire-ring / campfire_night1 and campfire_night2: the two tiles are near-duplicates showing only the ring. Move night2's camera to the chairs side (for example from [3.5, 1.5, 1.2] looking at the ring) so chairs and logs are in frame, and add a small emissive flame piece in the ring for light; reduce the gravel plate brightness (overview_ev +2.4 is too high).

### endless-temple

1. deep-desert / all: palette is dark grey, reference is bleached noon. Raise the world to a cream-gold sky and sand base colour (world strength and sky colour in the build file), or tell the driver to render the bleached-noon scenes with a warm sun and higher exposure.
2. pantry / s3_pantry_c1, overview: shelves empty. Add specimen-jar rows (instanced amber boxes or cylinders, 8-10 per shelf, emissive amber) plus stove and table blockouts; smallest change is an instance array of `specimen-jar` along the shelf pieces.
3. silver-dunes / s3_moonlit_dunes: add a pale moon disc (emissive sphere, sky side) and raise the sand colour to silver-blue; widen the purple vine lines. s3_dunes_day and s3_cairns: grey sky and sand need a white sun and warm sand.
4. abyss-edge / overview, s3_abyss_dream: no cliff face or cairn. Add a cairn of stacked flat discs (3-4) on the ledge and a dark cliff wall behind; point the camera to include them; add a bright rim line.
5. father-camp / s3_father_walk and deep-desert / s3_herd_sighting: frames are empty haze. Add a distant dune ridge or lit horizon line to the set (or a camera that sees the herd marker off-stage as light dust), otherwise treat as known blank frames.
6. unlit-gallery / s3_unlit_gallery: lights are far too warm and bright. Cut the shelf spot colour to a cold blue and drop exposure by about 2 EV; restore the candle as the only warm source.
7. elaris-room / s3_room_morning: camera does not frame the bed or the sunbeam. Move the scene camera back to the overview's eye (about 0, -2.2, 1.5) looking at the bed and add the floor beam decal.
8. clerk-office / s3_hollin_choice: window is a black slab. Give the window piece an emissive lightning-white colour or a spot light aimed at the chair so the lightning scene is visible.

### lord-of-the-sea

1. company-lane / s-company-lane: the buoys are specks and the fleet is invisible. Move the scene camera to about y -560 (the first buoy about 25 m ahead), height 3, look at the buoy line, as in the reference. The driver could also scale company-buoy x1.5.
2. lamplit-strait / s-lamplit-strait: the east headland box blocks the frame. Move the camera and look_at so the strait shows between the headlands (about x 20 and look_at toward y 80), or lower the `headland-east` height at the near end. Add a visible lighthouse silhouette (a taller cylinder with a lit top) on the far headland as a build-file prop.
3. boat-deck / s-deck-dinghy: the tile shows the dinghy from outside. Drop the camera to eye height on the deck (z about 1.7), near the rail, looking at the dinghy and the sea, as in the reference. Raise the `show_sky` pieces (headland-far and beach-far) so that they are in view.
4. spice-mouth / s-spice-mouth: move the camera to the left of the warehouse, nearer the quay (about [-8, -4, 2.2]), and look at the pay pavilion with the stair and the water in frame. Lower the warehouse box saturation in the driver (it is a pure orange mass).
5. home-reach-beach / s-tideline-final: reduce the exposure (rig EV 2.0 to about 1.0), since the background is blown out to cream. Also add the rock headland at the left as a box blockout if the author allows it.
6. counting-house / s-counting-house, s-the-cup: the white back wall panel is blown out. Lower the emissive or exposure of the `bookshelves` material (the driver rig EV +0.9 could go to about -0.3), and give the book wall a dark brown tint with small light boxes.
7. salt-steps / s-salt-steps: pull the camera back or turn it toward the sea edge and hut so that the turquoise water and the hut are in frame. The hut is cut by the frame edge now.
8. boat-cabin / s-cabin-princess: the door is a white slab. Add a lower-exposure material to the door piece or reduce its light; and a porthole disc light would match the reference.

### heartstream

1. heart-atrium / s3_heart: camera points at the floor and misses the columns. Change the scene's camera pitch to about level and look_at toward the far wall at height 6-8 so the column wall and top light fill the frame; or raise the driver overview and s3_heart look_at z.
2. beast-hold / s3_hold, s3_hold_turn: no glow and no shape. Add a driver-only warm red area light or emissive disc above the sphere (build-file diff: a light entry at the top of the hold), and raise the world to pink-lavender instead of grey; frame the hook large (camera nearer by 3 m).
3. bloodstream / s3_river, s3_bank_years_on: river not visible. Lower the camera pitch and raise the point of view (for example z 4-5 looking down-river) so the water strip and pool are in frame; give the river piece a brighter emissive tint.
4. pulse-wall-chamber / both scenes: black corners round the disc and identical tiles. Make the disc piece fill or replace the black frame (build-file diff: disc as an arch or add a rounded mouth), and pull the s3_wall_at_night camera back 3 m so hooks and the lamp show.
5. delta / s3_delta: raft seen from behind as a black blob and a stray pale rectangle. Move the camera to the side or in front of the raft, and check which piece is the pale patch (probably a marker or boat deck); recolour or remove.
6. beast-hold / bloodstream / heart-atrium / marrow-caverns: all feel flat because every wall is one plane colour. In the driver, add the planned plaster/grime preset to wall and floor pieces of these places (DRESS_NOTES says P5 specials are not done: crimson, marrow-*, muscle, tissue-pink, membrane-*).
7. marrow-caverns / s3_marrow, s3_lamps: props tiny and the wall mass empty. Move the cameras 4-5 m closer to the mark stone and the sleeping pod, and put a warm orange point light at each lamp (build-file diff: light colour [1.0, 0.55, 0.2]) to match the reference's contrast.
8. elders-cavern / s3_recognition: bench not in frame and the orb is peach. Turn the camera about 20 degrees toward the bench side; set the orb's emissive colour to a saturated red.

### lira-calyx

1. harvest-terrace / b3-midlander and overview: the world is a washed-out flat plane. Driver: cut the overview EV (the rig has +0.0 and the scene -2.1; the haze reads as a fog layer), set a sky gradient and a darker hill mass; build file: add two long tall wedge or box masses for the valley walls at the left and right and a blue-teal plane for the river (the reference's cyan river), so the terrace reads as sitting on a cliff.
2. harvester-ridge / b2-hearing: the outcrop is oversized and hides the rig. Build file: scale the `outcrop` sphere down (roughly a third) or move it toward the rig side; driver: move the scene camera up and left so the rig and the outcrop are both in frame (camera 3 to 4 m higher, looking toward the shelf).
3. spore-weaver-valley / b1-valley: floor and walls are far too bright and the white panels are distracting. Driver: drop the exposure about 2 EV for this scene and give the white rectangle proxies a darker material (or hide them in the overview); build file: add a few thin cyan emissive vertical strips on the dead-tree proxies so the pulse reads.
4. corporate-lab / b2-lab: room is dim and the case tables are tiny. Driver: raise the exposure (the rig has -3.5 EV, which makes the white lab dark grey; try -1.5); build file: scale the `table`/case proxies up about 3x to match the reference tables, and move the camera so a row of them fills the foreground.
5. hollin-terrace / end-errata: the brown post splits the frame in front of the camera. Build file: move the camera 2 to 3 m sideways (or the post to the side) so the shuttered village and lantern path show. Also hollin b4-terraces: raise the camera to see the tier pieces (the tiers are the main subject of the scene).
6. shear-tunnel / b4-collapse: not a collapse. Build file or driver: darken the lilac fill, add rubble heaps (reuse the `rubble-heap-*` pieces) in the frame, and tint the light toward the dim warm of the other tunnel tiles.
7. small-room / end-in-time and end-written: window is a blown white rectangle. Driver: lower the window emission or the exposure in these two scenes about 1.5 EV so the frame shows the wall, and add the shutter slats (dark bars over the panel) in the build file. Also place the bed and chair in view in b3-hiding.
8. cinder-reach-archive / b2-archive: the camera is low and the frame is mostly floor. Build file: raise the camera about 0.8 m and tilt up a little so the skylight panels and the case show; add the `cabinet` runs along the side walls so the hall has the reference's long drawer walls.

### people-of-the-bark

1. the-branch / c4_branch and the overview: the world is a dark navy void and the branch a plain grey cylinder. Smallest change: give the world a bright sky colour or gradient (rig-level world tint, a light blue around 0.45, 0.65, 0.9) and raise exposure to match, then colour the branch dark brown. The author could also add a knot piece (a dark sphere ~2x the branch radius sunk into the top) at the position the reference shows it.
2. shadow-edge / c6_edge and overview: the scene does not show a wall or a curved shadow. Smallest change: add a large vertical bark-coloured wall panel behind the ridge pieces in the build file; or aim the overview camera at an angle (about 15 degrees off axis) so the ridges read as a wall; move the shadow-casting light so the terminator crosses the frame diagonally. Add the 12 stake props in a visible row at the base, in front of the camera, so they read in the frame.
3. highridge-square / c3_thumb: the frame is a featureless brown block. Smallest change: pull the camera back about 3x and aim it at the plaza centre where the thumb-count props (drums, rope) sit, or check that the scene's look_at points at a prop that exists.
4. highridge-square / overview and c5_count: the plaza is a bare slab. Smallest change: add a plaza-floor stone material or a cobble-pattern override (render-time dress) and put the dwelling/hut models at the corners as in the reference. Raise the camera and tilt it down so the plaza reads as a tabletop plateau.
5. first-ring-temple / c2_temple: the top third of the frame is blank. Smallest change: pitch the camera down about 8 to 10 degrees, or raise `look_at` z, so the altar and scroll panel are centred.
6. lowridge / c2_sorrel_wall: the subject is a blank cream square. Smallest change: apply a render-time marks/plaster dress to `sorrels-wall`, or reduce its albedo so it stops reading as a white card. Also darken the wall so the lamp glow separates.
7. backyard / overview and c7_backyard: day reference vs a dusk render, and the swing is missing. Smallest change: a render-time sky colour (light blue) and raise `overview_ev` toward 0; check that the garden-swing prop is inside the frame (it is the fitted 1.4 x 0.6 x 2.0 m model, so it should be near the right edge of the overview) or move the overview camera right by about 3 m.
8. bark-face / c6_ring and c6_shadow: c6_ring is flat pink and c6_shadow a flat grey with no light structure. Smallest change: lower the fill or exposure on c6_ring (it is about 1 EV too bright), and raise the lantern energy on c6_shadow so the warm lamps read against the dark wall as they do in c6_stand.

### behind-the-peephole

1. river-wall / end_open_door: tile is empty grey. Move look_at to the fourth-floor window of the facade slab (aim lower, or lower the z from 16.5 toward the dark window's actual z) and give the facade slab a darker brick world; if the facade is out of frame, move the camera nearer. Proposed diff: /scenes/end_open_door/camera/look_at to the window centre once its z is read from the facade piece.
2. river-wall / overview: add fog (world mist or volume) and a cobble colour on the quay; the sky is the world colour, set it to the reference's grey-white and the ground darker brown.
3. back-stair / n3_stairwell and n6_stairwell: camera sees only a step block in an orange shaft. Pull the camera back or raise it to see the chute box and the corridor, and set the wall colour to dark brick-brown (reference) in the build file instead of orange; driver: lower the +1.6 EV.
4. back-stair: give n6_stairwell a different framing (toward the back-office door at the corridor's end) so the two scenes differ.
5. valet-passage / end_under_door: cap the exposure (rig EV +10.9) or replace the single under-door strip with a weaker fill so the sliver does not bloom; driver rig change.
6. lobby: darken the floor (marble white to mid grey-green, roughness up) and add a dim warm fill; make dawn_lobby face the chandelier (it is in the build but outside the frame at look_at [-7, 0.5, 0.5]).
7. back-office: lower the window emission or add a pane grid; recolour the wainscot dark red-brown; swap the tall cabinet box for the file/safe model if one exists.
8. staff-alley: add the door, lamp post and brick tint to the walls; at minimum darken the orange to brick brown.

### wrymwretch

1. seabed / s_seabed and overview: frame is a flat teal wall. Move the overview and s_seabed look_at so the monolith mound and ledges are in frame (monolith is not in this view per the notes); raise cool-blue contrast, add the monolith box in view and darken the fog colour.
2. sky-above-realms / overview, s_first_light, s_end_architect: grey flat sky and a tiny shard. Overview: lower the camera and aim at the slab group as s_end_dormant does; set the world colour to near black with a star texture; enlarge the light cube. Suggested look_at for s_end_dormant `[0, 40, 3]` is already proposed.
3. rim-of-wrymreach / s_rim and s_rim_ambush: near empty plain. Move cameras to see the ribs and tent ring (for s_rim aim at [0, -10, 4]; for s_rim_ambush lower to y -25 and look at the camp ring), and give the rim light a warm tint.
4. duskbane-underworld / s_forbidden_chamber: maroon gradient. Camera [0,5,3.5] looks at a surface inside the chamber's near wall or pedestal; move the camera to y 2 or pull back, aim at the pedestal [0, 15.5, 1.2] after checking the wall or door box is not between, and add a candle light near the pedestal.
5. galewing-sky-city / s_cloud_platform: camera shows the platform as grey ground. Raise the world colour to a dark sky with stars and clouds, or move look_at toward the crystal and add a point light; at least tint the platform for contrast.
6. astral-expanse / sky and s_battle_unwriter: set the world to black with star points (or a night-sky HDRI) in the driver; make the s_battle_unwriter plane white, strong sun, to match the note.
7. western-groves and ranger-outpost: re-colour the grading to the reference (blue-white moonlight with warm accents; reduce the saturated green wash in western-groves; darken the palisade to a night-blue in ranger-outpost and lower exposure). Driver-side rig change: world colour and key-light colour only.
8. bone-choir / s_empty_saddle: the saddle is hidden behind the pillar. Shift the camera [4, -3.5, 3.2] a metre left or raise it to 5 so the saddle prop and the pale rib are both in view.

### man-eater

1. truck-cab / n3_glovebox and overview: cab is unreadable. Raise the scene EV by about +1.5 and pull the n3 camera back 0.4 m with look_at on the glovebox door; add the letters as light slabs on the bench. Driver-side: move the overview camera to the passenger side facing the dashboard so wheel, dash and glovebox are in one view.
2. perimeter / e_tree_line: trees fill the frame and look like toys. Move the camera to about 60 m from the tree line (or lens 24 mm) so the line reads as a band; add a row of 20 narrow cones as a dark ridge in the overview and a fence line of thin posts (build-file prop diff for the author).
3. perimeter / n7_perimeter and n7_set_down: near-empty snow. Add a low distant fence-post row near the wire and move the look_at off the 400 m point to about 40 m so the snow and wire read.
4. rec-room / d1_rec_room: chairs are cubes. Swap the box proxies for a chair model (or flatten to seat plus back plates in the build file) and add the hanging bulb as a lit point so the pendant light reads.
5. mail-room / overview and d3_mail_room: replace the blank white shelf board with a dark grid of cubby boxes (build-file diff) so the shelves read.
6. boiler-room / d4_duty_boiler and overview: lower the rig EV for the overview (about -2) and tint the floor darker/teal; add the firebox lights as small orange emissives so it reads like the reference mood.
7. sams-office / overview, d5_sam_office, n4_office: the lamp is a cone and the tiles are blank walls. Reframe d5 on the desk top (camera 1 m back, look_at the lamp); swap the cone for a small domed shade on a post (author diff).
8. bunk-room: n2_door to n6_door and n7_door are five near-identical tiles; change the camera distance or angle per scene so each tile shows a different part of the door (card, lock, hinge); and give the overview beds a lighter blanket-coloured top.

## Report back

Per game: locations fixed (before/after sheet), locations that need a build-file diff (proposed in the notes), models replaced or dropped, GPU hours, branch and commit. Anything that needs the author goes first.