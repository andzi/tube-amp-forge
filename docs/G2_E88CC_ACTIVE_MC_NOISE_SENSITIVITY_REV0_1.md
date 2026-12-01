# G2 — E88CC Active-MC Noise Sensitivity at JJ Datasheet Typical Point

**Revision:** 0.1  
**Recorded:** 2026-12-01T16:20:00+02:00 (Europe/Vilnius)  
**Status:** Empirical-model sensitivity calculation; not a JJ noise prediction  
**Gate:** G2 PHONO MM/MC — OPEN  
**Calculation:** `analysis/phono/e88cc_active_mc_noise_sensitivity.py`

## 1. Objective

Test how strongly the existing direct-active MC noise screen depends on the E88CC operating point. The original screen uses the preliminary MM candidate point (Ia = 1.6313 mA, gm = 4.3784 mS), derived from an unvalidated third-party Koren model. The JJ E88CC datasheet's published typical point is Ia = 15 mA and gm = 12.5 mS at Ua = 90 V and Ug = −1.3 V.

The comparison applies the same Blencowe empirical average-triode noise equation to both points. It does **not** assert that either point's noise is known for a JJ production tube, nor that the datasheet typical point is a feasible MC-stage bias.

## 2. Inputs and evidence classification

| Input | Existing candidate | JJ published typical |
|---|---:|---:|
| Anode current Ia | 1.6313 mA | 15.0 mA |
| Transconductance gm | 4.3784 mS | 12.5 mS |
| Source | Koren-derived project Q-point | JJ E88CC datasheet typical point |
| Status | Model-dependent candidate | Manufacturer typical specification |

Common empirical model inputs from the existing Blencowe screen:
- `sigma = 0.6`
- `K = 6.2e-14`
- Cathode temperature model: 1000 K as specified in the existing project calculation.
- Noise integration: 200 Hz–20 kHz, rectangular bandwidth.
- Cartridge source resistance proxies: 40 Ω (DL-103) and 7 Ω (Quintet Red), at 293.15 K.

The JJ datasheet typical point is not a guaranteed operating point or noise specification. The Blencowe coefficients describe an empirical average-triode model, not JJ-specific measured data.

## 3. Method

The same empirical input-referred voltage-noise PSD is used:

`S_e(f) = [3.5×10⁻²⁰ gm/σ + K Ia²/f] / gm²`

The 1 kHz amplitude spectral density is `sqrt(S_e(1000 Hz))`.

For a rectangular band from `f1` to `f2`, integrate the white and 1/f terms separately:

`EIN² = [3.5×10⁻²⁰/(σ gm)](f₂−f₁) + [K Ia²/gm²] ln(f₂/f₁)`

The cartridge's resistor-only thermal noise over the same bandwidth is:

`Esource = sqrt[4 k T Rc (f₂−f₁)]`

The added-noise penalty is:

`Penalty = 10 log10[1 + (EIN/Esource)²]`

## 4. Results

| Quantity | Existing candidate point | JJ typical point |
|---|---:|---:|
| 1 kHz noise density | 4.683 nV/√Hz | 9.693 nV/√Hz |
| 200 Hz noise density | 7.507 nV/√Hz | 21.238 nV/√Hz |
| 20 kHz noise density | 3.709 nV/√Hz | 3.022 nV/√Hz |
| Integrated 200 Hz–20 kHz | 0.55084 µV RMS | 0.70961 µV RMS |

The JJ typical-point case is 1.289× the candidate's integrated noise (approximately +2.20 dB). Its 1 kHz density is 2.07× higher. At 20 kHz it is slightly lower because the model's white-noise term depends inversely on gm while its 1/f term depends on Ia²/gm².

| Cartridge source proxy | Thermal noise, 200 Hz–20 kHz | Candidate-point penalty | JJ-typical-point penalty |
|---|---:|---:|---:|
| DL-103, 40 Ω | 0.11323 µV RMS | 13.921 dB | 16.050 dB |
| Quintet Red, 7 Ω | 0.04737 µV RMS | 21.343 dB | 23.530 dB |

Both operating-point cases remain far above a low-added-noise direct-MC target. Moving the MM E88CC to the JJ published typical point does not rescue the present direct-active MC concept under this empirical model.

## 5. Cross-checks

1. The integrated noise is evaluated analytically from the closed-form integral of the white and 1/f terms; it is not numerically sampled.
2. The 40 Ω and 7 Ω source-noise values are independently calculated from `sqrt(4*k*T*Rc*B)` at 293.15 K and 19.8 kHz bandwidth.
3. The added-noise penalty is calculated from the ratio of amplifier-noise power to cartridge-source-noise power, not by adding RMS voltages arithmetically.
4. The existing candidate-point results reproduce the values in `docs/G2_ACTIVE_MC_E88CC_INPUT_NOISE_FEASIBILITY_REV0_1.md` within rounding.

## 6. Engineering interpretation

- The existing direct-active MC rejection is not an artefact of using only the low-current MM candidate point. The JJ datasheet typical point gives a higher integrated noise estimate with the same empirical equation.
- The result is not proof that all tube active-MC circuits are infeasible. A dedicated circuit using a different device, operating point or parallel configuration requires its own validated noise model and complete input-referred noise budget.
- The Blencowe empirical constants, Koren-derived candidate gm/current, and JJ typical point each have distinct uncertainty. This calculation does not collapse those uncertainties into a statistical confidence interval.
- The result strengthens the case for retaining a SUT as the leading MC candidate for these low-output cartridges, pending loaded transformer characterization and full-system noise measurement.

## 7. Limitations and next evidence

- No JJ E88CC sample noise spectrum or tube-to-tube distribution is available.
- The Blencowe model is an empirical average-triode model, not a JJ-specific manufacturer specification.
- The JJ datasheet typical point does not establish a feasible MC-stage DC load line, gain, dissipation, grid-current margin or stability.
- Source impedances are resistive proxies; cartridge impedance versus frequency is not included.
- Noise from grid stopper, cathode/plate resistors, heater coupling, B+ ripple, microphonics and layout is omitted.
- No SPICE noise simulation or physical measurement was performed.

The next useful active-MC work requires measured tube noise at a defined candidate operating point or a defensible manufacturer-specific noise source. Without that evidence, additional precision in this empirical estimate is not justified.

## 8. Provenance

- JJ Electronic, *E88CC R.F. double triode*, manufacturer datasheet, typical point (90 V, −1.3 V, 15 mA, gm 12.5 mS): `docs/datasheets/jj-electronic_e88cc.pdf`; transcription: `docs/datasheets/JJ_E88CC_6922_DATASHEET_TRANSCRIPTION.md`.
- Blencowe, “Noise in Triodes with Particular Reference to Phono Preamplifiers,” JAES 61(11), November 2013; user-supplied PDF and existing project transcription/calculation.
- Existing candidate noise screen: `docs/G2_ACTIVE_MC_E88CC_INPUT_NOISE_FEASIBILITY_REV0_1.md`.
- Reproducible calculation: `analysis/phono/e88cc_active_mc_noise_sensitivity.py`.

**Classification:** manufacturer typical specification; empirical noise-model estimate; analytical integration; resistive-source thermal-noise calculation; engineering judgment. No circuit or MC architecture is approved.
