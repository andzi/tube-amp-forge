# G2 — Critical review of LL1941 loaded-Lm dependency and bench evidence

**Recorded:** 2026-12-02  
**Status:** Engineering review and proposed test refinements; no new requirement or decision approved  
**Gate:** G2 PHONO MM/MC — OPEN  
**Inputs inspected:** current `main` versions of the loaded-Lm report and calculation, 1:16 sensitivity script, ratio recommendation, bench protocol, bench data-sheet template, decision register, status and README index.

## 1. Executive conclusion

The stated dependency is substantially correct: actual LL1941 loaded characterization is the decisive missing physical evidence for the preferred 1:16 candidate. The corrected complete-interface Lm calculations are internally coherent as a first-order small-signal screen. They do not establish that an actual LL1941 meets them.

The 1:16 connection is the more traceable candidate because the cited manufacturer response condition applies to 1:16. This is not proof that 1:16 has better measured loaded performance than 1:32. The 1:32 connection must be characterized independently; do not infer its effective primary Lm by ideal quarter-scaling.

No transformer serial number, measured Lm, loaded response, leakage, capacitance, or level-dependence data are currently recorded. The bench data-sheet template is unfilled. Therefore the hardware-dependent decision is blocked by absence of the physical test article and measurement results, not by a missing calculation.

## 2. Numerical audit of corrected requirements

The controlling current results are the 2026-12-02 complete-MM-interface addendum in `docs/G2_LL1941_LOADED_LM_REQUIREMENT_REV0_1.md` and the matching calculation in `analysis/phono/ll1941_loaded_lm_requirement.py`.

| Cartridge proxy | Ratio | Load target | Required primary-referred Lm at 20 Hz |
|---|---:|---:|---:|
| DL-103, 40 Ω | 1:16 | 100 Ω | 0.459896 H |
| DL-103, 40 Ω | 1:16 | 500 Ω | 0.600576 H |
| DL-103, 40 Ω | 1:32 | 100 Ω | 0.451833 H |
| DL-103, 40 Ω | 1:32 | 500 Ω | 0.587276 H |
| Quintet Red, 7 Ω | 1:16 | 40 Ω | 0.109695 H |
| Quintet Red, 7 Ω | 1:16 | 100 Ω | 0.123876 H |
| Quintet Red, 7 Ω | 1:16 | 500 Ω | 0.132218 H |
| Quintet Red, 7 Ω | 1:32 | 40 Ω | 0.097505 H |
| Quintet Red, 7 Ω | 1:32 | 100 Ω | 0.107858 H |
| Quintet Red, 7 Ω | 1:32 | 500 Ω | 0.114142 H |

The DL-103 40 Ω cases are characterization-only and violate its cited ≥100 Ω recommended load. They must not be used as operating candidates.

The 0.363 H scenario is an inference from the manufacturer's 1:16, 10 Hz–100 kHz, 10 Ω-source, open-secondary response condition using a simplified one-pole model and the assumed 1.6 Ω primary DCR. It is not a measurement, a guaranteed minimum Lm for every production unit, or a loaded-response prediction. Under the corrected model it misses the DL-103 1:16 thresholds at both 100 Ω and 500 Ω, while the evaluated Quintet Red cases are comfortably below their respective thresholds. This contrast makes DL-103 the decisive low-frequency test case.

## 3. Additional Lm margin sensitivity

A useful initial scale estimate comes from the one-pole resistive approximation:

`Lm(0.5 dB) / Lm(1.0 dB) ≈ sqrt(10^(1/10)-1) / sqrt(10^(0.5/10)-1) = 1.456714953`

However, the controlling complete-interface network is complex-valued, so this multiplier is not exact for the actual model. The reproducible sensitivity script numerically solves the complete complex-network transfer for the 0.5 dB target. Its 1:16 results are:

| Cartridge | 1:16 load | 1 dB threshold | Exact 0.5 dB sensitivity root |
|---|---:|---:|---:|
| DL-103 | 100 Ω | 0.459896 H | 0.669876 H |
| DL-103 | 500 Ω | 0.600576 H | 0.874762 H |
| Quintet Red | 100 Ω | 0.123876 H | 0.180447 H |
| Quintet Red | 500 Ω | 0.132218 H | 0.192598 H |

The small difference from multiplying each 1 dB result by 1.456714953 is due to the complex secondary-interface impedance; the script's numerical roots are the controlling values for this model. The 0.5 dB values are a sensitivity study only. They are not approved acceptance limits and do not replace measured loaded response. The 1 dB values also remain comparison thresholds, not approved PHONO requirements.

Reproducible calculation: `analysis/phono/ll1941_lm_margin_sensitivity.py`. It reuses the current complete-interface model, independently solves the threshold roots, and regression-checks its 1 dB results against the existing function.

## 4. Critical review findings

### 4.1 The actual loaded transfer is the controlling evidence

An open-secondary LCR measurement of Lm is useful for explaining low-frequency behavior, but it cannot alone prove the loaded response. The bench protocol correctly requires loaded complex transfer measurements. Keep magnitude and phase, not magnitude-only data.

The protocol's normalization to each configuration's 1 kHz transfer is suitable for relative response, but absolute primary-to-secondary gain at 1 kHz must also be retained. Otherwise the data cannot fully replace the assumed SUT gain in the gain/noise/overload budgets.

### 4.2 Separate incremental Lm loss from total response

The existing Lm calculation compares finite Lm with the same loaded network at Lm→∞. It isolates the incremental shunt-Lm loss. It does not claim that the complete transformer plus interface is within 1 dB of 1 kHz at 20 Hz. The manufacturer open-secondary ±1 dB statement and the calculated loaded incremental-loss threshold are different test conditions and must not be added or conflated as a compliance proof.

### 4.3 The cartridge models are proxies

The 7 Ω Quintet Red and 40 Ω DL-103 values are resistive source approximations. The protocol should label results using these proxies as screening measurements, not final cartridge compatibility. Final confirmation needs representative complex cartridge impedance versus frequency, cable capacitance, and the actual final MM input network. The existing 31.24 pF E88CC input capacitance is an estimate; fixture and layout capacitance must be measured or bounded.

### 4.4 Low-frequency test level must be flux-controlled

For a transformer, core flux is proportional to V/f for a sinusoid in the linear region. At the same primary voltage, 20 Hz produces 50 times the flux of 1 kHz; 10 Hz produces 100 times the flux. Therefore the data-sheet template's suggested 1 kHz millivolt levels must not simply be repeated at 20 Hz or 10 Hz. Define the low-frequency sweep from a conservative V/f envelope, increase level gradually, and stop if gain compression, waveform distortion, or abnormal current appears. Record primary voltage and frequency for every point. Do not infer a safe voltage from a 1 kHz test.

### 4.5 Resolve the 1:32 parallel-primary details

Before paralleling the two primary windings, measure each winding's DCR separately, verify polarity/phase against the manufacturer's connection drawing, and check winding symmetry. Record individual and combined DCR. This helps detect a wiring error or winding mismatch that would otherwise be hidden by a single parallel-combination resistance value.

### 4.6 Improve measurement uncertainty and decision guard-banding

The protocol requests uncertainty and repeatability but does not define a usable uncertainty budget. At minimum include analyzer gain/phase accuracy, source-resistor tolerance, fixture residuals, load-resistor tolerance, capacitance uncertainty, calibration status, repeatability and temperature. Report expanded uncertainty and its coverage factor.

If the 1 dB analytical screen is used for engineering comparison, do not call a borderline result a pass: show measured 20 Hz relative loss and uncertainty separately. A conservative comparison is measured loss magnitude plus expanded uncertainty no greater than the chosen comparison limit. This is a proposed decision rule, not an approved requirement.

### 4.7 A single transformer characterizes one specimen

A measurement of one LL1941 establishes the behavior of that specimen under the stated conditions. It does not establish manufacturing spread, lot variation, ageing or production acceptance limits. If the design depends on a narrow Lm margin, obtain multiple samples or manufacturer tolerance data before freezing the transformer choice.

### 4.8 Do not over-expand the test into unapproved insulation testing

The current protocol appropriately restricts the work to isolated low-voltage characterization and warns against unauthorized hipot testing. Retain that restriction. No mains/HV preamplifier probing is part of this test. Any insulation test requires explicit manufacturer-permitted conditions and qualified authorization.

## 5. Recommended bench execution order

1. Confirm exact LL1941 identity, physical condition and manufacturer terminal drawing.
2. With the unit disconnected from all powered equipment, record individual winding DCR, continuity and phase/polarity; independently inspect the fixture and grounding before energizing it.
3. Measure low-level turns ratio in both prescribed connections and record actual ratio.
4. Measure open-secondary complex primary impedance at multiple frequencies and low levels; derive Lm only with the instrument equivalent-circuit mode and fixture correction stated.
5. Measure leakage inductance with explicit shorted-winding configuration; measure relevant winding/interwinding capacitances only where fixture accuracy is adequate.
6. Measure loaded complex frequency response for the corrected 1:16 and 1:32 E96 networks and 7 Ω/40 Ω resistive source proxies. Preserve raw complex data and absolute 1 kHz gain.
7. Perform V/f-controlled level sweeps at 20 Hz, 30 Hz and other relevant points; establish compression/distortion onset without exceeding conservative flux limits.
8. Repeat key points after fixture reconnection and calculate measurement uncertainty.
9. Compare each actual measured loaded response directly with the intended cartridge/load envelope; use Lm thresholds only as a cross-check.
10. Update SUT gain, noise, overload and full-chain calculations from measured data before recommending a ratio/load. Do not close G2 from transformer data alone.

## 6. Status and next-stage boundary

**Completed:** repository review; numerical threshold audit; exact 0.5 dB sensitivity derivation; critical review of the bench protocol and unfilled data-sheet template; proposed refinements documented.

**Pending external physical evidence:** actual LL1941 unit identity; qualified low-voltage fixture; calibrated instruments; raw DCR/ratio/Lm/leakage/capacitance data; loaded complex response; level-dependence and repeatability data.

**Not performed:** no transformer measurement, SPICE simulation, listening test, hardware modification, or safety certification. The calculation remains analytical. No cartridge load, ratio, PHONO requirement or G2 gate is approved by this review.

**Next logical engineering stage:** execute the low-voltage characterization on the actual LL1941 when the specimen and competent test setup are available; then replace proxy-based SUT transfer assumptions with measured data and rerun the dependent G2 noise, overload and gain analyses.


## 7. Corrected Lm guard-band values — 49.3 kΩ physical input resistor (2026-12-02)

The previous numerical Lm table used a 47 kΩ external resistor while also including the 1 MΩ grid-return branch. The actual MM input candidate uses 49.3 kΩ, which compensates for that grid branch to give approximately 47 kΩ effective resistive termination at 1 kHz. The current model and sensitivity script now use the 49.3 kΩ physical resistor and corrected E96 branches.

For the decisive DL-103 1:16 / 100 Ω label (59 kΩ ∥ 49.3 kΩ), the corrected primary-referred thresholds are:
- ≤1.0 dB additional loss at 20 Hz: 0.463302 H;
- ≤0.5 dB sensitivity at 20 Hz: 0.674837 H;
- hypothetical 0.363 H scenario: −1.5284 dB additional loss at 20 Hz.

For Quintet Red 1:16 / 100 Ω, the corresponding values are 0.124122 H (1 dB) and 0.180805 H (0.5 dB). The 1:16 / 500 Ω thresholds are unchanged at 0.600576 H / 0.874762 H for DL-103 and 0.132218 H / 0.192599 H for Quintet Red.

The corrected 1:16 / 100 Ω network gives 104.571 − j1.364 Ω at 1 kHz and the assumed worst-low DCR/temperature/resistor corner gives 103.163 Ω real. The uncertainty budget and guard-band principles in Section 4.6 remain applicable; these deterministic corners are not a statistical production-yield estimate.

The 0.363 H scenario remains an inference from the different manufacturer open-secondary test condition, not a measured transformer parameter. Actual loaded response remains the decisive evidence. No physical LL1941 measurement, SPICE simulation or G2 gate closure is claimed.
