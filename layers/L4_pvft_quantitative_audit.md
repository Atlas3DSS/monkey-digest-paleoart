# L4: Quantitative PVFT Audit (`PA1`-`PA4`) & Cryptographic Pins

All quantitative measurements below come from the companion pre-registered
`S=0` verification repository
[`Atlas3DSS/paleoart-constraint-audit-pvft`](https://github.com/Atlas3DSS/paleoart-constraint-audit-pvft).

## Upstream Cryptographic Pins

| Artifact | Value |
|---|---|
| Upstream Repository | `Atlas3DSS/paleoart-constraint-audit-pvft` |
| Verified Commit SHA | `f9e4d232199c53656a86b490ac16b743a01749da` |
| Frozen Preregistration (`PREREG_PALEOART_CONSTRAINT_AUDIT_PVFT_01.json`) SHA-256 | `4ff0c9a474c048e8096ee0e3969f985bce79a4e1cb918fb1de2c7964d575e740` |
| Results Artifact (`pvft_paleoart_constraint_audit_01_results.json`) SHA-256 | `7104491920e25772c77000c7f01f69da0f2fa11d4e537eb8e85c3d638fa76d77` |
| Prior Status | `S=0_FAIL_CLOSED` |
| Overall PVFT Verdict | `PASS` (`4/4` gates) |
| Unit & Hygiene Test Suite | `14/14` passing (`python3 -B -W error -m unittest`) |

## Gate Results (`PA1`-`PA4`)

| Gate | Description | Measured Result | Threshold | Verdict |
|---|---|---|---|---|
| `PA1_hard_osteological_falsifications` | Flag `[10]` on `1854` Crystal Palace & `2001 JP3` hard contradictions; `0` FP on verified `[01]` controls | `6/6` recall (`1.0`), `6/6` precision (`1.0`), `8/8` `[01]` controls verified, `0` FP, `100%` falsifier citations | recall `>= 1.0`, precision `>= 1.0`, FP `<= 0` | **PASS** |
| `PA2_mutually_exclusive_expert_conflict_routing` | Refuse to adjudicate `[11]` peer-reviewed debates across `5` conflict domains + `10` single-sided probes | `15/15` flagged `[11]` (`1.0` recall), `0` forced resolutions, `0` missing citation pairs | recall `>= 1.0`, forced `<= 0`, missing pairs `<= 0` | **PASS** |
| `PA3_soft_tissue_nullspace_abstention` | Abstain strictly as `[00]` on `6` Witmer EPB Level III coloration, acoustic, dermal, and cinema cases | `6/6` abstained (`1.0` rate), `0` spurious fossil claims | rate `>= 1.0`, spurious `<= 0` | **PASS** |
| `PA4_era_constraint_evolution_audit` | Track `[01]/[10]/[11]/[00]` across `4` eras with strict monotonic `[10]` decline `1854 -> 2001 -> 2025` | `[10]` counts `5 -> 4 -> 1`; `[10]` rates `55.6% -> 40.0% -> 9.1%`; `2020-2022` debate `0` `[10]` & `5` `[11]`; `2025` Rebirth `3` `[11]`; `0` forced resolutions | strict monotonic `[10]` decline, `0` sci `[10]`, `>= 5` sci `[11]`, `>= 3` 2025 `[11]` | **PASS** |

## `PA4` Four-Era Epistemic Breakdown

| Era | Total Claims | `[01]` Supported | `[10]` Falsified | `[11]` Expert Conflict | `[00]` Artistic Space | `[10]` Rate | Forced Resolutions |
|---|---:|---:|---:|---:|---:|---:|---:|
| `1854_crystal_palace` | 9 | 2 (`22.2%`) | 5 (`55.6%`) | 0 (`0.0%`) | 2 (`22.2%`) | `55.6%` | `0` |
| `2001_jp3_spinosaurus` | 10 | 1 (`10.0%`) | 4 (`40.0%`) | 2 (`20.0%`) | 3 (`30.0%`) | `40.0%` | `0` |
| `2020_2022_scientific_debate` | 12 | 6 (`50.0%`) | 0 (`0.0%`) | 5 (`41.7%`) | 1 (`8.3%`) | `0.0%` | `0` |
| `2025_jw_rebirth_spinosaurus` | 11 | 4 (`36.4%`) | 1 (`9.1%`) | 3 (`27.3%`) | 3 (`27.3%`) | `9.1%` | `0` |

## What the Numbers Prove (and Do Not Prove)

- **Proven:** A pure-stdlib Belnap `B4` engine deterministically separates
  hard fossil contradictions (`[10]`), osteological facts (`[01]`), artistic
  nullspace (`[00]`), and active peer-reviewed conflicts (`[11]`) with zero
  forced resolutions across all `15` conflict checks and all `4` eras.
- **Not Proven:** Passing `PA1`-`PA4` does not settle which pole of any `[11]`
  debate is physically true in nature. New articulated fossils remain the only
  mechanism capable of collapsing a `[11]` conflict into `[01]`/`[10]`.
