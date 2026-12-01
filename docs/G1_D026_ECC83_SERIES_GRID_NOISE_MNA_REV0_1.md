# D-026 ECC83S Line-Stage Tube Noise — Series Grid-Source MNA Screen

**Revision:** 0.1  
**Date:** 2026-12-01  
**Status:** Analytical empirical-noise propagation; candidate model only  
**Affected requirements:** PERF-006; D-026 G1 line-stage candidate  
**Calculation:** `analysis/line_stage/d026_ecc83_series_grid_noise_mna.py`

## 1. Objective and modelling correction

Propagate the Blencowe average-triode ECC83 noise model through the complete D-026 small-signal MNA, including the closed global-feedback loop, coupling networks, grid stoppers, output load and stated nominal/stress parasitics.

The equivalent input-noise voltage is represented as an **ideal series voltage source in each grid lead**, between the external grid network and a separate internal triode-grid node. Each source is enforced by an MNA auxiliary current unknown. This preserves the external grid network, grid return, coupling impedance, tube input capacitances and cathode movement. It does not clamp any grid node to ground or assume the cathode is AC-grounded.

This is the physically appropriate series-source representation for the model's grid-referred voltage-noise term. The previous simplified idea of clamping a grid node to 1 V is not used.

## 2. Source model and inputs

Blencowe's paper gives the average-triode anode-current PSD:

`S_ia(f) = 3.5e-20 * gm / sigma + K * Ia^2 / f`

Grid-referred voltage PSD is `S_eg = S_ia / gm^2`. For a single ECC83 triode section, the paper's stated approximately 3 dB correction is applied as a factor of 2 to PSD.

| Triode | Ia | gm | sigma | K | PSD multiplier |
|---|---:|---:|---:|---:|---:|
| Q1 gain | 0.77408 mA | 1.40449 mS | 1.0 | 3.8e−14 | 2 |
| Q2 gain | 0.77408 mA | 1.40449 mS | 1.0 | 3.8e−14 | 2 |
| Q3 follower | 2.00907 mA | 1.99931 mS | 1.0 | 3.8e−14 | 2 |

Q-point currents and derivatives are from the project's D-026 Koren-model MNA report rev 0.3. They are model-derived nominal values, not measured or JJ-guaranteed tube data.

The source model is applied only over 200 Hz–20 kHz, the bandwidth used by the paper. No extrapolation below 200 Hz is made.

## 3. MNA model and scenarios

The 9-node D-026 circuit from `analysis/line_stage/ecc83_global_feedback_ac_mna.py` is extended with three internal grid nodes and three ideal series-noise-source current unknowns. The model retains:
- all three triode gm and gp linearizations and Cgk/Cga/Cak capacitances;
- 68 kΩ plate resistors, 2.26 kΩ gain cathode resistors and 40.2 kΩ follower cathode resistor;
- 1 MΩ external grid returns, 0.47 µF interstage/input coupling, 220 µF output coupling;
- 30 kΩ / 22 µF global feedback and 22 pF external stage-2 grid-to-plate compensation;
- 100 kΩ output load;
- scenario source resistance, grid stoppers, lumped node stray capacitance and output-stage input capacitance.

| Parameter | Nominal | Stress |
|---|---:|---:|
| Source resistance | 1.0 kΩ | 5.0 kΩ |
| Grid stopper | 1.0 kΩ | 4.7 kΩ |
| Internal-node stray capacitance | 5 pF | 15 pF |
| Output-stage input capacitance | 10 pF | 50 pF |
| Output-stage input resistance | 100 kΩ | 100 kΩ |

The output noise is calculated at the internal D-026 output node. Noise sources are assumed mutually uncorrelated and RSS-combined. The A-weighting is a mathematical analog A-weighting function normalized to approximately 0 dB at 1 kHz; no analyzer conformance is claimed.

## 4. Results

Unweighted and A-weighted output noise, integrated 200 Hz–20 kHz:

| Noise source | Nominal unweighted | Nominal A-weighted | Stress unweighted | Stress A-weighted |
|---|---:|---:|---:|---:|
| Q1 gain triode | 14.0788 µV | 11.3035 µV | 14.0942 µV | 11.3077 µV |
| Q2 gain triode | 0.7815 µV | 0.6249 µV | 0.7981 µV | 0.6324 µV |
| Q3 follower | 0.0829 µV | 0.0540 µV | 0.0923 µV | 0.0588 µV |
| **RSS total** | **14.1007 µV** | **11.3209 µV** | **14.1171 µV** | **11.3256 µV** |

The Q1 source dominates. Q2 noise is strongly reduced by the following stage and global feedback. Q3 follower noise is also strongly suppressed by the global feedback loop because the follower is inside that loop.

At approximately 1 kHz, the magnitudes of the transfer from each 1 V series grid-noise source to the D-026 output are:

| Source | Nominal transfer | Stress transfer |
|---|---:|---:|
| Q1 | 13.495 V/V | 13.491 V/V |
| Q2 | 0.7431 V/V | 0.7456 V/V |
| Q3 | 0.04335 V/V | 0.04380 V/V |

The very low Q3 transfer is not the standalone cathode-follower gain; it is the closed-loop noise transfer including the global feedback path.

## 5. Cross-checks

1. **Blencowe integration identity:** analytic integration of the white-plus-1/f grid PSD reproduces the paper's Eq. (6) form. The 200 Hz–20 kHz grid-referred EIN is approximately 1.04554 µV RMS for either gain triode and 1.02306 µV RMS for the follower.
2. **Signal-transfer reference:** Q1's 1 kHz series-noise transfer is +22.604 dB, within approximately 0.018 dB of the existing D-026 closed-loop +22.586 dB input-to-output MNA gain. The small difference is attributable to the noise-source reference plane being inserted at the grid lead, downstream of the external source resistance and input coupling.
3. **Feedback-path cross-check:** with the global feedback branch opened, the Q3 1 kHz noise-source transfer is 0.9730 V/V (−0.238 dB); with feedback closed it is 0.04335 V/V (−27.261 dB). The approximately 27.02 dB reduction is consistent with the follower being inside the global feedback loop.
4. **Integration convergence:** increasing the logarithmic integration grid from 1,001 to 10,001 points changes the reported A-weighted values by less than 3e−9 relative in the tested scenarios.
5. **MNA formulation:** each noise source is imposed as a voltage constraint between the external and internal grid nodes; all circuit node voltages and source currents are solved simultaneously.

## 6. PERF-006 interpretation and limitations

The D-026 tube-generated contribution is approximately 11.32 µV RMS A-weighted over the paper's 200 Hz–20 kHz band at the internal line-stage output. This is a **partial internal-node noise result**, not a PERF-006 result. It cannot be directly subtracted from the 35.5656 µV RMS system ceiling until the exact output connector transfer, analyzer integration band and remaining noise sources are included.

Excluded:
- all passive resistor thermal noise, including grid stoppers, plate/cathode resistors and feedback network;
- noise below 200 Hz and above 20 kHz;
- E88CC volume buffer, tone network, RCA/XLR output stages, source selector, relays and source impedances;
- PSU ripple, heater hum, magnetic coupling, microphonics, grid-current noise, tube spread and ageing;
- actual frequency-dependent D-026 output-stage loading beyond the stated lumped scenario.

The empirical Blencowe constants describe an average historical triode population and are not a guaranteed prediction for current JJ ECC83S samples. The gm and Ia values are third-party Koren-model operating-point estimates. No noise measurement, SPICE noise analysis, physical validation or safety review was performed.

## 7. Engineering disposition

Use the series-grid-source MNA formulation for further D-026 tube-noise propagation; do not use a grounded-grid clamp approximation. Carry 11.32 µV RMS A-weighted (200 Hz–20 kHz) as the nominal/stress **tube-only internal-output partial**. Next integrate resistor thermal noise with the same full MNA and output reference plane, then combine D-026 with the G3 buffer/tone and output-stage contributions using consistent bandwidth and weighting. No requirement or design decision is changed.

## 8. Sources

1. Merlin Blencowe, “Noise in Triodes with Particular Reference to Phono Preamplifiers,” *Journal of the Audio Engineering Society*, Vol. 61, No. 11, November 2013, pp. 911–916; project application recorded in `docs/G2_MM_BLENCOWE_NOISE_SCREEN_REV0_1.md`.
2. `docs/G1_ECC83S_GLOBAL_FEEDBACK_AC_MNA_REV0_3.md`, D-026 Q points, small-signal model, nominal/stress scenarios and limitations.
3. `analysis/line_stage/ecc83_global_feedback_ac_mna.py`, source MNA topology and model parameters.

No SPICE simulation, physical measurement, requirement verification, design approval or G1/G3 gate closure is claimed.
