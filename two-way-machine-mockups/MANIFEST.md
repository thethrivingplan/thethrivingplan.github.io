# TW-01 — The Two-Way Machine: Printable Mock-ups

**Form mock-ups. They do not work. They are for the hand and the eye — the shape teaches what the sheet describes.**

Sheet: TW-01, *The Two-Way Machine — every band, both directions* (`../the-two-way-machine.html`).
The law (Tristan, Nov 29, 2026): every blueprint part gets a 3D-printable mock-up — form, not function; it does not have to work, it has to be holdable. Extended the same day: the granularity is **pieces**, not only parts — down to where every piece needed could be 3D printed. This folder is the first application: the ten parts of TW-01, plus the pieces of the parts that are plainly assemblies.

Free. Always free.
Designs: CERN-OHL-S · Text: CC BY-SA 4.0 · Free to study, print, share, and improve — derivatives carry the same freedom. The NAME (The Thriving Plan) is not part of the grant.

---

## Design for printing

- **Bed size:** every file's longest axis is ≤ 200 mm. The largest footprints are the interferometer-arms piece (116 × 116 mm) and the Eyes part model (120 × 87 mm) — both fit a common 220 × 220 mm bed. Part models run 68–120 mm on the longest axis, sized for the hand.
- **Orientation:** print as modelled, flat base down (every model's base is its z = 0 face). No model needs rafts; a brim helps the tall, thin pieces (X-ray shells, transducer pillars).
- **Supports:** none required for most. Two honest exceptions: the standalone **dish piece** — its feed sphere and three struts overhang; enable supports or accept a rough underside on the struts. The **Mouths** horn has a gentle inner flare that most printers bridge cleanly; check the first layer of the flare.
- **Material:** PLA is fine — these are form mock-ups, not working parts. Any rigid filament does.
- **The honest seam, printed once, plainly:** a printed piece is the **form/prototype tier**. Real working pieces are not printable to spec — the grazing-incidence shells of a real X-ray eye are polished to near-atomic smoothness, and a gravitational-wave eye's arms are kilometres of vacuum tube. The printed shell and the printed arm teach the shape and how the pieces sit together. They claim nothing more.

All files are binary STL, single watertight solids, verified by loading back and checking: triangle count > 0, no NaN vertices, bounding box in range, flat base at z = 0.

---

## The ten parts

| Door | Part | File | Size (mm) | Triangles |
|---|---|---|---|---|
| §1 · Part 1 | The Eyes | `tw01-the-eyes.stl` | 120 × 87 × 31 | 6,772 |
| §1 · Part 2 | The Wave Ledger | `tw01-the-wave-ledger.stl` | 100 × 68 × 12 | 21,104 |
| §1 · Part 3 | The Road Map | `tw01-the-road-map.stl` | 100 × 70 × 57 | 2,584 |
| §1 · Part 4 | The Undoing Layer | `tw01-the-undoing-layer.stl` | 76 × 76 × 24 | 3,144 |
| §1 · Part 5 | The Combiner | `tw01-the-combiner.stl` | 105 × 94 × 25 | 14,806 |
| §2 · Part 6 | The Mouths | `tw01-the-mouths.stl` | 68 × 68 × 50 | 4,864 |
| §2 · Part 7 | The Time-Reversal Mirror | `tw01-the-time-reversal-mirror.stl` | 92 × 92 × 34 | 12,024 |
| §2 · Part 8 | The Road Forecast | `tw01-the-road-forecast.stl` | 100 × 64 × 49 | 102 |
| §2 · Part 9 | The Dealing Layer | `tw01-the-dealing-layer.stl` | 110 × 60 × 26 | 56 |
| §2 · Part 10 | The Composer | `tw01-the-composer.stl` | 104 × 54 × 36 | 204 |

**§1 · Part 1 — The Eyes** (`tw01-the-eyes.stl`). The whole family on one plinth: a small dish, a tilted mirror disc, three nested shells, a crystal block, and an L-shaped interferometer arm pair, standing together the way the sheet's family of collectors stands — no single eye, a family. Print as modelled; no supports.

**§1 · Part 2 — The Wave Ledger** (`tw01-the-wave-ledger.stl`). A bound ledger lying flat — cover, spine, and across its top a raised beaded line tracing a wave: strength and phase, kept. The wave itself, held — not a picture of it. Print as modelled; no supports.

**§1 · Part 3 — The Road Map** (`tw01-the-road-map.stl`). Three layer slabs held apart on four posts above a base plate, a beacon sphere standing on one post above the top layer: the layers between a source and an eye, and the beacons that measure them while you look. Print as modelled; no supports.

**§1 · Part 4 — The Undoing Layer** (`tw01-the-undoing-layer.stl`). A gently domed mirror disc on a pedestal, ringed underneath by actuator posts: the deformable mirror that bends against the air a thousand times a second, drawn still. Print as modelled; no supports.

**§1 · Part 5 — The Combiner** (`tw01-the-combiner.stl`). A central hub with six radiating arms ending in berth rings — three berths filled with plugs, three standing open: the tying centre, with berths to spare for eyes not yet imagined. Print as modelled; no supports.

**§2 · Part 6 — The Mouths** (`tw01-the-mouths.stl`). A flared horn on a round base: the eye run backward, speaking instead of listening. Print as modelled; the inner flare is a gentle overhang most printers bridge cleanly.

**§2 · Part 7 — The Time-Reversal Mirror** (`tw01-the-time-reversal-mirror.stl`). A ring of eight transducer pillars on a base disc, around a small sphere on a centre post — the focus the played-back wave returns to. Print as modelled; no supports.

**§2 · Part 8 — The Road Forecast** (`tw01-the-road-forecast.stl`). Three ascending steps climbing across a base plate, a fin with a diamond tip standing on the top step: the road map run forward, rising toward the wave that hasn't crossed yet. Print as modelled; no supports.

**§2 · Part 9 — The Dealing Layer** (`tw01-the-dealing-layer.stl`). A triangular prism on a flat plate, with a straight beam bar passing through it end to end: a wave pre-shaped by the layer it is about to cross, so the road finishes it right. Print as modelled; no supports.

**§2 · Part 10 — The Composer** (`tw01-the-composer.stl`). A plinth with a back rail and a row of eleven bars of varying heights — a waveform frozen as a score: one model, ready to be spoken in every band the mouths hold. Print as modelled; no supports.

---

## The pieces

Pieces sit under their parent part. Print them to handle a part one form at a time, and to nest and slot together on the table.

### Under §1 · Part 1 — The Eyes

The Eyes is plainly an assembly of distinct eye forms, so it decomposes furthest: seven piece files.

| Piece | File | Size (mm) | Triangles |
|---|---|---|---|
| Dish | `tw01-eyes-piece-dish.stl` | 100 × 100 × 44 | 7,032 |
| Optical mirror | `tw01-eyes-piece-optical-mirror.stl` | 84 × 34 × 74 | 2,046 |
| X-ray shell — outer | `tw01-eyes-piece-xray-shell-outer.stl` | 104 × 104 × 64 | 1,152 |
| X-ray shell — middle | `tw01-eyes-piece-xray-shell-middle.stl` | 88 × 88 × 64 | 1,152 |
| X-ray shell — inner | `tw01-eyes-piece-xray-shell-inner.stl` | 72 × 72 × 64 | 1,152 |
| Detector crystal | `tw01-eyes-piece-detector-crystal.stl` | 60 × 60 × 41 | 134 |
| Interferometer arms | `tw01-eyes-piece-interferometer-arms.stl` | 116 × 116 × 21 | 286 |

- **Dish** — the radio eye at piece scale: a parabolic dish on a pedestal, its feed sphere held at the focus by three struts. Supports: the struts and feed overhang — enable supports, or accept a rough underside.
- **Optical mirror** — a mirror disc with an integral rim, tilted in a two-post mount on a base: the visible-light eye, tipped up toward the sky.
- **X-ray shells, outer / middle / inner** — the grazing-incidence eye as **three separate nesting shells**. Print all three and nest them: the clearances are designed in (outer bore Ø 91 mm takes the middle shell's Ø 88 mm flange; middle bore Ø 75 mm takes the inner shell's Ø 72 mm flange). Each stands on its own flanged rim; a brim helps. This is the piece set that teaches the sheet's strangest eye — X-rays focused by skipping off nested shells at a grazing angle, like stones off water.
- **Detector crystal** — a faceted hexagonal crystal block on a square base plate with a small stud: the gamma eye's catching form, a crystal that flashes where a gamma ray lands.
- **Interferometer arms** — the gravitational-wave eye's shape: an L of two long arms on a base plate, a corner hub, a beamsplitter cube, and a small end mirror closing each arm. Flat and wide — the one piece whose real form (kilometres of arm) most refuses the table, printed at the size a table allows.

### Under §1 · Part 5 — The Combiner

| Piece | File | Size (mm) | Triangles |
|---|---|---|---|
| Berth block | `tw01-combiner-piece-berth-block.stl` | 46 × 32 × 21 | 190 |

- **Berth block** — one open berth as a slot block: a round socket in the top, a notch in the front face, a tenon underneath to slot it down. Print as many as the ring you are building; the part model's hub shows six berths, three filled and three open — these blocks are the open ones, in the hand.

### Under §2 · Part 7 — The Time-Reversal Mirror

| Piece | File | Size (mm) | Triangles |
|---|---|---|---|
| Transducer | `tw01-time-reversal-piece-transducer.stl` | 18 × 18 × 33 | 1,424 |

- **Transducer** — one pillar of the mirror's ring: a flanged post with a rounded cap. Print eight and stand them in a ring around anything small — a coin, a marble — to feel how the array holds its focus at the centre.

---

*19 files: 10 parts, 9 pieces. Built November 29, 2026, from the sheet's own part doors. If a part's form changes on the sheet, its mock-up is owed a rebuild — the shape in the hand must teach what the sheet describes, or it teaches a lie.*
