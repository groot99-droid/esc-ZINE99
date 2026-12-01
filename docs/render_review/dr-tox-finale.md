GAME: dr-tox-finale  GOOD 0 / OK 3 / POOR 2

location | rating | one-line verdict
--- | --- | ---
central-hub | POOR | Overview is a pale empty room with a glass veil; no lit drum machine, grating or dark industrial mood; s3_hub_door is a frame of shattered triangles.
clinical-suite | OK | Chairs along window, booth at far end match the reference layout; amber/peach box room with no city or concrete mood.
final-arcology | POOR | Grey slabs; reference (glass wall, lit atrium, louvred vent, shanties) not recognisable; tiles show wall faces and a bare floor.
snakehead-overrun | OK | Best match: lit hall at end of corridor, cots, lamp light, ceiling light panel; walls lack painted marks; s3_overrun_after is a grey box.
the-march | OK | Road, gate and one small prop set read; no towers, camp or water tower in overview; several tiles good.

Findings (OK and POOR locations)

central-hub (POOR)
- Layout and light: the reference is a dark teal industrial hall with a lit glass drum and machinery, an amber lamp, grating and a switchboard. The overview is a bright pale-grey empty room: one glass slab, a door-like slab and two air-handler models far off. The drum reads as a veil, not a cylinder. Palette is cool grey, not dark teal, and nothing inside the glass is lit.
- s3_hub_door: the frame is a field of shattered, spiky grey and white triangles. It looks like broken geometry (a model or its normals/z-fighting seen at close range, or a glass or door proxy intersecting). It does not read as a door and is a serious defect. The notes only say "one flat colour", so this is new since the model re-render.
- s3_hub_gallery: pale, washed out (nearly white floor), a glass slab, the door model and a bright disc. Reads as an empty white room. Not the dark gallery of the note.
- s3_hub_core / s3_reset_heart / s3_first_word_core: balance-scale and work-lamp models read well and at believable size, with a good dark mood in reset_heart and first_word_core. In all three the balance and lamp hover over a bare floor; the build has no table (the notes' proposed core-table is not applied). In hub_core the floor is blown near white. Nothing amber lights the frame as the note asks; lighting is a cold white spot.
- s3_green_core: green fill with the balance in the foreground and the door and discs behind. It matches "green, nothing amber". The foreground balance is cropped and very large.
- s3_wall_outside: bright and pale, with glass slabs and the door model at left. The note says a breached wall and the gallery. Reads as an empty white room and carries no sense of hard light between the two sides.

clinical-suite (OK)
- Overview: chairs in a row along the long wall, the booth at the far end and the printer column at far right. This matches the reference arrangement. Chair models read at a believable size. The floor and ceiling are peach and the walls grey-lavender, so the palette is milky rather than the dark concrete with amber pools and a dusk skyline. The window wall is a flat grey wall with no skyline.
- s3_clinical_suite: three chairs with an IV stand and the booth at right edge. Good. The booth is cropped at the right edge and Sela Mor's rack is not in frame. The floor is flat and bright.
- s3_suite_printer: the printer-column model fills the frame, dark and detailed, on a flat pale wall. It is the subject, but the plaque cannot be read at this size and the frame is very close.

final-arcology (POOR)
- Overview: grey boxes with a long light strip, three small barrels or crates at far left and a tan square (the vent). The reference's glass curtain wall with lit atrium and white stair, the louvred vent bank with the amber glow, and the shanties are not readable. Everything is the same grey, flat, low contrast, with no teal-grey sky.
- s3_atrium_inside: a large grey panel (the cracked-panel proxy) over a grey wall. No crack, no clean air, nothing in frame to say it is an atrium. Reads as an empty grey frame. atrium-glass-panel is still a box proxy.
- s3_atrium_after: a grey wall and floor with one small dark thin object (an iv-stand-like shape) in the middle distance. Nothing says "the let-in sitting on clean stone". Mostly empty.
- s3_arcology_plinth: the tan vent box (exhaust-vent, still a proxy) sits on a grey slab and two small dark cistern shapes at the bottom edge. The shanties and cistern are not the subject, and the frame is mostly flat grey.

snakehead-overrun (OK)
- Overview and s3_overrun_hall: the corridor opening with a bright ceiling panel, a pale circular disc (the breach) with a tan stair box and lectern at its foot, and four cots lit by amber lamps on a dark floor. This matches the reference's composition (corridor into a lit hall, panel at the end, cots both sides). The corridor walls are not in frame, there is no rock cavern, no painted marks, no barrel or benches; the breach reads as a flat disc.
- s3_overrun_after: the frame is the grey stair box under a pale disc. This is the known look_at-inside-breach-stair issue. It reads as a block, and the lectern and icon cannot be seen. The proposed look_at [0, 15, 6] is not applied.
- s3_snakehead_bench: the bench with a large detailed tray and jars reads as a bench and is in believable scale. At the left, a model with an arched frame holds a small figure-like object (a pale upright form on a stand, plausibly the icon-lightbox, or something on the rite-jar-rack). It reads as a small figure shape. Check on the model itself.
- s3_snakehead_resin: the locker model with padlock on a pale wall. Good and clearly the subject, and the lamp is absent (grey light).

the-march (OK)
- Overview: the wide plinth slab with a gate carrying concentric rings, a road fan to it, and one banner at the gate. The reference's four towers, camp and water tower are not present (known). The sky and ground share the same pale grey-green, which is in the right colour family but flat. The tents and carts are not visible at this distance.
- s3_station_attack: the water-tower model with the kiosk or shield barricade at its foot, against a flat pale background, reads very well. Ground is near white (blown).
- s3_station_after: the kiosk model fills the frame, with part of the tower at right. Detailed and sensible. The CRT screen cannot be read.
- s3_march_camp: the handcart and a crate with a pale grey block in the distance on a nearly white plain. Too empty. Copier and camp tents are missing; the plain is blown and flat.
- s3_march_eve: dark, with a warm pool of light on a crate and the plinth block (tan) top right. Good mood, though the "blades handed from a crate" is a single crate and nothing else is visible.
- s3_march_road: the banner and handcart on a dark road toward the ring gate. A good composition and the closest to the reference.
- s3_march_front: the banner fills the frame, slab behind with rings. The banner is fine but oversized in the frame. Floodlit perimeter not in view.
- s3_perimeter_breach: pale angular planes with a dark corner (the camera looks into a corner or a ceiling). It does not show glass cracking or hard light, and no subject is readable. Treat as a probable bad framing.
- s3_peace_plain: wide view with two floodlight masts (models) and a banner, the plinth with rings at the back. Reads as intended; the ring of hard light is visible as the gate rings.

Top fixes
1. central-hub / s3_hub_door: the frame is shattered triangles. Check the hub-door model (flipped normals or a self-intersecting mesh) and the glass proxy at the camera. Smallest change: render this scene with the box proxy for hub-door (drop it from --models for this scene) and, in the build file, move the camera so it is not within 0.5 m of the glass piece.
2. central-hub / overview and s3_hub_gallery, s3_wall_outside: the exposure is too high and the mood is wrong. Driver: lower the central-hub EV by about 1.5 and the tint towards teal, so the floor is not near white. Build file: add a hub-floor material of dark steel (the grate disc is flat), and put the two air-handler models inside the drum footprint (about 3 m from centre) as the notes describe.
3. final-arcology / all scenes: rebuild what the viewer sees. Smallest change: give the plinth overview a camera that looks at the atrium glass at an angle, set glass alpha 0.25 on the wall so the lit atrium shows, and put the shanty-shelter and cistern models in the foreground. The scene tiles need a subject: s3_atrium_inside should look through the cracked panel at the corridor, not at its face (move look_at 6 m to the side of the panel).
4. final-arcology / s3_arcology_plinth: the vent is a bare tan box. Apply the proposed fix to the exhaust-vent size and rebuild the model (ComfyUI ran out of memory), and move the camera down and further back so that shanties and the vent bank show.
5. snakehead-overrun / s3_overrun_after: apply the already proposed look_at [0, 15, 6] so that the hall and lectern show, not the stair box.
6. the-march / s3_perimeter_breach: the camera looks at an unreadable corner. Change the look_at to the atrium glass above the plinth gate, and aim the camera up at it from the plain.
7. central-hub / s3_hub_core, s3_reset_heart, s3_first_word_core: apply the proposed core-table (box 1.6 x 0.8 x 0.9 at [2.5, -2.3, 0.45], steel) so the balance and lamp stand on something, and lower the near-white floor (driver EV or a dark floor material).
8. the-march / s3_march_camp, overview: ground is blown to near white and empty. Lower the EV by 0.7, put shanty-shelter models and tents on the road side and a second handcart in view, and for the overview move the water-tower in front of the camera.

Content-rule check: no people or creatures found in any tile and nothing gory, but in central-hub's neighbour snakehead-overrun / s3_snakehead_bench the pale upright form on the arched stand (left) may read as a small figure; check it on the model (no cause for the Man Eater rule, as this game has none).
