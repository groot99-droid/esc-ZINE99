# Dr. Tox: Altrulan: asset map for the web modules

174 code-drawn assets (`art.json`), read through `api.art` by id. Each module uses only its own
style's assets plus the shared ones listed for it; do not borrow another mode's art (one graphic style
per mode, `docs/graphic_styles.json`). Ids are stable and begin with the module key (the loading screen's
begin `title-`, `loading-` and `ending-`; the shared ones `chapter-` and `hud-`); the `row` in `art.json`
begins `<module> | ...`. Draw sizes are the intended on-screen sizes at a 1280 x 720 stage; every asset is
a vector and scales. Written from `art.json` at stage B; update it if an id changes.

## Loading screen and menu

Style: the game's own register (stelae, V-cut and gilded letters, sunk relief; not a mode style). 10 assets.

Endings in resolver order: `ending-the-stamp`, `ending-the-last-toad`, `ending-two-readings`, `ending-scripture-kept`. None is as written; each card leads with its cost. The breath line replaces the trilogy's monitor line: `loading-breath-still` at progress 0, `loading-breath-rising` by 0.5, `loading-breath-even` at 1.

| id | for | native | draw at |
| --- | --- | --- | --- |
| `ending-scripture-kept` | Ending: Scripture Kept | 1200x675 | menu ending cards, 360 to 600 px wide (fallback when no generated card) |
| `ending-the-last-toad` | Ending: The Last Toad | 1200x675 | menu ending cards, 360 to 600 px wide (fallback when no generated card) |
| `ending-the-stamp` | Ending: The Stamp | 1200x675 | menu ending cards, 360 to 600 px wide (fallback when no generated card) |
| `ending-two-readings` | Ending: Two Readings | 1200x675 | menu ending cards, 360 to 600 px wide (fallback when no generated card) |
| `loading-breath-even` | Loading line: the breath even, gilded | 1200x140 | full width, 70 to 140 px tall; still at progress 0, crossfade to rising by 0.5 and to even at 1 |
| `loading-breath-rising` | Loading line: the breath rising | 1200x140 | full width, 70 to 140 px tall; still at progress 0, crossfade to rising by 0.5 and to even at 1 |
| `loading-breath-still` | Loading line: the breath stilled | 1200x140 | full width, 70 to 140 px tall; still at progress 0, crossfade to rising by 0.5 and to even at 1 |
| `loading-mountains` | Loading backdrop: the Glass Mountains at dawn, seventh year | 1600x900 | covers the stage (object-fit: cover), under the still |
| `title-altrulan` | Title lettering: Dr. Tox: Altrulan | 1200x420 | full width of the loading screen, about 720 px wide |
| `title-episodes` | Episode strip: Rise, Fall and Finale played, Altrulan open | 1200x180 | menu header, 600 to 900 px wide |

## Shared (chapter cards and HUD)

Style: the game's own register (not a mode style). 27 assets.

DESIGN.md sections 12 and 14: there is no HUD meter on the 3D or 2D screens and none on 1D pages. The balance is read only in the pause menu's Book: show `hud-book-open` under 40 and `hud-book-ruled` at 40 or more (`hud-book-both` after she wrote both); `hud-readings` with `hud-readings-fill` laid at (28, 42) and cropped to balance / 60 is the optional menu gauge and must never show a number. The store: one `hud-toad-open` per open Toad with lulls, `hud-toad-empty` when spent, `hud-toad-last` or `hud-toad-last-broken`, and `hud-lull` / `hud-lull-spent` beads (32 in all, 6 under the seal) on `hud-store`. Greeting: `hud-word-hope` (hub_word hope) or `hud-word-breath` (silent); `hud-word-name` where the scripture holds the Name.

| id | for | native | draw at |
| --- | --- | --- | --- |
| `chapter-1` | Chapter I: The Cave | 1280x720 | full stage (1280 x 720) between scenes, or 320 to 480 px wide in the chapter menu |
| `chapter-2` | Chapter II: The Bells | 1280x720 | full stage (1280 x 720) between scenes, or 320 to 480 px wide in the chapter menu |
| `chapter-3` | Chapter III: The Breathing City | 1280x720 | full stage (1280 x 720) between scenes, or 320 to 480 px wide in the chapter menu |
| `chapter-4` | Chapter IV: The Mountain | 1280x720 | full stage (1280 x 720) between scenes, or 320 to 480 px wide in the chapter menu |
| `chapter-5` | Chapter V: The Shrine | 1280x720 | full stage (1280 x 720) between scenes, or 320 to 480 px wide in the chapter menu |
| `chapter-6` | Chapter VI: The Ascent | 1280x720 | full stage (1280 x 720) between scenes, or 320 to 480 px wide in the chapter menu |
| `hud-book-both` | The Book, open: two columns written | 360x240 | pause menu, 300 to 420 px wide |
| `hud-book-closed` | The Book, closed | 360x240 | pause menu, 300 to 420 px wide |
| `hud-book-open` | The Book, open: scripture (balance under 40) | 360x240 | pause menu, 300 to 420 px wide |
| `hud-book-ruled` | The Book, open: a second column faintly ruled (balance 40 or more) | 360x240 | pause menu, 300 to 420 px wide |
| `hud-caption` | Carved caption bar (blank) | 640x96 | 300 to 500 px wide, top left at a chapter's opening |
| `hud-caption-year` | Caption: The seventh year of the Breath | 640x96 | 300 to 500 px wide, top left at a chapter's opening |
| `hud-footprints` | The Ghost's wet footprints | 96x96 | 40 to 56 px, as a 3D hint |
| `hud-lull` | One lull (a bead of amber in a socket) | 48x48 | jars 40 to 64 px, beads 20 to 28 px; the shelf 360 to 600 px wide in the menu |
| `hud-lull-spent` | One lull spent (an empty socket) | 48x48 | jars 40 to 64 px, beads 20 to 28 px; the shelf 360 to 600 px wide in the menu |
| `hud-prompt` | Verb prompt tablet (blank) | 360x96 | about 240 px wide, centred low on the 3D stage; one verb laid over it in serif capitals |
| `hud-readings` | Readings: hers full, his groove to level (no number) | 480x72 | 300 to 480 px wide in the pause menu beside the Book; never with a number |
| `hud-readings-fill` | Readings: the Ghost's reading (groove fill) | 424x12 | 300 to 480 px wide in the pause menu beside the Book; never with a number |
| `hud-sign` | The Ghost's sign caption (blank, under his hands) | 560x96 | 360 to 520 px wide, low centre; his sign in lower case over the pale field |
| `hud-store` | The store's shelf: four places and the Last Toad's stand | 600x150 | jars 40 to 64 px, beads 20 to 28 px; the shelf 360 to 600 px wide in the menu |
| `hud-toad-empty` | The store: an open Toad, empty | 96x96 | jars 40 to 64 px, beads 20 to 28 px; the shelf 360 to 600 px wide in the menu |
| `hud-toad-last` | The store: the Last Toad, sealed | 96x96 | jars 40 to 64 px, beads 20 to 28 px; the shelf 360 to 600 px wide in the menu |
| `hud-toad-last-broken` | The store: the Last Toad, its seal broken | 96x96 | jars 40 to 64 px, beads 20 to 28 px; the shelf 360 to 600 px wide in the menu |
| `hud-toad-open` | The store: an open Toad (with lulls in it) | 96x96 | jars 40 to 64 px, beads 20 to 28 px; the shelf 360 to 600 px wide in the menu |
| `hud-word-breath` | The shrine's greeting: BREATH | 240x96 | 120 to 180 px wide where the greeting is shown |
| `hud-word-hope` | The shrine's greeting: HOPE | 240x96 | 120 to 180 px wide where the greeting is shown |
| `hud-word-name` | The Name: three empty rings, never said | 240x96 | 120 to 180 px wide where the greeting is shown |

## Root-way (2D, `rootway`)

Style: Carved stone frieze. 35 assets.

The band are faceless carved robe glyphs (no child is carved; Tove walks with her father off the frieze's line). Towers stand on the walking line at their foot; vine spans tie on at (10, 70) and (410, 70) of their own box; swap `rootway-vine-swollen` and `rootway-vine-slack` on the breath, and `rootway-breath-in` / `-out` in the upper register with them. A Still Mountain uses `rootway-tower-still` and `rootway-vine-dry`. A heard crack shows its `rootway-crack-*` panel in the upper register over the rest (Agathe `chair`, Bram `cough`, Lucan `stamp`, Zora `floodlight`, Iskra `chant`; others `blank`). Root-way 1 uses the `city` layers, Root-way 2 the `face` layers, `rootway-root-ladder`, `rootway-face-ledge` and `rootway-crown`. Shared: `hud-sign`.

| id | for | native | draw at |
| --- | --- | --- | --- |
| `rootway-border` | Root-way: the meander border (tiles) | 1280x80 | native (1280 x 80) at a 1280 x 720 stage; scale with the page |
| `rootway-breath-in` | Root-way: upper register, the in-breath | 320x72 | native (320 x 72) at a 1280 x 720 stage; scale with the page |
| `rootway-breath-out` | Root-way: upper register, the out-breath | 320x72 | native (320 x 72) at a 1280 x 720 stage; scale with the page |
| `rootway-city-far` | Root-way: the city, far layer (frieze ground) | 2560x720 | full stage height (720), tiled horizontally; far 0.2x, middle 0.5x, near 1.2x of the scroll |
| `rootway-city-mid` | Root-way: the city, middle layer (carved roofs) | 2560x720 | full stage height (720), tiled horizontally; far 0.2x, middle 0.5x, near 1.2x of the scroll |
| `rootway-city-near` | Root-way: the city, near layer (fronds) | 2560x720 | full stage height (720), tiled horizontally; far 0.2x, middle 0.5x, near 1.2x of the scroll |
| `rootway-crack-blank` | Root-way: crack panel, uncarved | 260x170 | native (260 x 170) at a 1280 x 720 stage; scale with the page |
| `rootway-crack-chair` | Root-way: crack panel, a chair that holds her (Agathe) | 260x170 | native (260 x 170) at a 1280 x 720 stage; scale with the page |
| `rootway-crack-chant` | Root-way: crack panel, a chant cut up by wind (Iskra) | 260x170 | native (260 x 170) at a 1280 x 720 stage; scale with the page |
| `rootway-crack-cough` | Root-way: crack panel, warm stale air (Bram) | 260x170 | native (260 x 170) at a 1280 x 720 stage; scale with the page |
| `rootway-crack-floodlight` | Root-way: crack panel, floodlight white and a line of shields (Zora) | 260x170 | native (260 x 170) at a 1280 x 720 stage; scale with the page |
| `rootway-crack-stamp` | Root-way: crack panel, a stamp and forms; a queue beyond glass (Lucan) | 260x170 | native (260 x 170) at a 1280 x 720 stage; scale with the page |
| `rootway-crown` | Root-way: the broken crown with its bell frame (the goal) | 560x400 | native (560 x 400) at a 1280 x 720 stage; scale with the page |
| `rootway-face-far` | Root-way: the Mountain's face, far layer | 2560x720 | full stage height (720), tiled horizontally; far 0.2x, middle 0.5x, near 1.2x of the scroll |
| `rootway-face-ledge` | Root-way: a ledge on the face | 360x120 | native (360 x 120) at a 1280 x 720 stage; scale with the page |
| `rootway-face-mid` | Root-way: the Mountain's face, middle layer (roots) | 2560x720 | full stage height (720), tiled horizontally; far 0.2x, middle 0.5x, near 1.2x of the scroll |
| `rootway-face-near` | Root-way: the Mountain's face, near layer (fronds) | 2560x720 | full stage height (720), tiled horizontally; far 0.2x, middle 0.5x, near 1.2x of the scroll |
| `rootway-footprints` | Root-way: the Ghost's wet footprints on a span | 200x60 | native (200 x 60) at a 1280 x 720 stage; scale with the page |
| `rootway-keeper` | Root-way: the keeper (walking) | 140x200 | about 140 px tall, feet on the walking line; one scale for the whole band |
| `rootway-keeper-brace` | Root-way: the keeper (bracing) | 140x200 | about 140 px tall, feet on the walking line; one scale for the whole band |
| `rootway-keeper-sit` | Root-way: the keeper (sitting at a rest) | 140x200 | about 140 px tall, feet on the walking line; one scale for the whole band |
| `rootway-ledge` | Root-way: a rest ledge | 320x96 | native (320 x 96) at a 1280 x 720 stage; scale with the page |
| `rootway-marker` | Root-way: the amber progress marker | 64x64 | native (64 x 64) at a 1280 x 720 stage; scale with the page |
| `rootway-node-brace` | Root-way: a vine node with the keeper's staff braced | 96x160 | native (96 x 160) at a 1280 x 720 stage; scale with the page |
| `rootway-pilgrim-a` | Root-way: a pilgrim (walking, upright) | 140x200 | about 140 px tall, feet on the walking line; one scale for the whole band |
| `rootway-pilgrim-b` | Root-way: a pilgrim (walking, hooded and bowed) | 140x200 | about 140 px tall, feet on the walking line; one scale for the whole band |
| `rootway-pilgrim-carry` | Root-way: a pilgrim carrying another | 150x200 | about 140 px tall, feet on the walking line; one scale for the whole band |
| `rootway-pilgrim-sit` | Root-way: a pilgrim (sitting at a rest) | 140x200 | about 140 px tall, feet on the walking line; one scale for the whole band |
| `rootway-pilgrim-slow` | Root-way: the slowest pilgrim (stooped, with a stick) | 140x200 | about 140 px tall, feet on the walking line; one scale for the whole band |
| `rootway-root-ladder` | Root-way: a ladder of roots up the face | 180x600 | native (180 x 600) at a 1280 x 720 stage; scale with the page |
| `rootway-tower-live` | Root-way: a Glass Mountain, breathing (pillar) | 220x720 | native (220 x 720) at a 1280 x 720 stage; scale with the page |
| `rootway-tower-still` | Root-way: a Still Mountain (dry, broken floors) | 220x720 | native (220 x 720) at a 1280 x 720 stage; scale with the page |
| `rootway-vine-dry` | Root-way: a dry span (a Still Mountain's) | 420x240 | native (420 x 240) at a 1280 x 720 stage; scale with the page |
| `rootway-vine-slack` | Root-way: a vine span, slack (out-breath) | 420x240 | native (420 x 240) at a 1280 x 720 stage; scale with the page |
| `rootway-vine-swollen` | Root-way: a vine span, swollen into a bridge (in-breath) | 420x240 | native (420 x 240) at a 1280 x 720 stage; scale with the page |

## Fresco walk (2D, `fresco`)

Style: Buon fresco on cracked plaster. 41 assets.

Fresco 1 hangs `demons`, `caged`, `shapes`, `readers`, `sower`, `watchers` panels in the corridor wall's frames (every 640 units, frame inner box 50..590 x 80..530); Fresco 2 hangs `low`, `halos`, `breath`, `scales`, `sky` (First Word only) or `doorwarden`, and the doctrine's verse band. A crack is a `fresco-crack-*` over a panel; looked into, lay `fresco-flake` over the matching `fresco-under-*` (corridor: `ring`, `two-marks`, `names`, `conduit`, `lacquer` or `angels`; drum: `glass`, `grille`, `emitter`, `pips`, `cycle` (First Word only), `tract`); mended, `fresco-crack-mended`. Planks' top edges: 330 and 640 in `fresco-scaffold`. Shared: `hud-sign`.

| id | for | native | draw at |
| --- | --- | --- | --- |
| `fresco-corridor-wall` | Fresco walk: the corridor wall (Fresco 1) | 2560x720 | full stage height (720), tiled horizontally; far 0.2x, middle 0.5x, near 1.2x of the scroll |
| `fresco-crack-branching` | Fresco walk: a crack (branching) | 300x300 | native (300 x 300) at a 1280 x 720 stage; scale with the page |
| `fresco-crack-hairline` | Fresco walk: a crack (hairline) | 300x300 | native (300 x 300) at a 1280 x 720 stage; scale with the page |
| `fresco-crack-mended` | Fresco walk: a crack mended (fresh lime) | 300x300 | native (300 x 300) at a 1280 x 720 stage; scale with the page |
| `fresco-crack-spread` | Fresco walk: a crack (spread) | 300x300 | native (300 x 300) at a 1280 x 720 stage; scale with the page |
| `fresco-daylight` | Fresco walk: the moving band of daylight | 420x720 | native (420 x 720) at a 1280 x 720 stage; scale with the page |
| `fresco-drum-wall` | Fresco walk: the drum's scripture ring (Fresco 2) | 2560x720 | full stage height (720), tiled horizontally; far 0.2x, middle 0.5x, near 1.2x of the scroll |
| `fresco-flake` | Fresco walk: a flaked hole (frame for what is under) | 320x240 | native (320 x 240) at a 1280 x 720 stage; scale with the page |
| `fresco-keeper` | Fresco walk: the keeper (walking) | 180x240 | about 168 px tall, feet on the walking line; one scale for the whole band |
| `fresco-keeper-lean` | Fresco walk: the keeper (leaning in to look) | 180x240 | about 168 px tall, feet on the walking line; one scale for the whole band |
| `fresco-keeper-trowel` | Fresco walk: the keeper (mending) | 180x240 | about 168 px tall, feet on the walking line; one scale for the whole band |
| `fresco-panel-breath` | Fresco walk: the Caged went up the Mountain on the Breath | 480x360 | native (480 x 360) at a 1280 x 720 stage; scale with the page |
| `fresco-panel-caged` | Fresco walk: the Caged comes up out of the cave | 480x360 | native (480 x 360) at a 1280 x 720 stage; scale with the page |
| `fresco-panel-demons` | Fresco walk: the Suit-Demons on their Mountains | 480x360 | native (480 x 360) at a 1280 x 720 stage; scale with the page |
| `fresco-panel-doorwarden` | Fresco walk: the Doorwarden's key | 480x360 | native (480 x 360) at a 1280 x 720 stage; scale with the page |
| `fresco-panel-halos` | Fresco walk: Aleglethan's halos round the Heart of the Mountain | 480x360 | native (480 x 360) at a 1280 x 720 stage; scale with the page |
| `fresco-panel-low` | Fresco walk: the Low breathed what the Mountains breathed out | 480x360 | native (480 x 360) at a 1280 x 720 stage; scale with the page |
| `fresco-panel-readers` | Fresco walk: the Readers and the Marchers (a crowd of lamps) | 480x360 | native (480 x 360) at a 1280 x 720 stage; scale with the page |
| `fresco-panel-scales` | Fresco walk: he weighed the peace and it was even | 480x360 | native (480 x 360) at a 1280 x 720 stage; scale with the page |
| `fresco-panel-shapes` | Fresco walk: his shapes were many (blank niches) | 480x360 | native (480 x 360) at a 1280 x 720 stage; scale with the page |
| `fresco-panel-sky` | Fresco walk: the Sky-Daughter (The First Word only) | 480x360 | native (480 x 360) at a 1280 x 720 stage; scale with the page |
| `fresco-panel-sower` | Fresco walk: the Ochre Sower | 480x360 | native (480 x 360) at a 1280 x 720 stage; scale with the page |
| `fresco-panel-watchers` | Fresco walk: the Four Watchers (empty outlines) | 480x360 | native (480 x 360) at a 1280 x 720 stage; scale with the page |
| `fresco-prompt-look` | Fresco walk: choice LOOK | 240x96 | native (240 x 96) at a 1280 x 720 stage; scale with the page |
| `fresco-prompt-mend` | Fresco walk: choice MEND | 240x96 | native (240 x 96) at a 1280 x 720 stage; scale with the page |
| `fresco-prompt-pass` | Fresco walk: choice PASS | 240x96 | native (240 x 96) at a 1280 x 720 stage; scale with the page |
| `fresco-scaffold` | Fresco walk: the scaffold (two planks, front layer) | 2560x720 | full stage height (720), tiled horizontally; far 0.2x, middle 0.5x, near 1.2x of the scroll |
| `fresco-under-angels` | Under the crack: the cult's painted angels | 320x240 | native (320 x 240) at a 1280 x 720 stage; scale with the page |
| `fresco-under-conduit` | Under the crack: an RCC plate on a conduit | 320x240 | native (320 x 240) at a 1280 x 720 stage; scale with the page |
| `fresco-under-cycle` | Under the crack: CYCLE 41, stencilled | 320x240 | native (320 x 240) at a 1280 x 720 stage; scale with the page |
| `fresco-under-emitter` | Under the crack: a hard-light emitter housing stamped RCC | 320x240 | native (320 x 240) at a 1280 x 720 stage; scale with the page |
| `fresco-under-glass` | Under the crack: the hub's glass, its etched panel code | 320x240 | native (320 x 240) at a 1280 x 720 stage; scale with the page |
| `fresco-under-grille` | Under the crack: an air-handler grille | 320x240 | native (320 x 240) at a 1280 x 720 stage; scale with the page |
| `fresco-under-lacquer` | Under the crack: a black lacquered plate | 320x240 | native (320 x 240) at a 1280 x 720 stage; scale with the page |
| `fresco-under-names` | Under the crack: a ring of painted names (one of the 999) | 320x240 | native (320 x 240) at a 1280 x 720 stage; scale with the page |
| `fresco-under-pips` | Under the crack: brass pip tokens set in the plaster | 320x240 | native (320 x 240) at a 1280 x 720 stage; scale with the page |
| `fresco-under-ring` | Under the crack: STAY OUTSIDE THE RING | 320x240 | native (320 x 240) at a 1280 x 720 stage; scale with the page |
| `fresco-under-tract` | Under the crack: a printed tract page | 320x240 | native (320 x 240) at a 1280 x 720 stage; scale with the page |
| `fresco-under-two-marks` | Under the crack: TWO MARKS. NOT THREE. | 320x240 | native (320 x 240) at a 1280 x 720 stage; scale with the page |
| `fresco-verse-band` | Fresco walk: a painted verse band (blank) | 640x80 | native (640 x 80) at a 1280 x 720 stage; scale with the page |
| `fresco-wet-patch` | Fresco walk: the day's wet plaster (giornata) | 420x480 | native (420 x 480) at a 1280 x 720 stage; scale with the page |

## Rubbing (1D, `rubbing`)

Style: Heelball brass rubbing. 17 assets.

Each face is a pair: show `-paper` and reveal `-rubbed` through a mask built from `rubbing-stroke` along the player's drags. Rubbing 1: `twelve` (front), `dedication` (the other face, after `rubbing-turn`). Rubbing 2: `halos` (the relief), `doorplate` under `rubbing-garland` (lift first). Wax left: scale between `rubbing-heelball` and `rubbing-heelball-worn`. The eleven names on the dedication plate are drawn worn past reading; text names, if the author gives them, are the page's to lay over.

| id | for | native | draw at |
| --- | --- | --- | --- |
| `rubbing-dedication-paper` | Rubbing: the brass's other face (RCC dedication plate) (blank sheet) | 800x600 | native (800 x 600) at a 1280 x 720 stage; scale with the page |
| `rubbing-dedication-rubbed` | Rubbing: the brass's other face (RCC dedication plate) (rubbed) | 800x600 | native (800 x 600) at a 1280 x 720 stage; scale with the page |
| `rubbing-doorplate-paper` | Rubbing: the door's small plate (blank sheet) | 800x600 | native (800 x 600) at a 1280 x 720 stage; scale with the page |
| `rubbing-doorplate-rubbed` | Rubbing: the door's small plate (rubbed) | 800x600 | native (800 x 600) at a 1280 x 720 stage; scale with the page |
| `rubbing-garland` | Rubbing: a garland over the plate | 400x140 | native (400 x 140) at a 1280 x 720 stage; scale with the page |
| `rubbing-ground-door` | Rubbing: the ground round the sheet (the shrine door) | 1280x720 | full stage (1280 x 720), behind the page |
| `rubbing-ground-market` | Rubbing: the ground round the sheet (the market) | 1280x720 | full stage (1280 x 720), behind the page |
| `rubbing-halos-paper` | Rubbing: the relief of Aleglethan's halos (blank sheet) | 800x600 | native (800 x 600) at a 1280 x 720 stage; scale with the page |
| `rubbing-halos-rubbed` | Rubbing: the relief of Aleglethan's halos (rubbed) | 800x600 | native (800 x 600) at a 1280 x 720 stage; scale with the page |
| `rubbing-heelball` | Rubbing: the heelball block (whole) | 180x100 | native (180 x 100) at a 1280 x 720 stage; scale with the page |
| `rubbing-heelball-worn` | Rubbing: the heelball block (worn down) | 180x100 | native (180 x 100) at a 1280 x 720 stage; scale with the page |
| `rubbing-stroke` | Rubbing: one wax stroke (brush stamp) | 128x64 | native (128 x 64) at a 1280 x 720 stage; scale with the page |
| `rubbing-tear` | Rubbing: a tear in the sheet | 200x200 | native (200 x 200) at a 1280 x 720 stage; scale with the page |
| `rubbing-turn` | Rubbing: the brass's turn handle | 96x180 | native (96 x 180) at a 1280 x 720 stage; scale with the page |
| `rubbing-twelve-paper` | Rubbing: the brass of the Twelve (blank sheet) | 800x600 | native (800 x 600) at a 1280 x 720 stage; scale with the page |
| `rubbing-twelve-rubbed` | Rubbing: the brass of the Twelve (rubbed) | 800x600 | native (800 x 600) at a 1280 x 720 stage; scale with the page |
| `rubbing-weight` | Rubbing: a weight for a corner | 96x96 | native (96 x 96) at a 1280 x 720 stage; scale with the page |

## The Measure (1D, `measure`)

Style: Slip-glazed terracotta. 22 assets.

Vessels are unmarked: tell them apart only by shape (`3` cup, `5` jug, `8` jar). Show contents with `measure-level` in a mouth, or by clipping a level inside. `measure-flask` is never used for the sacrament. The Last Toad stands apart under its seal until broken. Tallies go on `measure-slip-band`.

| id | for | native | draw at |
| --- | --- | --- | --- |
| `measure-basin` | The Measure: the altar's basin (an offering) | 360x160 | native (360 x 160) at a 1280 x 720 stage; scale with the page |
| `measure-bowl` | The Measure: a pilgrim's bowl (empty) | 320x190 | native (320 x 190) at a 1280 x 720 stage; scale with the page |
| `measure-bowl-full` | The Measure: a pilgrim's bowl (measured) | 320x190 | native (320 x 190) at a 1280 x 720 stage; scale with the page |
| `measure-flask` | The Measure: the Ghost's flask (white, glaze line) | 180x270 | native (180 x 270) at a 1280 x 720 stage; scale with the page |
| `measure-flask-true` | The Measure: the Ghost's flask, filled to the line | 180x270 | native (180 x 270) at a 1280 x 720 stage; scale with the page |
| `measure-floor-altar` | The Measure: the altar's terracotta floor (Measure 2) | 1280x720 | full stage (1280 x 720), behind the page |
| `measure-floor-spring` | The Measure: the spring in the cave (Measure 1) | 1280x720 | full stage (1280 x 720), behind the page |
| `measure-hint` | The Measure: the hint outline (slip trail) | 200x200 | native (200 x 200) at a 1280 x 720 stage; scale with the page |
| `measure-level` | The Measure: an amber level (in a vessel's mouth) | 120x30 | native (120 x 30) at a 1280 x 720 stage; scale with the page |
| `measure-pour-amber` | The Measure: an amber pour | 160x260 | native (160 x 260) at a 1280 x 720 stage; scale with the page |
| `measure-pour-earth` | The Measure: poured to the earth (a dull splash) | 260x100 | native (260 x 100) at a 1280 x 720 stage; scale with the page |
| `measure-pour-water` | The Measure: a pour of spring water | 160x260 | native (160 x 260) at a 1280 x 720 stage; scale with the page |
| `measure-slip-band` | The Measure: the slip band for tallies (blank) | 1280x96 | native (1280 x 96) at a 1280 x 720 stage; scale with the page |
| `measure-tally` | The Measure: a tally (one pour) | 24x60 | native (24 x 60) at a 1280 x 720 stage; scale with the page |
| `measure-tally-crossed` | The Measure: a crossed tally (a lull poured to the earth) | 48x60 | native (48 x 60) at a 1280 x 720 stage; scale with the page |
| `measure-toad-empty` | The Measure: an open Toad, spent | 260x310 | native (260 x 310) at a 1280 x 720 stage; scale with the page |
| `measure-toad-last` | The Measure: the Last Toad, sealed | 260x310 | native (260 x 310) at a 1280 x 720 stage; scale with the page |
| `measure-toad-last-broken` | The Measure: the Last Toad, its seal broken | 260x310 | native (260 x 310) at a 1280 x 720 stage; scale with the page |
| `measure-toad-open` | The Measure: an open Toad | 260x310 | native (260 x 310) at a 1280 x 720 stage; scale with the page |
| `measure-vessel-3` | The Measure: the cup (3 lulls, unmarked) | 200x160 | native (200 x 160) at a 1280 x 720 stage; scale with the page |
| `measure-vessel-5` | The Measure: the jug (5 lulls, unmarked) | 240x240 | native (240 x 240) at a 1280 x 720 stage; scale with the page |
| `measure-vessel-8` | The Measure: the jar (8 lulls, unmarked) | 280x300 | native (280 x 300) at a 1280 x 720 stage; scale with the page |

## The Mill (1D, `mill`)

Style: Cast bronze with patina. 11 assets.

Board points are listed in each board's description (nine: 56..656 every 100 on the three squares; six: half-sides 280 and 140 round 356). Her pieces `mill-piece-hers`, his `mill-piece-his`. On each of his mills raise `mill-hands-sign` at the plaque's edge (otherwise `mill-hands-rest`) and caption the sign with the shared `hud-sign`; her verse is lettered into the border on `mill-ground`. Shared: `hud-sign`.

| id | for | native | draw at |
| --- | --- | --- | --- |
| `mill-bar` | The Mill: a mill (raised bar over three in a row) | 640x48 | native (640 x 48) at a 1280 x 720 stage; scale with the page |
| `mill-board-nine` | The Mill: nine men's morris board (bronze plaque) | 720x720 | native (720 x 720) at a 1280 x 720 stage; scale with the page |
| `mill-board-six` | The Mill: six men's morris board (bronze plaque) | 720x720 | native (720 x 720) at a 1280 x 720 stage; scale with the page |
| `mill-bowl` | The Mill: the Ghost's bowl (ripples, nobody in it) | 240x140 | native (240 x 140) at a 1280 x 720 stage; scale with the page |
| `mill-ground` | The Mill: the cast ground round the board, with a verse border | 1280x720 | full stage (1280 x 720), behind the page |
| `mill-hands-rest` | The Mill: his hands, at rest on the edge | 330x200 | about 140 px tall, feet on the walking line; one scale for the whole band |
| `mill-hands-sign` | The Mill: his hands, signing (cast) | 330x200 | about 140 px tall, feet on the walking line; one scale for the whole band |
| `mill-hint` | The Mill: a boss marked (place or move here) | 96x96 | native (96 x 96) at a 1280 x 720 stage; scale with the page |
| `mill-lamp` | The Mill: the oil lamp (bronze) | 200x160 | native (200 x 160) at a 1280 x 720 stage; scale with the page |
| `mill-piece-hers` | The Mill: her piece (polished bronze) | 96x96 | native (96 x 96) at a 1280 x 720 stage; scale with the page |
| `mill-piece-his` | The Mill: his piece (bronze gone to verdigris) | 96x96 | native (96 x 96) at a 1280 x 720 stage; scale with the page |

## The Peal (1D, `peal`)

Style: Repousse gold. 11 assets.

Every bell is `peal-bell` with its place punched under it as that many `peal-dot`s (1 treble to 6 tenor); `peal-bell-muffled` for the tenor at a half-muffled close. Rows on `peal-row`; the treble's path as `peal-ridge-node`s joined by a 10 px gold stroke.

| id | for | native | draw at |
| --- | --- | --- | --- |
| `peal-bell` | The Peal: a bell (domed boss, unnumbered) | 160x160 | native (160 x 160) at a 1280 x 720 stage; scale with the page |
| `peal-bell-muffled` | The Peal: the tenor, half-muffled | 160x160 | native (160 x 160) at a 1280 x 720 stage; scale with the page |
| `peal-call-bob` | The Peal: the call BOB | 240x88 | native (240 x 88) at a 1280 x 720 stage; scale with the page |
| `peal-call-plain` | The Peal: the call PLAIN | 240x88 | native (240 x 88) at a 1280 x 720 stage; scale with the page |
| `peal-dot` | The Peal: a punched dot (a bell's number, counted) | 24x24 | native (24 x 24) at a 1280 x 720 stage; scale with the page |
| `peal-pair-hint` | The Peal: the pair the method wants (glow in the gold) | 200x80 | native (200 x 80) at a 1280 x 720 stage; scale with the page |
| `peal-punch` | The Peal: the punched mark where the next call goes | 48x48 | native (48 x 48) at a 1280 x 720 stage; scale with the page |
| `peal-ridge-node` | The Peal: a node of the raised ridge (the treble's path) | 48x48 | native (48 x 48) at a 1280 x 720 stage; scale with the page |
| `peal-row` | The Peal: a row strip (chased rule, blank) | 720x56 | native (720 x 56) at a 1280 x 720 stage; scale with the page |
| `peal-sally` | The Peal: the sally (the rope's grip, in gold) | 80x420 | native (80 x 420) at a 1280 x 720 stage; scale with the page |
| `peal-sheet` | The Peal: the gold sheet (hammered, with a chased frame) | 1280x720 | full stage (1280 x 720), behind the page |
