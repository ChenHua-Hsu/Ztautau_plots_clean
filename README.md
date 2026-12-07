# Ztautau_plots

Figures of the DELPHI Z → ττ analysis as lossless originals (`.svg` and `.pdf` with the same base name), for reuse in
talks, notes and papers. Each version folder holds the figures of one set of calibration constants; its README lists
every figure.

| folder | what |
|---|---|
| `calibration/2026-12-07_final-before-after/` | final calibration (2026-12-07): data and MC before and after the calibration, selected variables and every variable of eight control and signal regions |
| `calibration/2026-12-04_r8-idlowp/` | nominal calibration (2026-12-04): constants including the low-momentum lepton ID scale factors, dE/dx, lepton ID validation, before/after validation, method drawings |
| `calibration/2026-12-01_r7-kkmcv2/` | previous calibration (2026-12-01): ID, momentum, HPC, photon, dE/dx, validation, control regions, cutflows, per-point fits |

Per-point figures are in `perpoint/<year>_<sqrt s>/`, with `p` for the decimal point (`1994_91p2` = 1994, 91.2 GeV).

## Website

The figures are also published as a website (GitHub Pages), built from this repository by `.github/workflows/pages.yml`.
