# Integrated Independent-Branch RCA Noise Budget — G3 + D-026 + ECC99

**Revision:** 0.1  
**Date:** 2026-12-01  
**Status:** Analytical partial noise budget; independent-branch candidate model only  
**Affected requirements:** PERF-006; G3/D-026/G4 RCA signal path  
**Calculation:** `analysis/line_stage/g3_tone_d026_ecc99_independent_branch_noise_mna.py`

## 1. Objective and reference plane

Recalculate the maximum-volume T-pad, E88CC, passive tone network, D-026 ECC83, and ECC99 output-stage resistor/tube noise with the independent-cathode ECC99 topology. The output reference plane is the RCA connector into 10 kΩ.

The common empirical tube-noise integration band is 200 Hz–20 kHz. A-weighting is mathematical analog weighting normalized at 1 kHz; this is not analyzer conformance. The bias-reference source transfer is additionally evaluated from 20 Hz–20 kHz because it does not use the restricted empirical tube-noise model.

## 2. Circuit and noise-source method

The integrated MNA includes:
- G3 passive tone network, 150 Ω assumed E88CC buffer source impedance and maximum-volume T-pad equivalent (R_{th}=25,k\Omega);
- E88CC average-population Blencowe noise estimate and 6.8 kΩ cathode-resistor thermal noise;
- D-026 three ECC83 sections, actual input/interstage coupling networks, 30 kΩ / 22 µF feedback, 22 pF compensation and nominal/stress parasitics;
- two independent ECC99 sections with JJ datasheet capacitances, 5.6 kΩ cathode resistors, individual 22 Ω / 470 µF output branches and 10 kΩ RCA load;
- two 3.9 MΩ grid-return resistors in parallel per grid (1.95 MΩ effective per grid), two 1 kΩ grid stoppers and an ideal AC-grounded +96.41 V reference.

Resistor noise is represented by independent Norton sources. Direct resistors use (4kT/R); series-RC branches use (4kTR/|Z_{branch}|^2). Tube noise is inserted as ideal series grid-voltage sources using MNA auxiliary current unknowns, not by clamping grids to ground.

The ECC99 Blencowe noise coefficients are not specified by JJ. Two sensitivity proxies are shown: the project's ECC83 coefficients ((\sigma=1,K=3.8\times10^{-14})) and E88CC coefficients ((\sigma=0.6,K=6.2\times10^{-14})). Neither is an ECC99-specific validated model.

## 3. A-weighted noise results

RMS contributions at the RCA connector, 290 K, 200 Hz–20 kHz:

| Contribution | Nominal | Stress |
|---|---:|---:|
| Maximum-volume T-pad | 13.2778 µV | 13.2270 µV |
| E88CC intrinsic tube noise | 3.3686 µV | 3.3550 µV |
| E88CC 6.8 kΩ cathode resistor | 0.1592 µV | 0.1585 µV |
| Tone-network resistor RSS | 10.8306 µV | 10.7883 µV |
| D-026 resistor RSS | 10.2286 µV | 14.8865 µV |
| ECC99 output-stage resistor RSS | 0.2994 µV | 0.2994 µV |
| D-026 ECC83 tube RSS | 10.5862 µV | 10.5897 µV |
| ECC99 tube RSS, ECC83 coefficient proxy | 0.4715 µV | 0.4715 µV |
| ECC99 tube RSS, E88CC coefficient proxy | 0.6028 µV | 0.6028 µV |

Total modeled device partial:
- Nominal: **22.8469 µV RMS A-weighted** with ECC83-coefficient ECC99 proxy; **22.8499 µV** with E88CC-coefficient proxy.
- Stress: **25.2326 µV RMS A-weighted** with ECC83-coefficient proxy; **25.2354 µV** with E88CC-coefficient proxy.

Unweighted 200 Hz–20 kHz total modeled device partial:
- Nominal: 28.3504 µV RMS.
- Stress: 31.4142 µV RMS.

The 10 kΩ external load's own thermal noise is not counted as device-generated noise. It is expected to remain negligible compared with the device partial because the RCA output impedance is approximately 60 Ω.

## 4. Bias-reference source-noise transfer

The shared +96.41 V bias-reference node was made an explicit common MNA node. Both 1.95 MΩ grid-return equivalents connect to that node, and a 1 V ideal source was applied to determine reference-noise transfer to the RCA connector.

Results:
- (|H_{REF\rightarrow RCA}|) at 100 Hz: approximately **0.000500 V/V (−66.02 dB)**.
- The transfer remains approximately 0.000500 V/V over 20 Hz–20 kHz, rising only to approximately 0.000511 V/V at 20 kHz.
- A-weighted equivalent noise bandwidth for a white reference-noise source over 20 Hz–20 kHz:
  - nominal: 0.0031416 Hz;
  - stress: 0.0031456 Hz.
- A 5 µV RMS A-weighted RCA allocation to white bias-reference noise would permit approximately 89.2 µV/√Hz at the reference node over this band.

The low transfer results from the 1 kΩ grid stoppers driving the ECC99 grids from the low-impedance D-026 output, while the reference reaches each grid through 1.95 MΩ. The bias reference is therefore not predicted to dominate this 20 Hz–20 kHz A-weighted noise budget, provided the actual source remains low impedance and does not inject large ripple.

For illustration, 100 mV RMS of sinusoidal 100 Hz reference ripple produces approximately 50 µV RMS unweighted at the RCA connector and approximately 5.52 µV A-weighted after the 100 Hz A-weighting factor. This is a transfer calculation, not a predicted PSU ripple value. The 50/100 Hz hum requirement and any unweighted hum limit remain to be defined.

## 5. PERF-006 context

The PERF-006 limit at 2 V RMS output and 95 dB SNR is:

[
V_{n,max}=\frac{2}{10^{95/20}}=35.57\ \mu V_{RMS}
]

Against the modeled device partial, the remaining RSS allocation is approximately:
- nominal: 27.26 µV A-weighted;
- stress: 25.06 µV A-weighted.

This is not a complete-system budget. It must still accommodate noise below 200 Hz, E88CC grid-stopper/contact noise, source selector and relay noise, PSU ripple/heater hum, magnetic coupling, microphonics, layout/crosstalk, XLR-path noise and measurement-system contributions. The empirical tube models do not support extrapolation below 200 Hz.

## 6. Dominant terms and interpretation

1. The maximum-volume T-pad remains the largest single contribution at approximately 13.2 µV A-weighted.
2. Passive tone-network and D-026 resistor/tube noise remain material.
3. D-026 input grid-stopper stress increases the D-026 resistor RSS from 10.23 µV to 14.89 µV.
4. The independent ECC99 grid-return, cathode and output isolation resistor network contributes approximately 0.299 µV A-weighted in this model.
5. The two generic ECC99 tube-noise proxies alter the total by only approximately 0.003 µV. That numerical insensitivity does not validate the ECC99 noise coefficients.
6. The idealized bias-reference source noise transfer is strongly attenuated, but the actual source impedance, ripple spectrum and low-frequency noise still require integration.

## 7. Engineering disposition

Carry **22.85 µV nominal / 25.24 µV stress A-weighted** as the current modeled independent-branch RCA device-noise partial over 200 Hz–20 kHz. This is not PERF-006 verification. It replaces the former common-cathode ECC99 noise estimate for the independent-branch candidate, but it does not close the full noise budget.

The bias-reference source-noise transfer is sufficiently low in this MNA to deprioritize white reference noise relative to the T-pad, tone and D-026 terms. Continue with the actual bias network's ripple spectrum and source impedance, then complete the 20 Hz–20 kHz low-frequency noise/hum budget and XLR path.

No requirements or approved decisions are changed; G3/G4 gates remain open.

## 8. Limitations and sources

- ECC99 intrinsic noise uses generic Blencowe coefficient proxies; JJ does not publish an ECC99-specific coefficient set in the source material used here.
- The bias reference is ideal voltage source for transfer; no actual regulator, output impedance, ripple spectrum, startup or fault state is modeled.
- E88CC 150 Ω output impedance and gain are candidate assumptions; 6.8 kΩ cathode resistor is included as a Norton thermal-noise source.
- Pot wiper/contact noise, relay/contact noise, PSU ripple, heater hum, magnetic coupling, microphonics, grid-current noise, tube spread, ageing and temperature variation are excluded.
- Tube empirical noise models are applied only from 200 Hz to 20 kHz; do not extrapolate below 200 Hz.
- No SPICE noise simulation, physical measurement or qualified safety review was performed.

Sources:
1. `simulation/models/JJ_Triodes_Koren.lib`, ECC99 model parameters (third-party model).
2. `docs/G3_D026_ECC99_INDEPENDENT_BRANCH_INTEGRATED_MNA_REV0_1.md`, integrated independent-branch AC model.
3. `docs/G3_VOLUME_CONTROL_PARTIAL_NOISE_REASSESSMENT_REV0_1.md`, T-pad/E88CC noise inputs.
4. Merlin Blencowe, “Noise in Triodes with Particular Reference to Phono Preamplifiers,” *JAES*, Vol. 61, No. 11, November 2013, pp. 911–916.

No SPICE simulation, physical measurement, complete PERF-006 verification, design approval or G3/G4 gate closure is claimed.
