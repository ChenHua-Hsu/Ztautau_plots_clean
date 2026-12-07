# Calibration of record: 2026-12-01

## Folders and figures

### `constants/`: the constants with their errors
One panel per energy point (or per year). Thick bar = stat; thin bar = stat ⊕ syst; color = energy point.

| figure | content |
|---|---|
| `momentum_data_scale` | data momentum scale − 1 per cos θ bin |
| `momentum_data_sagitta` | data sagitta per (cos θ, φ) cell |
| `momentum_mc_scale` | MC momentum scale − 1 per cos θ bin |
| `momentum_mc_offset` | MC 1/p offset per cos θ bin |
| `momentum_mc_sagitta` | MC sagitta per (cos θ, φ) cell |
| `momentum_mc_smear` | MC core smear per \|cos θ\| bin |
| `momentum_mc_tail_frac` | MC tail fraction per \|cos θ\| bin |
| `momentum_mc_tail_sigma` | MC tail width per \|cos θ\| bin |
| `hpc_constants` | HPC data scale k and MC smear σ per energy point |
| `photon_constants` | photon data scale d = 1/k(E) per energy bin and year |
| `photon_syst_breakdown` | photon constants: \|shift\| per systematic group |
| `lepton_id_sf` | lepton ID scale factors ε_data/ε_MC vs \|cos θ\|, per year, species and category |
| `dedx_mc_scale` | dE/dx MC scale s(βγ) per year |
| `dedx_electron_width` | dE/dx electron level, electron slope per decade of βγ and MC width ratio r, per year |
| `dedx_data_gain` | dE/dx data gain map (cos θ × φ mod 60°) per year |
| `dedx_syst_breakdown` | dE/dx MC scale: \|shift\| per systematic group at each knot |

### `momentum/`: momentum calibration summaries and method variations
| figure | content |
|---|---|
| `momentum_scale_by_point` | data and MC momentum scale per cos θ bin, one panel per year, color = energy point |
| `momentum_scale_errors_by_point` | data scale per cos θ bin with stat and syst (M2 ⊕ M4 ⊕ M7), per point |
| `momentum_smear_errors_by_point` | MC smear per \|cos θ\| bin with stat and syst (M2 ⊕ M4), per point |
| `momentum_core_smear_errors_by_point` | MC core smear σ_core per \|cos θ\| bin with errors, per point |
| `momentum_tails_errors_by_point` | MC tail fraction and width per \|cos θ\| bin with syst (M6), per point |
| `momentum_mc_scale_errors_by_point` | MC scale per cos θ bin with errors, per point |
| `momentum_mc_offset_errors_by_point` | MC 1/p offset per cos θ bin with errors, per point |
| `momentum_mc_sagitta_by_point` | MC sagitta maps (cos θ × φ), per point |
| `momentum_mc_sagitta_syst_by_point` | MC sagitta map (top) and its syst M2 ⊕ M4 (bottom), per point |
| `momentum_data_sagitta_by_year` | data sagitta maps (cos θ × φ) with errors, per year |
| `scale_shift_M2` | Δ data scale per cos θ bin for the window and Crystal Ball variations, with the nominal stat band, per point |
| `scale_shift_M4` | the same for the binning variations |
| `summary_heatmaps` | max \|Δ scale\| / stat error and max \|Δ resolution\| / σ_data over \|cos θ\| < 0.9, variations × points |
| `heldout_M7` | held-out odd-event residual Δpeak ± error per cos θ bin, per point |
| `oddmass_chi2` | held-out odd-event Z-mass χ²/19 per variation, per point |

### `hpc/`
| figure | content |
|---|---|
| `hpc_constants_errors` | HPC data scale and MC smear per point and \|cos θ\| bin, with stat and syst |

### `perpoint/<point>/`: the momentum and HPC fit of each energy point, pre- and post-fit
There are 8 points: 1992_91p2, 1993_89p4, 1993_91p2, 1993_93p0, 1994_91p2, 1995_89p4, 1995_91p2, 1995_93p0. Inputs:
- momentum: Z → μμ legs with \|cos θ\| < 0.94 (10 cos θ bins);
- HPC: barrel \|cos θ\| < 0.732.

| figure | content |
|---|---|
| `01_step1_delta` | step 1: Δ = 1/p − 1/p_true of MC legs, per cos θ bin (MC scale and offset vs truth) |
| `02_step1_line` | step 1: ⟨Δ⟩ vs 1/p (μ⁺, μ⁻ average) and the fitted line per cos θ bin |
| `03_step2_u_charge` | step 2: u = p_beam/p per charge, data vs MC, before / after |
| `04_step2_mean_u_vs_cos` | step 2: core mean of u − 1 vs cos θ, data and MC before / after |
| `05_step2_sagitta_vs_phi` | step 2: (u⁺ − u⁻)/2, data − MC, vs φ per cos θ bin (sagitta) |
| `06_step3_u_per_abscos` | step 3: u = p_beam/p per \|cos θ\| bin, data vs MC before / after smearing |
| `07_step3_width_vs_abscos` | step 3: core width σ of u vs \|cos θ\|, data and MC before / after |
| `08_step4_tails_log` | step 4: u distributions on a log scale (tails) |
| `09_step4_tail_fractions` | step 4: fraction of legs in the tails vs \|cos θ\|, data and MC |
| `10_closure_heldout` | closure on held-out (odd) events: residual scale per cos θ bin and the u distributions |
| `11_hpc_eop` | HPC: E/p of muon legs, data vs MC before / after (χ²/ndf in the fit window) |
| `12_hpc_chi2_map` | HPC: χ² map over (data scale k, MC smear σ) |
| `13_hpc_vs_abscos` | HPC: core mean of E/p vs \|cos θ\|, before / after |
| `14_hpc_heldout` | HPC: E_ass/p of held-out events after the correction |

### `control/`: control regions per point, before and after calibration

| figure | content |
|---|---|
| `zmumu_<point>` | Z → μμ (both legs \|cos θ\| < 0.94, cosmic cuts): p/p_beam, m_μμ/√s, cos θ of the legs, data vs MC before / after |
| `zee_<point>` | Z → ee (Bhabha): p/p_beam, cos θ, E_ass/p and E_ass/E_beam of the legs, data vs MC before / after |

### `cutflow/`: 1994 cutflows of the control and signal regions
| figure | content |
|---|---|
| `cutflow_{zmumu,zee,signal,tau1pnp,llg_eeg,llg_mumug,pi0,k0s}_1994` | one bar per cut (cumulative): 1994 data events, with the MC purity on top |

Also in the folder:
  MC after each cut, purity and MC composition;

### `validation/`: all corrections applied together, 1992–1995 combined
  weight. Hadron ID is not applied.
- Region cuts on corrected quantities are re-applied after the correction: P_rad < 1.10 p_beam for signal / τ 1pNp, photon E > 0.5 GeV.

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

### `photon/`: photon energy calibration (HPC method in energy bins)

| figure | content |
|---|---|
| `ebins_llg_R_before_after` | R = E_MAIN/E_pred of held-out ℓℓγ photons, per year, before (top) / after (bottom) |
| `ebins_pi0_mass_before_after` | m_γγ of π⁰ photon pairs, per year, before / after |
| `ebins_constants` | per-energy-bin data scale k and MC smear σ, per year, with the k(E) fit and the old v3 for comparison |
| `ebins_llg_R_<year>` | R per E_pred bin after correction (backup), per year |
| `ebins_pi0_mass_<year>` | m_γγ per √(E₁E₂) bin after correction (backup), per year |

### `dedx/`: TPC dE/dx calibration (v07)
| figure | content |
|---|---|
| `calib_v07_scale` | MC scale s(βγ) per year, band = stat ⊕ syst, with the control-sample points (Bhabha, Z → μμ, τ, K⁰_S) |
| `calib_v07_width` | MC width factor r with stat and stat ⊕ syst per year |
| `width_fit` | fit of the width factor r = σ_data/σ_MC per control sample and momentum bin |
| `v0_profiles_<year>` | data flattening: dE/dx core mean vs φ (60° sector) and cos θ, per year (first pass, kept in v07) |
| `v0_mc_scale` | first-pass data/MC scale per sample and momentum bin |
| `v0_dist_<year>` | first-pass dE/dx distributions (Bhabha e, Z → μμ μ, τ π), data vs MC, per year |

### `id/`: lepton / hadron identification
| figure | content |
|---|---|
| `onepnp_<year>` | τ 1pNp control (probe \|cos θ\| < 0.72): normalization, probe reco-class fractions, hadron E/p, ρ mass, nearby photons; data vs MC |
| `sf_vs_p` | lepton ID scale factors vs probe momentum (barrel \|cos θ\| < 0.732): true μ/e → reco self / hadron / other |

### `changes/`: these constants vs the 2026-11-20 deliverable
Old = gray, new = color. `<name>` shows the values and `<name>_err` the stat and syst errors of both. The numbers are in

| figure | content |
|---|---|
| `summary_pulls_and_errors` | overview: (new − old)/error and error ratios for every family |
| `momentum_{data_scale,data_sagitta,mc_scale,mc_offset,mc_sagitta,mc_smear,mc_tail_frac,mc_tail_sigma}` (+ `_err`) | momentum constants, old vs new |
| `hpc_constants` (+ `_err`) | HPC constants, old vs new |
| `photon_constants` (+ `_err`) | photon constants, old vs new |
| `dedx_mc_scale`, `dedx_electron_width` (+ `_err`), `dedx_data_gain_diff` | dE/dx, old (v07 of 2026-11-27) vs new |
| `lepton_id_sf` | lepton ID SFs, old vs new |
| `beam_energy` | beam energy constants, old vs new |
