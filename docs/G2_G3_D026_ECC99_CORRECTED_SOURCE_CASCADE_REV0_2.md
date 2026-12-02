# G2/G3 — Corrected D-026/ECC99 Cascade at Phono Source Levels

**Revision:** 0.2  
**Recorded:** 2026-12-03  
**Status:** Analytical quasi-static phase-domain calculation; C1–C3 valid within the negative-grid model domain; C4 diagnostic extrapolation only  
**Affected requirements:** PH-003, PERF-003, PERF-005, PERF-011; G2/G3/G4 interfaces  
**Calculation:** `analysis/phono/d026_ecc99_corrected_source_cascade.py`

## 1. Correction and objective

Revision 0.1 reported C4 as a D-026 numerical no-solution. That conclusion was incomplete: the existing D-026 solver imposes an artificial lower bound of +0.1 V on its first gain-stage cathode variable. At the negative half-cycle of C4, the mathematical solution requires this AC cathode node to fall below 0.1 V.

The original bound was not a device rating or a circuit constraint. The present rerun expands only this numerical lower bound to −1.0 V, retaining the existing circuit equations, component values, tube parameters, source-to-D-026 transfer and 1 MΩ output-stage input load. Phase-to-phase continuation is used. A second run with a −2.0 V lower bound gives the same reported C4 values to the shown precision.

This removes the numerical boundary failure, but it does **not** make C4 a valid physical-model result: the D-026 follower enters positive grid-to-cathode voltage, while the Koren model used here contains no grid-current law. C4 output/THD figures below are therefore diagnostic extrapolation only.

## 2. Corrected source levels and method

| Case | Cartridge / ratio / load | Phono source (V RMS) |
|---|---|---:|
| C1 | DL-103 / 1:16 / 100 Ω | 1.9951 |
| C2 | Quintet Red / 1:16 / 40 Ω | 3.7624 |
| C3 | Quintet Red / 1:16 / 100 Ω | 4.3080 |
| C4 | Quintet Red / 1:32 / 40 Ω | 7.8854 |

The source-to-D-026 input gain is retained from the existing 1 kHz maximum-volume / flat-tone reference:

`G = 0.395661/1.746541 = 0.226539772` V/V.

The D-026 equations and JJ ECC83S Koren parameters are those in `analysis/line_stage/ecc83_global_feedback_line_stage_screen.py`. The output stage is the existing parallel-ECC99 Koren model in `analysis/rca/ecc99_parallel_cathode_follower_screen.py`, called through the existing cascade helper. It uses 250 V B+, 2.8 kΩ common cathode resistor, 22 Ω per-section ballast, +96.4099 V grid reference and 10 kΩ load. The D-026 output-stage input load is 1 MΩ.

For each source case, the phase-domain D-026 and ECC99 equations were solved at 1024 and 2048 uniformly spaced phases. H2–H10 THD is calculated from the steady periodic waveform using the existing FFT harmonic convention. This is quasi-static analysis, not SPICE or transient simulation.

## 3. Results

| Case | D-026 input (V RMS) | D-026 output (V RMS) | RCA model output (V RMS) | RCA H2–H10 THD |
|---|---:|---:|---:|---:|
| C1 | 0.451969 | 6.128746 | 5.711469 | 0.0213290% |
| C2 | 0.852333 | 11.556644 | 10.768658 | 0.0408648% |
| C3 | 0.975933 | 13.231953 | 12.329159 | 0.0471397% |
| C4 | 1.786357 | 24.205948 | 22.543386* | 0.0998540%* |

* C4 is a diagnostic mathematical extrapolation only and is **not** a valid cascade prediction because the D-026 follower enters positive-grid operation without a grid-current model.

C1–C3 remain within the negative-grid domain of the D-026 follower and ECC99 stages in this model. Their results reproduce the earlier revision to the displayed precision. Phase-count differences for RCA output RMS and H2–H10 THD are negligible at the displayed precision.

## 4. C4 model-domain diagnosis

At C4, with the expanded first cathode-node bound:
- D-026 first cathode AC node: −0.7105 V to +4.2072 V.
- D-026 first-stage grid-to-cathode voltage: −1.816 V to −1.681 V.
- D-026 second-stage grid-to-cathode voltage: −2.632 V to −1.027 V.
- D-026 follower grid-to-cathode voltage: **−2.695 V to +0.449 V**.
- 595 of 2048 samples (29.05%) have positive follower grid-to-cathode voltage.
- The Koren triode-current law used here does not model grid current, grid-stopper current or the resulting drive-source loading.

Thus the widened solver does find a mathematical root, but the follower model is outside its usable negative-grid operating regime during a substantial part of the waveform. The reported 22.543 V RMS RCA and 0.099854% THD are not to be used for overload, dissipation, acceptance or design decisions. A grid-current-capable model or another defensible nonlinear model is required before C4 can be assessed.

The old +0.1 V lower bound is retained as a documented numerical limitation in the original line-stage script; it was not changed globally. The corrected cascade script contains its own expanded-domain solver and explicitly reports positive-grid operation.

## 5. C1–C3 operating-point checks

The D-026 follower grid-to-cathode voltage remains negative:
- C1: −1.111 V to −0.439 V.
- C2: −1.443 V to −0.162 V.
- C3: −1.553 V to −0.079 V.

ECC99 per-section average plate dissipation for C1–C3 is approximately 2.664 W, 2.645 W and 2.636 W; modeled instantaneous maxima are approximately 2.788 W, 2.866 W and 2.885 W. These are Koren-model outputs only; they do not establish thermal margin or tube-rating compliance under tolerance, aging, mismatch or fault conditions.

All three solved RCA outputs exceed the approved 5 V RMS connector test level. This is a stress-case result at maximum volume and flat tone, not an approved overload limit or evidence of hardware clipping.

## 6. Baseline regression

At the original 1.746541 V RMS source reference, the 2048-phase independent rerun gives approximately 5.000 V RMS RCA output and 0.0186456% H2–H10 THD, reproducing the existing 5 V reference to numerical precision.

## 7. Limitations and disposition

- Third-party JJ Koren models; not validated over the complete large-signal trajectory.
- Quasi-static 1 kHz calculation; no SPICE/transient analysis.
- No positive-grid current model; C4 is therefore excluded from valid cascade results.
- No tube/section spread, aging, grid-stopper current, coupling-capacitor transient, interelectrode capacitance in the nonlinear solver, PSU/heater coupling, channel interaction or parasitic network.
- No actual LL1941 measurement, hardware test, performance verification or safety validation.

**Disposition:** C1–C3 are recalculated and numerically converged within the negative-grid model domain. C4's former solver failure is traced to the arbitrary +0.1 V numerical bound; an expanded-domain mathematical solution exists, but positive-grid operation invalidates it as a physical cascade prediction. C4 remains unresolved pending a grid-current-capable nonlinear model. G2 remains OPEN.
