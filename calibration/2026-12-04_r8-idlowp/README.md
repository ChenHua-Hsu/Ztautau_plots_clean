# Calibration of record: r8 nominal

## Folders and figures

### `constants/`: the r8 constants with their errors
One panel per energy point (or per year). Thick bar = stat; thin bar = stat ⊕ syst; color = energy point.

| figure | content |
|---|---|
| `lepton_id_sf` | lepton ID SF ε_data/ε_MC vs \|cos θ\|, per year, μ (top) and e (bottom): 45 GeV T&P SF (p ≥ 20 GeV, line) and the **new low-p SF** (5–20 GeV and p < 5 GeV, points) |
| `dedx_mc_scale` | dE/dx MC scale s(βγ) per year (re-derived) |
| `dedx_electron_width` | dE/dx electron level, electron slope per decade of βγ and MC width ratio r, per year (re-derived) |
| `dedx_data_gain` | dE/dx data gain map (cos θ × φ mod 60°) per year |
| `dedx_syst_breakdown` | dE/dx MC scale: \|shift\| per systematic group at each βγ point of s |
| `momentum_data_scale` | data momentum scale − 1 per cos θ bin (unchanged) |
| `momentum_data_sagitta` | data sagitta per (cos θ, φ) cell (unchanged) |
| `momentum_data_sagitta_map` | **new figure**: data sagitta as a cos θ × φ map, per year (91.2 GeV; 1993 and 1995 have one map for the three points) |
| `momentum_mc_scale` | MC momentum scale − 1 per cos θ bin (unchanged) |
| `momentum_mc_offset` | MC 1/p offset per cos θ bin (unchanged) |
| `momentum_mc_sagitta` | MC sagitta per (cos θ, φ) cell (unchanged) |
| `momentum_mc_sagitta_map` | **new figure**: MC sagitta as a cos θ × φ map, per energy point |
| `momentum_mc_smear` | MC core smear per \|cos θ\| bin (unchanged) |
| `momentum_mc_tail_frac` | MC tail fraction per \|cos θ\| bin (unchanged) |
| `momentum_mc_tail_sigma` | MC tail width per \|cos θ\| bin (unchanged) |
| `hpc_constants` | HPC data scale k and MC smear σ per energy point (unchanged) |
| `photon_constants` | photon data scale d = 1/k(E) and MC smear per energy bin and year (unchanged) |
| `photon_syst_breakdown` | photon constants: \|shift\| per systematic group (unchanged) |

### `dedx/`: TPC dE/dx calibration (v07 method, re-derived with the low-p lepton ID weights)
| figure | content |
|---|---|
| `calib_v07_width` | MC width factor r with stat and stat ⊕ syst per year, and r at 45 GeV |
| `width_fit` | fit of the width factor r = σ_data/σ_MC per control sample and momentum bin |
| `v0_profiles_<year>` | data flattening: dE/dx core mean vs φ (60° sector) and cos θ, per year (first pass) |
| `v0_mc_scale` | first-pass data/MC scale per sample and momentum bin |
| `v0_dist_<year>` | first-pass dE/dx distributions (Bhabha e, Z → μμ μ, τ π), data vs MC, per year |

### `id/`: lepton ID validation, OLD (2026-12-01 constants) vs NEW
The same calibration-off rows, corrections and random draws; only the constants differ. The corrections (momentum, HPC, dE/dx,

| figure | content |
|---|---|
| `class_vs_p` | signal region: data/MC of the legs per reco class (e, μ, π, ρ, other) in p bins; all \|cos θ\| and the muon chamber gap 0.64–0.732 (1994–95) |
| `channels` | signal region: data/MC of the 10 channels (reco classes of the two legs) |
| `regions` | data/MC ratio of p/p_beam, E_ass/p, dE/dx in signal, τ 1pNp, Z → μμ, Bhabha |
| `dist_signal_class` | signal region: leg p distribution per reco class, data vs MC OLD / NEW, ratio below |
| `dist_regions` | p/p_beam, E_ass/p, dE/dx distributions in signal, τ 1pNp, Z → μμ, Bhabha, data vs MC OLD / NEW |
| `channel_pipi` | ππ channel: leg p, \|cos θ\|, data/MC per year, MC composition by the truth of the legs |
| `channel_rhorho` | ρρ channel: the same |

### `validation/`: all r8 corrections applied together, 1992–1995 combined
  dE/dx and the lepton ID weight (with the low-p SF). Hadron ID is not applied.
- Region cuts on corrected quantities are re-applied after the correction: P_rad < 1.10 p_beam for signal / τ 1pNp, photon E > 0.5 GeV.
- Regions, binning, re-cuts and random seeds are those of `../2026-12-01_r7-kkmcv2/validation/`. "Before" is identical.

| figure | content |
|---|---|
| `signal` | signal region (inclusive_1p1p): p/p_beam, E_ass/p, dE/dx of the legs |
| `zmumu` | Z → μμ (mu_zmumu, cosmic cuts): same variables |
| `zpeak_mumu` | Z → μμ 1+1 (zpeak_mumu) |
| `bhabha` | Bhabha (zpeak_ee) |
| `mumugamma` | μμγ with exclusive-ID muons (mu_mumugamma) |
| `tau1pnp` | τ 1-prong probe vs N-prong tag (tag_1pNp) |
| `llg_eeg` | eeγ: photon E_MAIN and E_MAIN/E_pred |
| `llg_mumug` | μμγ: photon E_MAIN and E_MAIN/E_pred |
| `pi0` | π⁰ control (inclusive_1p3p): photon E_MAIN (E/E_pred is not a meaningful check here) |

Against 2026-12-01, only the lepton ID weight and the dE/dx correction differ:
- **dE/dx χ²:** signal 578 → 555, τ 1pNp 367 → 358, Z → μμ 355 → 347, Bhabha 479 → 491, zpeak_mumu 393 → 441.
- **Momentum χ²** moves only through the ID weight of MC legs below 20 GeV: zpeak_mumu 597 → 710, Bhabha 3514 → 3644.
- The photon regions are unchanged.

## `method_drawings/`: the schematic drawings of the method pages
Pure illustrations (no data): detector end views (`det_*`), momentum steps (`mom_s1_*` … `mom_s4_*`), HPC scale, smear and grid
search (`hpc_*`), ID efficiency (`id_eff`), photon E_pred triangle, R and k(E) (`ph_*`), dE/dx gain, control samples on the Bethe–Bloch curve and width

`dedx_scale_sketch` (2026-12-07): the shape of the MC scale, s − 1 vs log βγ, for the dE/dx method page; replaces `dedx_bands` there (which shows dE/dx itself).
