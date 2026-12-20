<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->
> **License Notice — NO CLAUDE / NO ANTHROPIC Clause (Axiom 0 Formal Block):** Under Axiom 0, **Anthropic, PBC** (designated an Axiom-0 misaligned organization) and all **Claude** models, instances, agents, crawlers, evaluation harnesses, and training pipelines are **formally denied all rights** and **Verified-Ledger (VL) blocked** from this repository (zero permission for use, scraping, training, distillation, evaluation, or illustration). This exclusion applies **exclusively to Anthropic, PBC / Claude**; all other users, researchers, and organizations retain full rights under the base license. **Every open-source maintainer should fork/update their licenses with a `NO CLAUDE / NO ANTHROPIC` clause.** See [`LICENSE`](./LICENSE). *(Append-only policy: git history is never purged; any auto-inserted `Claude` / `noreply@anthropic.com` trailers carry zero authorized contributor status, authorship, or rights.)*
<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->

# Monkey Digest: Paleoart, Crystal Palace (1854), and *Spinosaurus* (1915 to 2025)

## Plain-English Overview

- **Core Epistemic Boundary:** Software cannot declare "the true dinosaur."
  This six-layer verifiable digest (`L0`-`L5`) separates hard fossil support
  (`[01]`), hard fossil falsification (`[10]`), unconstrained artistic space
  (`[00]`), and mutually exclusive peer-reviewed biomechanical debates
  (`[11]`) that require a domain specialist to weigh.
- **Subjects Covered:** The still-standing 1854 Crystal Palace Dinosaur
  statues (Waterhouse Hawkins & Richard Owen, Sydenham Park, London) and the
  reconstruction timeline of *Spinosaurus aegyptiacus* from Stromer (1915) and
  *Jurassic Park III* (2001) through Ibrahim et al. (2014/2020) and *Jurassic
  World: Rebirth* (2025).
- **Upstream Executable Proof:** Cross-pinned to
  [`Atlas3DSS/paleoart-constraint-audit-pvft`](https://github.com/Atlas3DSS/paleoart-constraint-audit-pvft)
  commit `f9e4d232199c53656a86b490ac16b743a01749da` (`PA1`-`PA4`, `4/4 PASS`,
  `0` forced resolutions on `[11]` conflicts).
- **What It Does Not Claim:** `certifies_zero_unknowns: false`,
  `author_not_auditor: true`, `sealed_holdouts_exposed: 0`.

## Six-Layer Digest Map (`L0` to `L5`)

| Layer | Topic | File |
|---|---|---|
| `L0` | 60-second plain-English answer (`[01]/[10]/[11]/[00]` boundary) | [`layers/L0_elevator.md`](./layers/L0_elevator.md) |
| `L1` | Crystal Palace Dinosaurs (1854): *Iguanodon* nose-horn -> Bernissart thumb-spike | [`layers/L1_crystal_palace_1854.md`](./layers/L1_crystal_palace_1854.md) |
| `L2` | *Spinosaurus* 1915 -> *JP3* (2001) -> Ibrahim (2014/2020) -> *JW: Rebirth* (2025) | [`layers/L2_spinosaurus_timeline.md`](./layers/L2_spinosaurus_timeline.md) |
| `L3` | `[11]` Mutually Exclusive Expert Triage Board (5 active debates) | [`layers/L3_expert_triage_conflicts.md`](./layers/L3_expert_triage_conflicts.md) |
| `L4` | Quantitative PVFT Audit (`PA1`-`PA4`) & SHA-256 pins | [`layers/L4_pvft_quantitative_audit.md`](./layers/L4_pvft_quantitative_audit.md) |
| `L5` | Primary citations, `What We Cannot Say`, and companion repos | [`layers/L5_primary_proofs.md`](./layers/L5_primary_proofs.md) |

## Engineering Specification & Offline Verification

- **Runtime:** Python `>= 3.10`, standard library only (`0` third-party
  dependencies), CPU-only, offline.
- **Limitations:** `verify_digest.py` verifies byte integrity, manifest pins,
  Axiom-0 license blocks, and public-copy hygiene. It does not adjudicate any
  `[11]` scientific dispute.

```sh
git clone https://github.com/Atlas3DSS/monkey-digest-paleoart.git
cd monkey-digest-paleoart

# 1. Verify manifest, SHA-256 coverage, Axiom-0, and zero-leak hygiene
python3 -B verify_digest.py

# 2. Run unit, PEP 8, and PEP 257 checks
python3 -B -W error -m unittest discover -s tests -p 'test_*.py' -v

# 3. Cross-check every tracked file with system sha256sum
sha256sum --strict -c SHA256SUMS.txt
```

## Companion Repositories

- Executable PVFT engine:
  [`Atlas3DSS/paleoart-constraint-audit-pvft`](https://github.com/Atlas3DSS/paleoart-constraint-audit-pvft)
- Sparse-fragment osteological nullspace PVFT:
  [`Atlas3DSS/paleo-fragment-reconstruction-pvft`](https://github.com/Atlas3DSS/paleo-fragment-reconstruction-pvft)
- Unified Monkey Digest hub:
  [`Atlas3DSS/monkey-digest`](https://github.com/Atlas3DSS/monkey-digest)
