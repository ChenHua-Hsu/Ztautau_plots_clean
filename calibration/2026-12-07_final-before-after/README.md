# Data and MC before and after the final calibration (2026-12-07)

The same events of 1992–1995 compared without any correction (before) and with the final calibration (after): beam
energy, lepton identification weights, track momentum, HPC energy, photon energy and dE/dx. In every plot the MC is
normalized to the data; the χ²/ndf in the panel titles uses 40 bins between the 0.5 % and 99.5 % quantiles of the data
before the calibration.

## Folders and figures

### `summary/`: selected variables
| figure | content |
|---|---|
| `overview_before` | Z → μμ momentum sum P_rad/p_beam and visible mass, Bhabha E_ass/p and dE/dx, before the calibration |
| `control_momentum_hpc` | Z → μμ P_rad/p_beam and visible mass, Bhabha E_ass/p, before (left) and after (right) |
| `control_photon` | photon E/E_pred in μμγ and eeγ events, before and after |
| `control_dedx` | dE/dx of Bhabha electrons and of the one-prong τ legs (1pNp), before and after |
| `signal_1` | signal region: visible energy, transverse momentum and visible mass, before and after |
| `signal_2` | signal region: E_ass/p and dE/dx of the legs, number of photons, before and after |
| `summary_chi2` | χ²/ndf after vs before for every variable, one panel per region |

### `all_variables/`: every variable of each region (multi-page pdf, three variables per page, before | after)
| figure | content |
|---|---|
| `signal` | signal region (1+1) |
| `zmumu` | Z → μμ (1+1, both legs identified as muons) |
| `bhabha` | Bhabha (1+1, both legs identified as electrons) |
| `tau` | τ legs: one prong opposite several prongs (1pNp) |
| `eeg` | eeγ events |
| `mumug` | μμγ events |
| `pi0` | events with one and three prongs (π⁰ control) |
| `k0s` | events with a K⁰_S candidate |

The axis labels of `all_variables/` are the variable names of the analysis ntuples.
