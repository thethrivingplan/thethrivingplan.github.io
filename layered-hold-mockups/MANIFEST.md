# LH-01 — The Layered Hold: Printable Mock-ups

**Form mock-ups. They do not work. They are for the hand and the eye — the shape teaches what the sheet describes.**

Sheet: LH-01, *The Layered Hold* (`../the-layered-hold.html`), §9 — the set this folder answers, one piece per part so the hold can be held in order.
The law (Tristan, Nov 29, 2026): every blueprint part gets a 3D-printable mock-up — form, not function; it does not have to work, it has to be holdable. Extended the same day: the granularity is **pieces**, not only parts — down to where every piece needed could be 3D printed. This set runs **MAKESHIFT**, per the house default for mock-ups — just get the shape in the hand.

Free. Always free.
Designs: CERN-OHL-S · Text: CC BY-SA 4.0 · Free to study, print, share, and improve — derivatives carry the same freedom. The NAME (The Thriving Plan) is not part of the grant.

---

## Design for printing

- **Bed size:** every file's longest axis is ≤ 200 mm. The largest footprint is the bowl (200 × 200 mm) — it fits a common 220 × 220 mm bed with little to spare; the frame (180 × 120 mm) is next. The rest run 10–130 mm, sized for the hand.
- **Orientation:** print as modelled, flat base down (every model's base is its z = 0 face) — one exception, printed below at its piece: the **platform body** prints load-face down. No model needs a raft; a brim helps the tall, thin guide section.
- **Supports:** none required for most. Two honest exceptions: the **frame** — its top bridge spans 160 mm between the posts, and supports under the bridge keep the span true; and the **screw section** — the helix blade's underside overhangs inside its trough, and light supports in the trough help, though at this size most printers carry it acceptably without.
- **Material:** PLA is fine — these are form mock-ups, not working parts. Any rigid filament does.
- **The honest seam, printed once, plainly:** a printed piece is the **form/prototype tier** — with two exceptions this sheet itself names, and this manifest repeats: **the bowl and the platform body are the build's own printed parts.** Their mock-up files and their working files are the same files at this scale — the precedent builders' .stl approach being exactly this. Every other file here teaches the shape and how the pieces sit together, and claims nothing more: the printed disc is a plastic disc the size of the magnet, not a magnet; the printed graphite pocket holds no graphite; the coil ring's bobbins wind no wire.

All files are binary STL, single watertight solids, verified by loading back and checking: watertight, one body, volume > 0, no NaN vertices, bounding box in range, flat base at z = 0.

---

## The set — one piece per part, in the hold's order

| # | Part | File | Size (mm) | Triangles |
|---|---|---|---|---|
| 1 | §3 · Part 1 — The Two Bowls | `lh01-bowl.stl` | 200 × 200 × 38 | 18,776 |
| 2 | §3 · Part 1 — the count's unit | `lh01-disc-magnet.stl` | 10 × 10 × 2 | 192 |
| 3 | §3 · Part 2 — The Platform | `lh01-platform.stl` | 120 × 120 × 14 | 2,440 |
| 4 | §3 · Part 2 — its magnet ring | `lh01-platform-magnet-ring.stl` | 96 × 96 × 2.5 | 1,752 |
| 5 | §3 · Part 4 — The Guide | `lh01-guide.stl` | 40 × 40 × 75 | 1,086 |
| 6 | §3 · Part 5 — The Steadies | `lh01-steady-ring.stl` | 124 × 124 × 8 | 792 |
| 7 | §3 · Part 3 — The Spin Drive | `lh01-coil-ring.stl` | 110 × 110 × 10 | 1,944 |
| 8 | §3 · Part 6 — The Control | `lh01-controller-bay.stl` | 110 × 75 × 20 | 44 |
| 9 | §3 · Part 7 — The Power | `lh01-screw-section.stl` | 130 × 66 × 67 | 2,860 |
| 10 | §3 · Part 8 — The Frame | `lh01-frame.stl` | 180 × 120 × 126 | 8,142 |

**1 · The bowl** (`lh01-bowl.stl`, Part 1). One bowl at the sheet's design point, 200 mm across: a shallow concave dish, its centre hole (Ø 20 mm) at the narrow end where the guide passes through, standing on its flat foot ring. The concave face carries the array's pockets — **100 of them, empty and visible**, in five concentric rings (9 + 15 + 21 + 26 + 29), each pocket Ø 11 mm cut along the face's slope so the outer rings tilt inward with the curve, the way the sheet's setting holds each disc. Print as modelled, face up; no supports. **This file is also the working part's file at this scale** — see the honest seam above.

**2 · The disc magnet** (`lh01-disc-magnet.stl`, Part 1). A single disc, Ø 10 × 2 mm — the count's unit, sized to the bowl's pockets. Print one and hold it next to the hundred's home; print a handful and fill a ring of pockets to feel the setting's work. It is plastic. It holds nothing. That is the seam, held in the hand.

**3 · The platform body** (`lh01-platform.stl`, Part 2). The platform as a Ø 120 mm printed disc: bored through the centre (Ø 18 mm) for the guide, its rim turned down toward the lower bowl, the magnet ring's seat groove (Ø 72–96 mm) on its underside, four fitting recesses on the load face. **Print it load-face down** — turn the file over — so the groove and the turned-down rim face up and nothing overhangs. **This file is also the working part's file at this scale** — see the honest seam above.

**4 · The platform magnet ring** (`lh01-platform-magnet-ring.stl`, Part 2). The platform's magnet as a separate flat ring shell (Ø 96 / Ø 72 × 2.5 mm) that seats flush into the body model's underside groove — print both and seat them together on the table. Twelve shallow disc pockets on its top face show the ring-of-discs form of the magnet.

**5 · The guide section** (`lh01-guide.stl`, Part 4). A short shaft section (Ø 16 mm) standing on its own foot, the settle seat collar (Ø 30 mm) part-way up with its pad (Ø 33 mm) on the collar's face, and the top cap above — the landing, holdable: this is the piece the platform comes to rest on, and in the hand it is exactly as unglamorous as the sheet says a backstop should be. Print as modelled; a brim helps.

**6 · The steady ring** (`lh01-steady-ring.stl`, Part 5). The ring (Ø 124 / Ø 108 × 8 mm) that rides the platform's rim, with **one** graphite segment's pocket cut into its top face at a quarter point — the pocket shown, empty; the segment itself is cut graphite, not a print, and the sheet counts four of them at quarter points. Print as modelled; no supports.

**7 · The coil ring** (`lh01-coil-ring.stl`, Part 3). The spin drive's coil ring as a flat printed former: an annular plate (Ø 110 mm, centre bore Ø 40 mm) with twelve coil bobbins standing on its face in a circle — the ring the sequenced pulses walk around to drag the platform's magnet with them. Print as modelled; no supports.

**8 · The controller bay** (`lh01-controller-bay.stl`, Part 6). The controller's bay as a housing tray (110 × 75 × 20 mm): the board recess open on top, the three sensor faces marked as round recesses on the front face, a cable notch in the right wall. Form only — the recesses are marks where the sensors sit, not sensors. Print as modelled; no supports.

**9 · The screw section** (`lh01-screw-section.stl`, Part 7). A section of the Archimedes screw: **one full turn of the helix** (blade to Ø 58 mm, pitch 60 mm) around its shaft (Ø 24 mm), resting in a short open trough section on a flat base plate, the shaft carried by an end block at each end — the power's shape, to be turned in the fingers. Print as modelled; light supports inside the trough help the blade's underside.

**10 · The frame** (`lh01-frame.stl`, Part 8). The frame at doll scale: base plate, the lower bowl's cradle ring, two posts and a top bridge, the guide standing as a slim rod on the centre line, and the upper bowl's cradle ring hanging from the bridge on the gap adjuster — a ringed, threaded-look rod with its knob on top of the bridge. The adjuster is **form-level**: the knob reads as the adjuster, so the whole geometry can be argued with on a table; it does not turn the print. Print as modelled; supports under the bridge keep its span true.

---

*10 files: one piece per part of LH-01, the platform's magnet ring counted with its part, the disc counted with the bowls. Built December 6, 2026, from the sheet's own §9. If a part's form changes on the sheet, its mock-up is owed a rebuild — the shape in the hand must teach what the sheet describes, or it teaches a lie.*
