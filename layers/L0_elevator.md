# L0: 60-Second Plain-English Answer (Paleoart & Mutual Exclusion)

## The Rule Before Any Claim

Software cannot declare "the true dinosaur." Just like close reading in
literature, reconstructing an extinct animal from partial bones leaves huge
gaps where different experts look at the same fossils and reach incompatible
physical models.

What deterministic software *can* do is stop mixing four completely different
kinds of statements into one bucket. Using Belnap's (1977) four-valued logic
(`B4`), every trait in a statue, museum mount, or film creature falls into one
of four states:

| State | Meaning | What Software Does | Example |
|---|---|---|---|
| `[01]` | **Osteologically Supported** | Cites the primary fossil specimen or Level I extant bracket | *Spinosaurus* deep paddle-like tail (FSAC-KK 11888, Ibrahim et al. 2020) |
| `[10]` | **Falsified by Fossil** | Flags the contradiction against articulated specimens | 1854 Crystal Palace *Iguanodon* nose-horn (falsified by Bernissart 1878 thumb spikes) |
| `[11]` | **Mutually Exclusive / Expert Required** | **Refuses to pick a winner**; hands both competing papers and physical mechanisms to a paleo specialist | Subaqueous pursuit diver (Fabbri et al. 2022) vs buoyant shoreline wader (Henderson 2018; Sereno et al. 2022) |
| `[00]` | **Unconstrained Artistic Space** | Explicitly abstains; fossils do not settle aesthetics | Skin stripes, roar acoustics, cinematic ambush framing (no melanosomes or syrinx preserved) |

## What Changed From 1854 to 2025

1. **Crystal Palace (1854):** Hawkins and Owen's still-standing statues in
   Sydenham Park, London froze what 1854 fragments allowed. On our 9-trait
   audit, `5/9` (`55.6%`) traits are now `[10]` fossil-falsified (nose horn,
   quadrupedal *Megalosaurus*, elephantine *Iguanodon* paw), while `2/9`
   dentition inferences survived.
2. ***Jurassic Park III* (2001):** Built before the 2014 Moroccan neotype, it
   extrapolated *Spinosaurus* from *Baryonyx* and *Suchomimus*. On our
   10-trait audit, `4/10` (`40.0%`) traits are now `[10]` falsified (long
   terrestrial legs, rigid non-paddle tail, rounded semicircular sail,
   shrink-wrapped skull fenestrae).
3. ***Jurassic World: Rebirth* (2025):** Integrates the 2014/2020 paddle tail,
   shorter legs, notched sail, and heavier musculature, cutting `[10]`
   contradictions down to `1/11` (`9.1%`, a stylized bulky head-neck profile
   compared to the narrow MSNM V4047 rostrum) while openly making cinematic
   choices inside `3` active `[11]` scientific debates and `3` `[00]` artistic
   domains.

Read [`L1`](./L1_crystal_palace_1854.md) for the Crystal Palace statues,
[`L2`](./L2_spinosaurus_timeline.md) for the full 1915 to 2025 *Spinosaurus*
ledger, or jump straight to [`L3`](./L3_expert_triage_conflicts.md) for the
`[11]` expert triage board.
