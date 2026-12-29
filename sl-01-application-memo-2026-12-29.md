# SL-01 APPLICATION MEMO — THE ESTATE'S GRADED KNOWLEDGE, CHECKED AGAINST THE SPARK BALL

**Date:** December 29, 2026.
**The order, in the words it was given:** "Take all the other information that we've gained the last few months and apply it to make the most efficient best tool we can."

**Status of everything in this memo: CANDIDATE ONLY.** Nothing here is merged into SL-01. The sheet itself is untouched by this pass. Each candidate names the finding, its source and grade, where it would land on the sheet, and what it would change. Predicted, simulated, and measured are kept separate throughout, and no gain or efficiency figure appears anywhere in this memo without its source attached — where a source carried no checkable number, none is carried here either.

**Sources swept:** the material-tests bench (`material-tests-2026-11-24.md`, including all addenda through Dec 29, 2026); the watch-upgrades sweep map (`watch-upgrades-sweep-2026-11-26.md`, including HELD ore H72–H79); the backsweep hidden files (including `ore-1188-magnetic-suspension.md`); the standing blueprint standards (`~/memory/topics/blueprints-design.md`); and SL-01 itself, read in full before any candidate was placed.

---

## SECTION 1 — CANDIDATE APPLICATIONS TO SL-01

### C1 — Hydroforming the sphere
- **Finding:** a faceted metal blank is welded closed, filled with water, and pumped to high pressure until the facets round out into a true sphere — the water presses everywhere at once, so the shape is set by pressure, not by a die. Established industrial practice for spherical vessels.
- **Source / grade:** Watch 287 (@hiepgletb02, hydroforming explainer) — SUBSTANTIALLY SUPPORTED against established hydraulic expansion forming practice. Banked as a bench note, Nov 29, 2026.
- **Where on SL-01:** Part 1 — The Sphere ("How to get").
- **What it changes:** the sheet's sphere is currently "standard glassware / ordinary fabrication." Hydroforming adds a named fabrication route for a research-grade metal chamber — a true sphere with no die tooling, which is the cost wall for one-off spherical vessels. Durability and cost.
- **Status: CANDIDATE ONLY.**

### C2 — Coil-ring electrodeless drive for the plasma variant
- **Finding:** a ring of copper coils driven with alternating current does documented contactless work on what sits in its middle, including plasma-globe-style discharge inside a sealed dome — excitation delivered from outside the vessel, with nothing passing through the wall. (One bound carried from the bench note: from video alone, an individual shot's levitation cannot be certified; the discharge effect family is documented.)
- **Source / grade:** Watch 389 (@gc1058, six-coil ring demos) — SUBSTANTIALLY SUPPORTED against the documented electromagnetic-phenomena record. Banked as a bench note, Nov 30, 2026.
- **Where on SL-01:** the plasma variant — SPARK role (RF/microwave excitation).
- **What it changes:** the variant's drive is currently named only as "RF/microwave excitation, electrodeless plasma-lamp style." A coil array around the chamber is a concrete geometry for that drive: the coils stay outside the barrier, the containment is never pierced by a feedthrough, and the fail-safe stack keeps its shape — cut the drive and the plasma goes dark. Safety and containment integrity.
- **Status: CANDIDATE ONLY.**

### C3 — Piezo pickup for resonance lock, with spike conditioning
- **Finding:** a piezoelectric disc detects *changes* only — taps, vibration, impact — never a steady load, because the generated charge leaks away. A firm knock can spike tens of volts open-circuit, an order of magnitude above a 3.3 V logic input, so conditioning (shunt bleed resistor, series resistor, clamp diodes) is a necessity, not a garnish.
- **Source / grade:** Watch 1204 (@schematikio, "What is a Piezo?") — SUPPORTED, clean. Banked as a bench note, Dec 29, 2026.
- **Where on SL-01:** Part 3 — The Drive.
- **What it changes:** the whole machine lives at resonance, and resonance drifts as the fill warms and settles. A piezo disc bonded to the sphere as a pickup reads the chamber's vibration (a changing signal — exactly what a piezo can honestly read) and gives the drive a feedback signal to stay locked on resonance instead of being tuned once and left. The spike caution lands with it: any sensing electronics on the chamber get the documented conditioning. Efficiency — the collapse energy is there only at resonance — and electronics safety.
- **Status: CANDIDATE ONLY.**

### C4 — Eddy-current braking for the rotating vessel
- **Finding:** a conductor moving through a magnetic field generates eddy currents whose field opposes the motion — contactless braking with no friction surfaces and nothing to wear.
- **Source / grade:** Watch 185 (thebigideaspage / Veritasium clip) — textbook-clean mechanism; HELD in the sweep as H13 (target not opened at the time).
- **Where on SL-01:** MOVING BITS — PERMITTED (the vessel rotation; Loop Drive candidacy).
- **What it changes:** the sheet permits rotation but names no way to stop it. A permanent-magnet eddy brake gives the moving bit a stopped state that needs no power to work — the stop rule applied to the one part of the design that moves. Safety and durability.
- **Status: CANDIDATE ONLY.**

### C5 — Coded magnet pole patterns on the confinement panes
- **Finding:** magnets are estate standard stock as stabilizer, repeller, and conductor — and they are CODED as well as coated: programmed pole patterns carry behaviour, not just strength.
- **Source / grade:** the Magnetic Layer standard (`~/memory/topics/blueprints-design.md`, Nov 29, 2026) — estate standing standard; coded magnets graded EXISTS TODAY on the sheets that carry the standard.
- **Where on SL-01:** the plasma variant — the magnetic two-way mirror panes (confinement job).
- **What it changes:** the variant currently says the panes are magnetic, full stop. Coding the pole patterns per pane shapes the confinement field — the hold can be made stronger along the seams and edges, which is where a field leaks first, instead of uniform everywhere. No field figure is claimed; the change is a design lever the sheet does not currently name. Confinement durability and safety.
- **Status: CANDIDATE ONLY.**

### C6 — Containment by passivation, as a named strategy for the lining
- **Finding:** chlorine trifluoride — an oxidiser that burns concrete, sand, and glass — is stored and shipped in ordinary steel, copper, nickel, and aluminium, because the metal instantly forms a thin, insoluble metal-fluoride film that shields the bulk beneath it. The everyday counter is not a stronger container; it is a surface that the contents cannot attack, formed before the fact. Fielded industrial practice, and the entire safety case of the facilities that use the substance daily.
- **Source / grade:** Watch 1167 (@ai.tarot00111; John D. Clark, *Ignition!*, 1972, and the handling record) — SUPPORTED. HELD in the sweep as H79 (no receiving sheet at the time).
- **Where on SL-01:** Part 2 — The Mirror Lining, and Open Roadblock 3 ("the lining must survive the chamber").
- **What it changes:** Roadblock 3 is currently an open materials question with no strategy named. Passivation names the strategy class: choose or pre-form a surface layer that the chamber's own medium cannot attack, rather than asking the bulk material to endure. The honest boundary, printed with it: the fielded case is fluoride films in fluorine service; what transfers to a lining living in water under ultrasound is the *principle* — a self-formed or pre-formed protective skin — not the chemistry. Durability.
- **Status: CANDIDATE ONLY.**

### C7 — Auxetic cradle for the sphere
- **Finding:** auxetic structures (negative Poisson's ratio, from internal geometry — rotating squares, re-entrant honeycombs) flow *toward* an indenter and locally densify instead of thinning away: roughly a doubling of indentation resistance at equal density in the original foam work (Lakes, 1987, ν ≈ −0.7), with documented impact-absorption gains — both design- and density-specific. Honest limits carried: the effect is strain-range-dependent and auxetic lattices generally trade stiffness/strength for it.
- **Source / grade:** Watch 1169 (@thedudesnerd) — SUPPORTED, clean. Banked as a bench note, Dec 29, 2026.
- **Where on SL-01:** Part 1 — The Sphere (mounting), and the staff form.
- **What it changes:** the sphere is glass or acrylic and the staff form is carried in a hand — the drop is the realistic accident. An auxetic cradle or wrap meets an impact by densifying at the contact point instead of spreading the load thin. Most valuable exactly where the sheet is most portable. Safety and durability, with the strain-range limit printed beside it.
- **Status: CANDIDATE ONLY.**

### C8 — Shear-thickening gel as a protective layer for the carried form
- **Finding:** shear-thickening gels (the D3O class — dilatant in a foam matrix) absorb several times the energy of conventional foam at half the thickness, stiffen within milliseconds under high-rate impact, and return soft. Graded on the bench as EARNING THE NAME for an absorption layer — at its documented, bounded capacity: per-hit energies in the sporting/armour range, defeated beyond its certification grades.
- **Source / grade:** material-tests bench, Open How #3 row (review: *Frontiers in Materials* 2023, 10:1285995; CE EN 1621-certified products in commerce).
- **Where on SL-01:** the staff form / any carried or pocket form — a sleeve or case layer around the sphere.
- **What it changes:** a soft carrying layer that is armour only in the millisecond of a drop. The capacity is printed at its documented size and not one joule past it. Safety for the portable forms.
- **Status: CANDIDATE ONLY.**

### C9 — Ferrofluid: the seal, and the field made visible
- **Finding:** ferrofluid (Papell, NASA, 1963) magnetises only inside a field and follows it — it seals, cushions, damps, and *shows* the field wherever the field parks it. Its proven industrial jobs: rotary vacuum seals (its biggest), voice-coil cooling/damping, bearing cushions. It is not a hold: it carries no structural load and adds no holding force.
- **Source / grade:** material-tests bench note, Dec 7, 2026, with the standing ruling attached: ferrofluid is used IN CONJUNCTION with mechanical seals, never instead of them.
- **Where on SL-01:** (a) MOVING BITS — a ferrofluid rotary seal where a Loop Drive shaft passes a sealed housing on the rotating vessel; (b) the plasma variant — a ferrofluid demonstrator cell over the magnetic lining, whose spikes trace the confinement field's lines.
- **What it changes:** (a) a seal with no wearing contact face, layered behind the mechanical seal per the ruling — durability. (b) the variant's confinement is invisible; the demonstrator cell makes the hold *visible* for the face film and the mock-up — teaching, which is half of what this machine is for. Neither use asks the fluid to hold anything.
- **Status: CANDIDATE ONLY.**

### C10 — The Layered Hold discipline, applied to confinement
- **Finding:** a magnetic hold that must survive its own failure modes is built as layers, each covering a *different* failure — spin kills the flip, a guide carries the axis magnets can't, a diamagnetic stabiliser supplies quiet stability, active control handles drift — with a passive backstop under all of them, so with power dead the stack can stop and not fall.
- **Source / grade:** material-tests bench note, Dec 6, 2026 (Watches 720–722, the LaPoint bowl thread) — filed as a design principle, with its stop-rule check printed.
- **Where on SL-01:** the plasma variant — the confinement answer and the barrier ruling.
- **What it changes:** the variant already has layers (magnetic lining first, clear barrier second, fail-dark underneath), but it does not name the discipline they belong to. Naming it imports the discipline's question for every future confinement decision: *which failure does this layer cover, and what carries the load when it is dead?* What transfers is the pattern and its stop-rule check, not the levitation mechanism. Safety.
- **Status: CANDIDATE ONLY.**

### C11 — Printed conformal channels for the drive ring
- **Finding:** a sand core can only form internal channels it can be withdrawn from; metal additive printing grows the part with the channels already inside, so passage geometry no core can make becomes ordinary. Stainless, aluminium, and titanium printing serves small batches and custom parts today. (No prices or guarantees carried — the source stated none that could be checked.)
- **Source / grade:** Watch 618 (@kings3d_printer / Kings3D promo) — HONEST ADVERTISING: every technical claim a standard, true additive-manufacturing fact. Banked as a bench note, Dec 4, 2026.
- **Where on SL-01:** Part 3 — The Drive (housing / sphere support ring).
- **What it changes:** piezo transducers heat as they work, and heat moves resonance — the thing C3's pickup would spend its life chasing. A printed drive ring with conformal cooling channels inside it attacks the drift at its source. Durability and efficiency (time spent on resonance).
- **Status: CANDIDATE ONLY.**

### C12 — Topology optimisation for the staff rod and cradle
- **Finding:** given a design space, loads, and supports, a SIMP topology solver distributes material into the stiffest layout for the material budget the user sets. Two qualifications from the source's own record, carried at full size: the method optimises **stiffness, not strength** — a stress analysis must follow before the result is trusted — and the vendor's headline −88% was measured against a solid block, not a designed part, and is **not** carried here.
- **Source / grade:** Watch 1197 (@724form, IMPLICIT's own demo) — PARTLY at source. HELD in the sweep as H76.
- **Where on SL-01:** FORM NOTE — THE STAFF (the rod), and the sphere cradle.
- **What it changes:** the rod is carried all day; its weight is the tool's daily cost. An optimised rod-and-cradle layout spends material only on the load path. The strength check the vendor itself requires is printed as part of the candidate, not as fine print. Efficiency (carried weight), honestly bounded.
- **Status: CANDIDATE ONLY.**

### C13 — The mode check, stated on the sheet
- **Finding:** estate SPEC LAW — every spec involving distribution, proportion, spacing, or flow gets the Lonsdaleite mode check and states which mode it runs and why; no mode is the blanket. Platinum = align exactly, 1:1, the right tool where alignment IS the function.
- **Source / grade:** the Three Modes standard (`~/memory/topics/blueprints-design.md`, Nov 21, 2026) — standing estate law.
- **Where on SL-01:** Part 2 — The Mirror Lining (tile layout) and Part 3 — The Drive (transducer placement).
- **What it changes:** nothing physical — the placements are already symmetric, because a symmetric standing wave is the machine. What changes is the sheet's compliance with its own estate: the mode gets *stated* (Platinum, and why: alignment is the function here), so the next sheet pass — and any future multi-chamber or port-array variant — inherits the check instead of re-deriving it. Cost: none.
- **Status: CANDIDATE ONLY.**

### C14 — The Egg, re-checked for the staff form only
- **Finding:** the Egg principle — where a design's shape carries motion, spin, flow, or direction, prefer the oval over the perfect circle, because the egg carries a long axis and direction built into its shape; its trajectory can be aimed. A candidate where it fits, never a blanket.
- **Source / grade:** the Egg standard (`~/memory/topics/blueprints-design.md`, Dec 29, 2026, out of Watch 1207).
- **Where on SL-01:** FORM NOTE — THE STAFF only.
- **What it changes:** the sheet's Egg ruling stands exactly as written for the chamber — this chamber's shape carries a centre, not a trajectory, and the sphere stays. The staff is a different case: the rod *adds a heading*, which is the Egg's home ground. An ovalled head or a long-axis rod junction is a candidate for the aimed form. The chamber ruling is not reopened by this candidate; the re-check is staff-only. Form follows fit.
- **Status: CANDIDATE ONLY.**

### C15 — The purity ladder as the fill's spec language
- **Finding:** purity is a spec axis with arithmetic — 98% pure is one stray atom in 50; each added "nine" cuts the stray count tenfold; nine-nines (99.9999999%) is fewer than one stray atom per billion.
- **Source / grade:** Watch 63 (Cutaway Club, "How a Computer Chip Is Made from Sand") — every number verified; banked on the bench as the reference scale for purity claims (sweep S18).
- **Where on SL-01:** Part 5 — The Fill, and Open Roadblock 4 (the xenon line).
- **What it changes:** the xenon line moves, when it moves, on "a xenon fill tested in water at measured brightness against the argon baseline" — a comparison that is only as honest as the stated purity of what was actually in the bubble. The ladder gives the fill and any test gas a rung to state, or the claim says nothing. Cost: none. Honesty of the test protocol.
- **Status: CANDIDATE ONLY.**

### C16 — Piezo diaphragm micro-metering for a fill-conditioning loop
- **Finding:** piezoelectric diaphragm micro-actuation meters liquids continuously (Bartels mp6 class: 0–6,000 µL/min, against back pressures to ~500 mbar), set electronically by frequency/voltage/waveform, with no thermal hysteresis — a commercial product line with datasheets, orderable today. Graded on the bench as EARNING THE NAME for liquid-line metering.
- **Source / grade:** material-tests bench, P12 row (Bartels Mikrotechnik, mp6 series datasheet, Rev. 2024-06-10).
- **Where on SL-01:** Part 5 — The Fill.
- **What it changes:** the fill is currently prepared as a batch — degassed into the 20–40% window and sealed in. If a conditioning loop is ever wanted (circulate, degas, re-saturate, hold the window while the machine runs), its metering actuation is a solved, buyable part rather than a research problem. Candidate only, and conditional: it changes nothing unless a loop is wanted. Durability of the operating window.
- **Status: CANDIDATE ONLY.**

---

## CHECKED AND DOES NOT APPLY

Plausible-looking items from the same sweep, run against the sheet and failed on inspection — recorded so the sweep is honest both ways.

1. **Liquid-metal MHD pumping** (Watch 57's graded residue; sweep S17) — Lorentz-force pumping needs a *conductive* liquid and a loop for it to move through. The fill is water, and SL-01 has no circulation loop. Fails on the medium.
2. **Ballistic laminate mechanics** (BrainForge catalog #9; sweep S16) — hard layers disrupt, a polycarbonate core captures: a mechanism that answers projectiles. No projectile threat exists anywhere in SL-01's spec, and the plasma variant's barrier spec is a thermal/contact class, not an impact class. Wrong threat.
3. **Electrostatic fog collection** (Watch 1191, Damak & Varanasi 2018; PARTLY as delivered) — charges airborne droplets so a mesh collects them more efficiently. SL-01 has no aerosol stream to collect. No stream, no application.
4. **Aluminium-soap waterproofing** (Watch 1190; PARTLY as delivered) — a hydrophobe that keeps rain out of fabric. Roadblock 3 is adhesion and endurance *inside* water under ultrasound — the opposite exposure, and a different failure.
5. **Heated-driveway resistive mats** (Watch 1193; SUPPORTED) — their whole job is adding heat to a slab. Heating the fill would fight the saturation/stability window the Fill depends on. Applies *against* the design.
6. **Cold welding in vacuum** (Watch 650 bench note) — a vacuum joining/stiction phenomenon. The chamber is water-filled at bench conditions; no vacuum interface exists on the sheet.
7. **Ice as a timed support** (Watch 552 bench note; SUPPORTED) — a rigging technique for lowering heavy stone the last short distance. No heavy final-seating step exists in this build.
8. **MarinaTex fish-waste film** (Watch 619 bench note; FACTS CLEAN) — a translucent, compostable packaging film. The lining's job is reflectivity, which this film does not have. Function mismatch.
9. **Wave springs** (Watch 289 bench note; SUBSTANTIALLY SUPPORTED) — a real compact-spring answer, but no part on SL-01 specifies a spring seat or a preload for one to fill. Naming it would be decoration, not application.
10. **Single-pixel scanning camera** (Watch 1189; PARTLY as delivered) — forms images by sweeping one detector through programmed positions. The Port's metering need is a brightness reading, which an ordinary photodiode or photomultiplier gives directly. The scanning machinery solves a problem the sheet does not have.
11. **Ignition as a stored-energy choice** (Watch 56; HELD as H5) — the gasoline engine spends control (timing), the diesel spends work (compression). Already embodied: SL-01's drive *is* the timing-spending design — frequency is the spark. Nothing to add.
12. **Magnetic suspension as a mount for the chamber** (Watch 1188; ore-1188, HELD) — a progressive magnetic spring isolates a floated deck from a wheeled base. SL-01's sphere must sit *still* at resonance; a floated mount adds the motion the standing wave cannot tolerate, and the ore's own conditions (guided alignment, travel range) fight the chamber's stillness. Isolation is the point there; stillness is the point here. (Its genuine receiving applications stand in the ore file, unchanged.)

---

## SECTION 2 — SIBLING APPLICATIONS: THE HEATER AND THE AIR CONDITIONER

**The widening, in the words it was given:** "This can also be applied to things like portable heaters. And air conditioners."

**The framing correction, applied throughout this section:** "Maybe not the spark ball but something like it." These are **RELATIVES, not variants.** The heater and the air conditioner are not the Spark Ball in other shapes. What they inherit is the *pattern* — contained energy, a carrier that aims it, a dial with a floor and a class ceiling, a fail-safe that lands on OFF, and the least-damage governing principle over all of it. Each is its own tool, shaped by its own job. The pattern is what's inherited, not the ball.

**Status of everything in this section: CANDIDATE ONLY** — directions for possible future sheets. No new sheet is opened by this memo, and SL-01 is untouched.

### The direction difference, stated plainly first

The Spark Ball makes its payload — light — at a centre, and its design problem is *holding* it. The two siblings split on direction:

- **A heater's payload is heat, delivered INTO the room.** Like the ball, it puts something in — but where the ball's containment is the point, a heater's containment exists only to *aim* the release. A heater that holds its heat in has failed its job.
- **An air conditioner creates nothing. It MOVES heat OUT of a space.** Its payload is an absence, delivered by removal. The direction is opposite to both the ball and the heater, and every transfer below is checked against that reversal.

### SIBLING 1 — THE PORTABLE HEATER

**What genuinely transfers, and where:**

- **The dial, whole.** A floor (below the drive's threshold, nothing strikes and the tool is dark/cold) and a ceiling drawn by the damage rule, not by what the element can do — surface temperatures, clearances to cloth and paper, the class the tool is allowed to be. "Not every lightning strike needs to be full power" is a heater's daily truth: most work lives at the low end.
- **Fail-safe landing on OFF.** Cut the drive and the tool stops — it does not fall. A resistive element holds little stored heat and cools to room temperature on its own; the failure outcome is fail-COLD, the heater's correct name for the ball's fail-dark. One honest exception, printed: thermal-mass designs store heat *by design* — a sibling sheet would have to say so on its face, because stored heat is stored consequence.
- **The least-damage governing principle as the fuel rule.** The heater family's open choice is its energy source, and the principle grades it the way SL-01's sheet graded argon over xenon-in-acid: combustion in a living space carries a carbon-monoxide ledger; resistance and ceramic carry none. The damage ledger decides the class before the parts are chosen.
- **The carrier as a part that already exists.** See the role mapping below — the radiant heater's reflector dish is the carrier role, fielded for a century.

**The three roles, mapped (candidate-grade):**

- **SPARK = the drive.** Resistive, arc, or RF excitation — whatever strikes the heat. As on SL-01, the spark is both the ignition and the continuous supply.
- **ARGON-ROLE (the medium that cycles unconsumed) = PTC ceramic.** It takes the drive's energy and gives it back as heat, is never consumed, and is **self-limiting**: its resistance rises with temperature, so past its design point the current chokes itself. That is the dial's ceiling built into the material — a fail-safe by physics, not by switch. The heater does not need a controller to refuse its own red line; the fuel refuses it.
- **CARRIER = the reflector.** Radiant heaters already use mirror dishes. The carrier role is *literally the same part* as SL-01's lining, turned outward: the ball's mirrors return light to a centre to hold it; the heater's dish throws heat in one direction to deliver it. Same component, opposite assignment — convergence versus aim. (The Egg's home ground, for the record: the dish is the aimed form.)

**What would have to change:** the containment geometry inverts (a shell that stores becomes a face that delivers — the port becomes the whole front); the centre disappears (heat is made along an element or a dish's focus line, not at a trapped point); the fill and the acoustic drive go entirely (no medium to collapse in air at bench scale — heat here is made directly, not struck out of a host).

**What does NOT transfer, with reasons:**

- **The bubble and the standing wave** — they exist to concentrate energy into a point in a liquid. Air at bench scale gives them nothing to work on, and the heater doesn't want a point; it wants a room.
- **The inward carrier as a storage cavity** — holding is the heater's failure mode, not its function (see the direction note).
- **Magnetic confinement and the plasma variant's whole stack** — there is no plasma and nothing charged to hold. The confinement a heater needs is a guard grille and clearances: mechanical, already the fielded answer.
- **The fail-dark stack as specified** — the *pattern* transfers (layered holds, passive backstop, lands on off); the plasma-specific layers do not, because there is no plasma failure for them to catch.

**Standing connection, named and not merged:** the heater line already has an estate relative — **LFTR-01, the Lifter**, whose stated aim is free heat and electricity for everybody. A sibling heater sheet would sit downstream of it: the Lifter is the supply side, the heater tool is the delivery side. The connection is recorded here as a connection. Nothing is merged, and LFTR-01's sheet is untouched by this memo.

### SIBLING 2 — THE AIR CONDITIONER

**What genuinely transfers, and where:**

- **Containment first — the ladder is the machine's cycle.** SL-01's damage ladder runs containment → removal → destruction, containment first so nothing is ever removed by accident. An air conditioner *is* that ladder run as a loop: the heat is first **contained** (inside the sealed refrigerant circuit, where it can hurt nothing), then **removed** (carried outside and released), and destruction is never in the design at all. The whole safety case of the tool is the first rung holding.
- **The dial, whole.** Floor and ceiling as on the ball — and the ceiling again drawn by the damage rule: refrigerant charge size and pressure class are set by what a failure may do, not by what the compressor can reach.
- **Fail-safe landing on OFF.** Stop the compressor and the loop simply sits: pressures equalise, nothing stored goes on acting, the tool fails quiet. The refrigerant stays contained in its stopped state — the stop rule satisfied by the sealed loop's nature.
- **The least-damage governing principle as the refrigerant-selection rule.** See the role mapping — the fuel choice *is* the damage ledger here, exactly as it was for argon.

**The three roles, mapped (candidate-grade):**

- **SPARK-ROLE = the expansion flash.** Cooling has no creation-spark — cold is not made, it is what is left when heat is taken away. The closest thing to a striking point is the expansion opening, where refrigerant flashes from high-pressure liquid to cold vapour: **the collapse-flash's mirror twin.** SL-01's flash concentrates energy *in* at a point; the expansion flash drops pressure and temperature *at* a point. Same shape, opposite sign — and like the collapse, it happens once per cycle, continuously, for as long as the drive holds.
- **ARGON-ROLE (the medium that cycles unconsumed) = the refrigerant itself.** Compress, condense, expand, evaporate — it cycles forever and is never consumed, exactly the fuel-that-returns-to-its-starting-state. Graded by the least-damage rule, the options sort plainly: modern synthetics carry high global-warming potential; the natural refrigerants R290/R600a are low-impact but flammable — which makes their question a *containment* question, the first rung of the ladder; CO₂ (R744) is non-flammable and runs at high pressure — the ledger moves to the pressure class instead. No option is damage-free; the rule picks which damage is smallest while the result is maintained.
- **CARRIER = airflow over the cold face** (and over the hot face outside). Not a mirror — there is nothing to reflect. The carrier here is moving air, and its job is the carrier's job all the same: take what was made at the working surface and deliver it where it is for.

**The no-refrigerant alternative, with its honest limit:** Peltier / thermoelectric cooling — a current makes one face cold and the other hot. Nothing circulates, nothing can leak, the containment question disappears entirely. The limit, printed at full size: inefficient at room scale. It is the dim-but-harmless end of this family, the same honest trade SL-01's water version makes against its plasma variant.

**What would have to change:** everything geometric. No centre (the cold is made along a coil face, not at a point); no sphere; the port trade becomes a ducting trade (sized by airflow, not by held-versus-released light); and the payload's direction reverses — the design's care goes into the *path out*, not the point of making.

**What does NOT transfer, with reasons:**

- **The reflective carrier as a part** — nothing in an AC is reflected; the carrier function survives, the mirror does not.
- **The centre geometry and the standing wave** — no trapped point, no antinode, nothing for symmetry to protect.
- **Magnetic confinement** — nothing charged is being held. The containment is a sealed metal loop: mechanical, passive, and already the fielded answer. Importing the plasma stack would be decoration on a solved problem.
- **The spark as an energy source** — the ball's spark *supplies* the payload; the AC's compressor spends energy to *remove* one. The expansion flash is a role rhyme, not a shared mechanism, and this memo keeps it labeled as one.

### THE CLOSING LINE

The pattern these three tools share — the ball, the heater, the cooler — generalises, and the generalisation is the memo's last word, given Dec 29, 2026: **down the line to everything we can think of — for any tool, ask the three role questions: what sparks it, what carries it, what cycles unconsumed.** A tool that can answer all three has its design's skeleton. A tool that cannot answer one has found its open roadblock — named, which is where every honest sheet starts.

### THE METHOD, ON FILM

The generalisation above now has a film of its own: **THE METHOD** (built Dec 29, 2026), which sets the three questions out whole through the three worked instances in this memo — light, heat, and cool air — wrapped in the standing pattern: containment first, the dial, a fail-safe that lands on off, and the governing rule (least damage, result kept). It stands in three versions, same narration, same captions, same timing — **A · Stick Figures** (`the-method-film-A-stick-figures.mp4`); **B · Blueprint** (`the-method-film-B-blueprint.mp4`); **C · The Bench** (`the-method-film-C-the-bench.mp4`) — and plays at the face of the SL-01 sheet, beside that sheet's own face film. The films are AI-made and say so on themselves. Nothing in them upgrades anything in this memo: every candidate here remains CANDIDATE ONLY, and the tools remain ON PAPER, NOT BUILT.

---

## SECTION 3 — REVERSED: BARRIERS

**The extension, in the words it was given (Dec 29, 2026):** "Can use the same concepts reversed for things like force fields. Keeping something in can also keep things out."

**The symmetry, stated plainly:** containment is direction-symmetric. The lining that keeps a payload IN is the same lining read outward as keeping things OUT — the wall does not know which side the pressure is on; it only knows that what is on one side stays there. SL-01 already carries the proof of the symmetry inside its own variant note: the magnetic two-way mirror pane does both jobs at once — it holds the plasma in *and* holds the outside off, with one component, because "in" and "out" were always the same job read from opposite sides.

**The pattern, reversed — a barrier direction (candidate-grade):** run the three role questions backwards. Not *what sparks it, what carries it, what cycles unconsumed* — but: **what does the barrier hold off?** (the payload, reversed — the incoming load instead of the outgoing light); **what carries the boundary?** (the carrier role, holding a surface instead of returning a flash); **what cycles unconsumed to maintain it?** (the argon-role — whatever medium holds the boundary open without being spent by holding it). A barrier that can answer all three has its skeleton, exactly as a tool does.

**Real instances, graded honestly:**

- **The plasma window — SUPPORTED as a real device.** At Brookhaven National Laboratory, a confined column of plasma is held in a tube so that vacuum sits on one side and ordinary air on the other — a working barrier made of the payload itself, with no solid wall in the opening. Electron beams pass through it from vacuum into air; air does not pass the other way. It is fielded hardware in accelerator work, not a proposal. This is the pattern's strongest reversed instance: the medium that would be contained *is* the containment.
- **Magnetic shielding against radiation — PARTLY, on paper.** Superconducting magnetic shields that would deflect charged-particle radiation away from a spacecraft have been studied for decades (the line runs from early NASA concepts to current European research programs). The physics is sound; no shield of this class is deployed at scale, and the mass and power costs are the standing objections. The direction is real; the device is not yet.
- **Air curtains — mundane, working, everywhere.** A sheet of moving air across an open doorway keeps the inside in and the outside out — conditioned air held, insects and dust held off — with no door at all. Nobody calls it a force field, which is the point: the pattern, working in a specific medium, at a specific job, is already ordinary.

**The honest floor, printed at full size:** a general-purpose shield of the science-fiction kind — an invisible wall that stops anything, anywhere, at no named cost — is NOT built anywhere, by anyone. What exists is the pattern working in specific media: a plasma column against air pressure, a field against charged particles, moving air against weather and insects. Each real barrier names its medium, its load, and its price. The reversed direction inherits the memo's whole discipline: candidate only, figures sourced or absent, and the floor printed beside the claim.

**Status: CANDIDATE ONLY** — a direction for a possible future sheet, recorded here. No new sheet is opened by this section, and SL-01 is untouched.

*SL-01 application memo · Dec 29, 2026 · all candidates CANDIDATE ONLY · SL-01 untouched · we · CC BY-SA 4.0*
