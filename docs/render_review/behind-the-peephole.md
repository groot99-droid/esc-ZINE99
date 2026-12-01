GAME: behind-the-peephole  GOOD 1 / OK 4 / POOR 2

| location | rating | one-line verdict |
| --- | --- | --- |
| office | GOOD | Desk, green lamp, bell board, cork board, safe, phone, coat stand all read; teal and brighter than the olive reference, shelves wall missing |
| lobby | OK | Green hall, revolving door, desk and floor bands present; blown-white glossy floor, no marble or chandelier in scene tiles, cones for pillars |
| back-office | OK | Green wall, window, safe, coat stand, desk right; orange-brown flat wainscot, plain box stands for the tall cabinet/file chest, window blown |
| staff-alley | OK | Long narrow alley with lamp light, right proportions; flat orange walls, no doors, fire escape, lamp post, cobbles or rain |
| valet-passage | OK | Green corridor with door row and sconces matches; much brighter than the reference; end_under_door is blown out |
| back-stair | POOR | Does not read as the reference: orange box shaft, no brick, no stair rail, no light pools, no chute box visible |
| river-wall | POOR | Overview is slabs on grey void; end_open_door tile is empty grey sky over a brown strip, no building, no window |

## Findings (OK / POOR locations)

lobby
- overview and dawn_lobby: layout matches (revolving door left, desk right, floor bands, mezzanine rail at right) but floor is near-white and glossy and everything is lighter and flatter than the dark warm reference. The green cones are stand-ins for pillars/plants and read oddly. Chandelier only visible clipped at top of overview; absent in dawn_lobby, where the note says the chandelier is on.
- end_wrong_picture: door and two armchairs frame correctly; floor glare; large empty wall. The camera ends in the door by design (noted by the render author).
- end_sitter: tile is wholly the reception desk (good model, reads well) but the wall behind is a flat bare pink-brown panel; no officers or case props, which are people-adjacent and rightly absent.

back-office (n6_back_office and overview)
- Window is a blown white rectangle with no panes or frosted glass; the reference has a gridded, dim window. Wainscot is a saturated orange-brown unlike the dark red wood. The tall plain box beside the safe stands for a cabinet/file chest and reads as a cardboard box; the reference's tall safe cabinet, file drawers, clock and door at left are missing.
- Tile n6_back_office shows safe, coat stand, chair and lamp in frame; camera not blocked, but a large part of the frame is the coat stand edge in the foreground. Not black or blown apart from the window.

staff-alley (overview, n1_arrival)
- The two tiles are near-identical; subject (alley, bin, wall lamp) is in frame. Walls are uniform saturated orange with no brick, door, windows or balcony; the bright patch at the top is an untextured sky/opening. Right-hand lamp post, rain and wet cobbles absent. Floor shows one lamp glare streak. Tile shows the bell/door end poorly: no staff door visible.

valet-passage
- n1_passage and overview: corridor, door row, wainscot and sconces read like the reference; the render is far lighter than the near-black reference, and the right wall's doors are dark and hard to read. Sconces are plain boxes, doors lack the warm wood of the reference.
- end_under_door: the sliver under the door is blown out (white bloom filling the end of the corridor), as admitted in REFINEMENT_NOTES; reads as an open bright doorway, not a door-bottom gap. Left wall is correctly grey-green and dim.

back-stair
- overview: an angular stack of beige boxes (steps and chute box) in an orange shaft with a green wall; none of the reference's brick vault, iron rail, staircase on left, long corridor with lamps or the green newel. The chute box ("W" plate) is an unlabelled box.
- n3_stairwell / n6_stairwell: both tiles are identical, a narrow orange shaft with a single beige step block filling the lower half and a dark recess at the end. Camera fix (look_at z 13.3) clears the stair block but the composition still shows no lodge window, steam, chute or corridor. The two nights are indistinguishable. Exposure is +1.6 EV on flat walls, giving a washed orange.

river-wall
- overview: a brown slab and a dark glass-like panel with a lamp post and bollards on a grey quay; no cobbles, no brick building with windows, no fog, flat grey world colour for sky. Lamp post and bollards are the only matching elements and are right in kind.
- end_open_door: the camera looks up toward the fourth floor (look_at z 16.5) and shows only flat grey sky above a dark brown band. The facade, the dark window and the fog that the note needs are not in frame. Tile is effectively empty.

office (GOOD, minor)
- Shelving wall at left of reference is absent in the overview (only a white ladder shape in the morning tiles); walls are teal rather than olive and the room is lit brighter. n2_seventh_bell: bell board is correct and the window is a blown white parallelogram. n3_tea and n7_your_door show only door, coat stand and (n7) the lit brass rose: correct subjects. n1..n6_morning: eight near-identical tiles of the floor corner, safe and phone; the note says the chute hatch is open and pages go down it, which is not visible. Morning vs night tiles differ only by tone.

## Top fixes
1. river-wall / end_open_door: tile is empty grey. Move look_at to the fourth-floor window of the facade slab (aim lower, or lower the z from 16.5 toward the dark window's actual z) and give the facade slab a darker brick world; if the facade is out of frame, move the camera nearer. Proposed diff: /scenes/end_open_door/camera/look_at to the window centre once its z is read from the facade piece.
2. river-wall / overview: add fog (world mist or volume) and a cobble colour on the quay; the sky is the world colour, set it to the reference's grey-white and the ground darker brown.
3. back-stair / n3_stairwell and n6_stairwell: camera sees only a step block in an orange shaft. Pull the camera back or raise it to see the chute box and the corridor, and set the wall colour to dark brick-brown (reference) in the build file instead of orange; driver: lower the +1.6 EV.
4. back-stair: give n6_stairwell a different framing (toward the back-office door at the corridor's end) so the two scenes differ.
5. valet-passage / end_under_door: cap the exposure (rig EV +10.9) or replace the single under-door strip with a weaker fill so the sliver does not bloom; driver rig change.
6. lobby: darken the floor (marble white to mid grey-green, roughness up) and add a dim warm fill; make dawn_lobby face the chandelier (it is in the build but outside the frame at look_at [-7, 0.5, 0.5]).
7. back-office: lower the window emission or add a pane grid; recolour the wainscot dark red-brown; swap the tall cabinet box for the file/safe model if one exists.
8. staff-alley: add the door, lamp post and brick tint to the walls; at minimum darken the orange to brick brown.

## Content-rule check
No person, creature or figure imagery in any tile; nothing gory; no figure-like shapes in the models seen (safe, desk, coat stand, armchairs, bollards, lamp posts all read as objects).
