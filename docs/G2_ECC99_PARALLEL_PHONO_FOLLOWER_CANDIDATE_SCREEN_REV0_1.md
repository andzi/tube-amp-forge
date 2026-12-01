# G2 — Exploratory ECC99 Parallel Final Follower Candidate

**Revision:** 0.1  
**Recorded:** 2026-11-30T23:59:00+02:00 (Europe/Vilnius)  
**Status:** Exploratory Koren-model candidate only; manufacturer-curve validation required  
**Gate:** G2 PHONO / G5 power budget — OPEN

## 1. Objective

Develop a higher-headroom final cathode follower after the existing ECC83S Q4 candidate was found to exceed its positive-grid boundary at normal MM/MC reference levels. The candidate must support the 4.6 V RMS Q4 grid-drive stress case associated with Quintet Red / LL1941 1:16 at the assumed 5× cartridge-output multiplier.

## 2. Proposed exploratory topology

One JJ ECC99 per channel, both triode sections paralleled:
- B+ = 250 V to both plates.
- Grid DC reference = +80 V, distinct from the +40 V heater elevation.
- Target quiescent grid-to-cathode voltage = −7.0 V.
- Each section cathode connected to the common output node through 22 Ω ballast.
- Common cathode return resistor calculated from the Koren-model current.
- 22 µF output coupling into the existing 100 kΩ analysis load.
- Proposed Q4 grid-return resistor = 200 kΩ, not 1 MΩ, to control the ECC99's larger input capacitance.

This is a candidate for further engineering, not an approved circuit.

## 3. Koren-model operating point

Using the curated third-party JJ-ECC99 Koren parameters (MU=23.21, EX=1.482, KG1=460.3, KP=178.32, KVB=300, VCT=0), the target point gives:

| Parameter | Per triode section / common node |
|---|---:|
| Grid reference | +80.0 V |
| Target Vgk | −7.0 V |
| Cathode voltage, per section | 87.0 V |
| Plate-to-cathode voltage | 163.0 V |
| Anode current per section | 2.3743 mA |
| Total current per channel | 4.7487 mA |
| gm per section | 2.7195 mS |
| rp per section | 7.295 kΩ |
| Plate dissipation per section | 0.387 W |
| Common cathode node | 86.9478 V |
| Calculated common cathode resistor | 18.310 kΩ |
| Common resistor dissipation | 0.413 W |

The two 22 Ω ballast resistors dissipate only about 0.12 mW each at this modelled quiescent current. Component ratings, thermal derating and startup stress are not selected.

The model-derived small-signal output resistance, including the two 22 Ω ballast resistors and common cathode resistor, is approximately 184 Ω before wiring and contact resistance. Small-signal gain into 100 kΩ at 1 kHz is 0.9407 V/V (−0.53 dB).

## 4. Quasi-static overload screen

The Koren equations were solved over 8192 equally spaced phases for a 4.600 V RMS sine at the follower grid. The 100 kΩ output load was included as an AC load around the quiescent output node.

| Result | Model estimate |
|---|---:|
| Grid input | 4.600 V RMS |
| Output | 4.3272 V RMS |
| Output peak | −6.12 V to +6.12 V |
| Per-section current range | 2.1768–2.5722 mA |
| Vgk range | superseded; corrected phase solution is −7.901 V to −7.110 V |
| H2–H10 THD | 0.03741% |

The model predicts that the candidate remains below Vgk=0 for this stress case. It does not model grid current, grid conduction or realistic clipping recovery. The result is not a validated overload or THD prediction.

## 5. Grid-return resistor and capacitance

JJ's ECC99 datasheet gives typical Cgk=5.8 pF and Cga=5.1 pF. For a cathode follower the plate is at AC ground, so the correct first-order grid input capacitance is Cga + Cgk(1−Av), not Cgk + Cga(1−Av). The earlier candidate screen used the reversed assignment and is corrected here. With the calculated 1 kHz follower gain Av=0.93884, Cgrid≈5.455 pF.

If treated as an isolated resistor-capacitance pole with an ideal zero-impedance source, a 1 MΩ grid return would give approximately 29.2 kHz and −1.72 dB at 20 kHz; 200 kΩ would give approximately 145.9 kHz and −0.0809 dB. These are not the actual loaded-chain figures.

The Q3 ECC83S plate source resistance is approximately 180 kΩ || 68.7 kΩ = 49.72 kΩ. With the 200 kΩ Q4 grid return, the effective resistance driving the Q4 input capacitance is approximately 39.82 kΩ, giving a loaded pole of approximately 732.7 kHz and only −0.00323 dB additional attenuation at 20 kHz. However, the 200 kΩ grid return loads the Q3 plate and reduces Q3 gain by approximately 1.507 dB relative to the earlier 1 MΩ load assumption.

The Q4 grid-return resistor's thermal noise must also include the finite Q3 source impedance. With the 22 µF coupling capacitor, the calculated resistor-only contribution is approximately 1.497 µV RMS, output-referred, 200 Hz–20 kHz at 293.15 K. The earlier 7.494 µV estimate assumed an ideal zero-impedance source and is superseded.

The 200 kΩ value remains a proposal. Reference-source noise, Q3 tube/resistor noise, actual tube/socket capacitance and the complete high-frequency response still require calculation.

## 6. Power and heater impact

Replacing the existing ECC83S Q4 section with one ECC99 per channel (both sections paralleled) changes the preliminary phono budget as follows:

- ECC99 heater: 0.8 A at 6.3 V per tube.
- Stereo ECC99 heater addition: 1.6 A at 6.3 V = 10.08 VA.
- Existing stereo PHONO heater load: 7.56 VA.
- Revised candidate stereo PHONO heater load: approximately 17.64 VA.
- Existing Q4 B+ current: approximately 4.018 mA stereo.
- New ECC99 Q4 B+ current: approximately 9.497 mA stereo.
- Revised preliminary total PHONO B+ current: approximately 38.17 mA stereo, an increase of approximately 5.48 mA.

These are model-derived nominal DC loads only. Transformer RMS current, heater wiring, inrush, regulation, ripple, thermal margin and safety are not calculated here.

## 7. Critical model limitation

The candidate operating point is at Vgk=−7 V and Vpk=163 V, well away from the single JJ typical point (150 V, −4 V, 18 mA) used in the existing model-validation report. The Koren model's agreement at its typical point does not validate this low-current operating region.

JJ's official ECC99 datasheet includes transfer and plate-characteristic curves, but the project has not yet digitized those curves at this operating region. The modelled 2.374 mA per section must therefore not be treated as a reliable JJ current prediction. The exact cathode resistor, current, gm, output impedance and distortion remain unresolved until the curves are extracted, calibrated and compared against the model.

ECC99-specific noise at this operating point is also not established by the current Blencowe table; no tube-noise prediction is made.

## 8. Engineering disposition

Carry this parallel ECC99 follower as the leading **exploratory** Q4 redesign candidate because the Koren calculation indicates materially greater voltage headroom than the rejected ECC83S follower, while maintaining a manageable output impedance and dissipation. Do not freeze the Q-point or resistor values until:
1. JJ ECC99 transfer and plate curves are digitized with axis calibration and extraction uncertainty.
2. The Koren model is compared against multiple points around Vpk≈160–170 V and Vgk≈−6 to −14 V.
3. The operating point is recalculated from validated manufacturer-curve data.
4. The full nonlinear waveform and distortion are recalculated with a validated model or measurement evidence.
5. The updated tube-noise, heater, B+, reference-supply, thermal and single-fault budgets are integrated.

## 9. Reproducible calculation

- analysis/phono/ecc99_parallel_phono_follower_screen.py — exploratory Koren-model DC, quasi-static waveform, output impedance and grid-resistor noise screen.
- JJ ECC99 official datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc99.pdf
- Existing model provenance/typical-point comparison: docs/G4_RCA_ECC99_PARALLEL_CATHODE_FOLLOWER_SCREEN_REV0_1.md and analysis/models/validate_jj_koren_models.py.

No SPICE simulation, physical measurement, curve digitization, safety review or G2 gate closure is claimed.


## Same-point tube-family model comparison — 2026-11-30T23:59:30+02:00

At the same exploratory (V_{pk}=163) V, (V_{gk}=-7) V point, the three currently curated project Koren models predict:

| Model | Ia per section | gm | rp | Interpretation |
|---|---:|---:|---:|---|
| JJ ECC83S | effectively cut off | effectively zero | extremely high | Not a viable follower at this required negative grid bias |
| JJ E88CC | 0.0552 mA | 0.105 mS | 206 kΩ | Far too little transconductance for a useful low-impedance follower |
| JJ ECC99 | 2.3743 mA | 2.720 mS | 7.295 kΩ | Only one of these three models that gives a plausible follower operating point |

This comparison explains why ECC99 is the leading tube-family candidate for further investigation. It does **not** validate the ECC99 low-current point; the official JJ plate/transfer curves must be digitized and compared before using the point or model for final design.


## Bias sweep follow-on — 2026-11-30T23:59:58+02:00

The original −7.0 V case above is retained as the initial exploratory point. The subsequent bias sweep in docs/G2_ECC99_PARALLEL_PHONO_FOLLOWER_BIAS_SWEEP_REV0_1.md compares −7.0, −7.5 and −8.0 V. Carry **−7.5 V** as the provisional target for manufacturer-curve validation: modelled output resistance 303 Ω, H2–H10 THD 0.04424%, and approximately 0.994 V negative-grid margin at the 4.6006 V RMS Q4 drive case. The −7.5 V model point is Ia=1.2512 mA per section, Vpk=162.5 V, Rk=34.954 kΩ for the parallel pair. Its corrected instantaneous Vgk range at 4.6006 V RMS input is −7.901 to −7.110 V; the former −0.994 V peak estimate is invalid because it ignored cathode tracking.

The calculation script analysis/phono/ecc99_parallel_phono_follower_screen.py has been updated to use the −7.5 V target and the exact 4.6006 V RMS stress input. These values remain exploratory Koren-model outputs and must be replaced/recalculated after JJ curve validation.


## Cathode-follower Miller-capacitance correction — 2026-12-01

The original version reversed the roles of the ECC99 grid-cathode and grid-anode capacitances in the follower input-capacitance estimate. Since the plate is AC-grounded, Cga contributes directly and Cgk is bootstrapped by the cathode: Cgrid = Cga + Cgk(1−Av). The corrected value is 5.455 pF at Av=0.93884, giving 145.9 kHz and −0.0809 dB at 20 kHz with 200 kΩ. The output-referred grid-return resistor noise is 7.494 µV RMS, essentially unchanged. The DC operating point, quasi-static waveform, THD, and power estimates are not affected by this capacitance-only correction.


## Nonlinear solver bracket correction — 2026-12-01

A reproducibility check found that the original inner current solver used a fixed 0.1 A upper bracket. During the outer cathode-node root solve, low trial-node voltages can make the ideal Koren equation predict more than 0.1 A because this model has no realistic positive-grid-current limiting. The inner root was therefore not bracketed at those intermediate trial points, and the checked-in script could raise a bracketing exception instead of completing the phase sweep.

The script now sets its upper current bound high enough to force Vpk≤0 at the trial node, where the model current is zero. The full 8192-phase sweep was independently rerun with this corrected bracket and the corrected cathode-follower capacitance equation. At the −7.5 V exploratory point it reproduces Ia=1.25124 mA/section, Rk=34.9543 kΩ, output=4.31913 V RMS, section current range 1.13343–1.36926 mA and H2–H10 THD=0.044239%. The solver bracket is only a numerical device; the unrealistic intermediate positive-grid current is not a physical operating condition and does not constitute a grid-current model.

The earlier reported DC and quasi-static values are numerically reproduced by the corrected implementation, but the prior checked-in script was not executable over its full requested sweep with its fixed bracket. No LTspice simulation, grid-current model, physical measurement or manufacturer-curve validation has been performed.


## Q3 source-loading and grid-return-noise correction — 2026-12-01

The original full-chain 1 kHz headroom calculation used Q3 gain with a 1 MΩ AC load, while the proposed ECC99 Q4 grid return is 200 kΩ. This was inconsistent: the Q4 grid-return resistor is connected to the Q3 plate through the 22 µF coupling capacitor and loads Q3. The Q3 source resistance is approximately 49.72 kΩ; changing its external load from 1 MΩ to 200 kΩ changes the effective plate load from 47.37 kΩ to 39.82 kΩ. The Q3 gain therefore falls from 67.109 to 56.420 V/V (−1.507 dB).

The 4.6006 V RMS input used in the original Q4 nonlinear screen is retained as a standalone, more severe follower stress case; it is not the actual full-chain Q4 drive after this loading is included. The corrected 5× Quintet Red / LL1941 1:16 full-chain Q4 grid drive is 3.8678 V RMS. The 200 kΩ grid-return resistor noise calculation has also been corrected to include the finite Q3 source resistance and 22 µF coupling capacitor; the output-referred contribution is 1.497 µV RMS, not the earlier ideal-source 7.494 µV RMS.

The full-chain gain and headroom correction is recorded separately in docs/G2_ECC99_Q3_LOAD_AND_FULL_CHAIN_GAIN_CORRECTION_REV0_1.md and analysis/phono/ecc99_q3_loading_full_chain_correction.py. These remain analytical Koren/small-signal calculations; no LTspice run or physical measurement is claimed.


## Reproducible loaded-chain Q4 case — 2026-12-01

The exploratory follower script now accepts --input-rms and --grid-return-ohm. For the leading 470 kΩ full-chain candidate, use:

```bash
python analysis/phono/ecc99_parallel_phono_follower_screen.py --input-rms 4.367345 --grid-return-ohm 470000
```

This evaluates the corrected 5× Quintet Red / LL1941 1:16 Q4 drive for the 470 kΩ grid-return option. The 4.6006 V RMS default remains a separate standalone stress case. The finite Q3 source impedance is included in the grid-return resistor-noise calculation.


## Instantaneous Vgk correction — 2026-12-01

The earlier screen reported Q4 Vgk by adding the full grid-input sine to the quiescent Vgk while treating the cathode as fixed. This is incorrect for a cathode follower. The corrected solver now returns the instantaneous section cathode voltage (common cathode node plus the 22 Ω ballast drop) and calculates Vgk(t)=Vg(t)−Vk(t).

For the 4.600623691 V RMS standalone stress input at the −7.5 V Q-point, the 8192-phase Koren calculation gives Vgk from −7.90097 to −7.10984 V, rather than the previously stated approximately −13.51 to −0.49 V. The DC point, output waveform, current range and H2–H10 THD are unchanged. This corrects only the Vgk interpretation and headroom conclusion.

The solver code is updated in analysis/phono/ecc99_parallel_phono_follower_screen.py. The phase-by-phase equations were independently rerun in Python; the checked-in CLI script itself has not yet been executed as a file in this runtime. No grid-current model, manufacturer-curve validation, LTspice simulation or physical measurement is claimed.
