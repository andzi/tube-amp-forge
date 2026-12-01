# Integrated RCA Output Noise Budget — G3 T-Pad + E88CC + Tone + D-026 + ECC99

**Revision:** 0.2  
**Date:** 2026-12-01  
**Status:** Integrated analytical partial noise budget using JJ ECC99 datasheet capacitances; candidate model only  
**Affected requirements:** PERF-006; G3 volume/tone, D-026 and G4 RCA path  
**Calculation:** analysis/line_stage/g3_tone_d026_ecc99_noise_mna_rev0_2.py

## 1. Objective and reference plane

Propagate the maximum-volume T-pad noise, E88CC buffer intrinsic noise, passive tone-network resistor noise, D-026 ECC83 tube/resistor noise and parallel-ECC99 RCA output-stage tube/resistor noise through the integrated G3 + D-026 + ECC99 MNA.

The output reference plane is the **RCA connector**, after the ECC99 output coupling capacitor, into the 10 kΩ acceptance load. The common integration band is 200 Hz–20 kHz because the empirical tube-noise models are restricted to that band. A-weighting is mathematical analog weighting, normalized at 1 kHz; no analyzer conformance is claimed.

The ECC99 capacitances use the JJ datasheet values: Cg/k=5.8 pF, Cg/a=5.1 pF, Ca=0.91 pF (system I) and 0.81 pF (system II). This supersedes the earlier third-party Koren-capacitance integration.

## 2. Circuit and noise-source method

The integrated matrix includes:
- maximum-volume T-pad equivalent Rth=25 kΩ at the E88CC buffer input, including the fixed 50 kΩ series resistor and 50 kΩ buffer-grid termination;
- E88CC buffer gain Av=0.959813 and assumed 150 Ω output impedance;
- candidate passive tone network with its explicit resistor/pot-track thermal noise;
- D-026 three ECC83 sections, actual input coupling/grid network, feedback and compensation;
- proposed ECC99 common 1 MΩ grid return, individual 1 kΩ grid stoppers, two parallel sections with JJ datasheet capacitances, 22 Ω cathode ballasts, 2.8 kΩ common cathode resistor, 220 µF output coupling and 10 kΩ load.

### Noise sources

- T-pad: (S_e=4kTR_{th}) at the E88CC input, multiplied by Av² and propagated through the integrated transfer.
- E88CC: Blencowe average-population grid-noise estimate using gm=11.143 mS, Ia=12.007 mA, sigma=0.6, K=6.2e−14, multiplied by Av².
- E88CC cathode resistor: the candidate 6.8 kΩ cathode resistor is represented by an independent Norton current source with PSD 4kT/6.8 kΩ at the buffer output node. The assumed 150 Ω output impedance provides the output termination; its active equivalent resistance is not assigned Johnson noise.
- D-026 ECC83: three ideal series grid-voltage noise sources between external and internal grid nodes, using the project's ECC83 coefficients sigma=1, K=3.8e−14 and factor 2.
- ECC99: two independent series grid-voltage noise sources. JJ does not specify a Blencowe noise coefficient set for ECC99. Two generic coefficient sensitivities are therefore reported: the project's ECC83 set (sigma=1, K=3.8e−14) and E88CC set (sigma=0.6, K=6.2e−14). These are sensitivity examples, **not an ECC99-specific validated model or guaranteed bounds**.
- Resistors: independent Norton sources using 4kTR/|Zbranch|² for series-RC branches and 4kT/R for direct resistors. This includes tone-network tracks, D-026 resistors and ECC99 grid-return/grid-stopper/cathode resistors.

Temperature is 290 K. All listed device noise sources are assumed mutually uncorrelated and RSS-combined. The 150 Ω active buffer output impedance is a termination, not a physical Johnson-noise resistor. The E88CC 6.8 kΩ cathode resistor is included as a separate Norton thermal-noise source. The external 10 kΩ load's own thermal noise is calculated separately.

## 3. Results

A-weighted RMS contributions at the RCA connector, 200 Hz–20 kHz:

| Contribution | Nominal | Stress |
|---|---:|---:|
| Maximum-volume T-pad | 12.8296 µV | 12.7803 µV |
| E88CC buffer intrinsic tube noise | 3.2436 µV | 3.2305 µV |
| E88CC 6.8 kΩ cathode resistor | 0.1538 µV | 0.1532 µV |
| Passive tone-network resistor RSS | 10.9332 µV | 10.8902 µV |
| D-026 ECC83 tube RSS | 10.5514 µV | 10.5550 µV |
| D-026 resistor RSS | 10.1966 µV | 14.8384 µV |
| ECC99 output-stage resistor RSS | 0.2984 µV | 0.2984 µV |
| ECC99 tube RSS, ECC83 coefficient proxy | 0.4680 µV | 0.4680 µV |
| ECC99 tube RSS, E88CC coefficient proxy | 0.5984 µV | 0.5984 µV |

Total modeled device partial:
- Nominal: **22.5896 µV RMS A-weighted** with ECC83-coefficient ECC99 proxy; **22.5927 µV** with E88CC-coefficient proxy.
- Stress: **24.9857 µV RMS A-weighted** with ECC83-coefficient proxy; **24.9885 µV** with E88CC-coefficient proxy.

Unweighted 200 Hz–20 kHz total modeled device partial:
- Nominal: 28.0452 µV RMS.
- Stress: 31.1204 µV RMS.

The external 10 kΩ load's own thermal noise is approximately 0.00832 µV RMS A-weighted over the same band after accounting for the low output impedance of the amplifier (about 59–69 Ω). If included in a measured output-noise result, the RSS totals are effectively unchanged at the precision shown (about 22.5896 µV nominal and 24.9857 µV stress). It is not counted as device-generated noise.

## 4. Dominant terms and interpretation

1. The maximum-volume T-pad remains the largest single contribution (about 12.8 µV).
2. The tone-network resistor noise and D-026 ECC83/resistor noise are each material, around 10–11 µV A-weighted.
3. The 4.7 kΩ D-026 input grid-stopper stress case raises D-026 resistor noise from 10.20 to 14.84 µV.
4. The ECC99 output-stage resistor noise is small in this model; the two ECC99 tube-noise proxy sets change the total by only about 0.003 µV. This does not validate the proxy coefficients.
5. The updated manufacturer ECC99 capacitances change the integrated transfer and input impedance relative to the earlier Koren-capacitance screen, but do not materially change this 200 Hz–20 kHz noise total.

## 5. Exclusions and limitations

Excluded:
- E88CC grid-stopper/contact noise and bias-reference source noise/impedance (the 6.8 kΩ cathode resistor is included);
- bias-reference source noise/impedance, ECC99 heater noise and supply coupling;
- potentiometer wiper/contact resistance and noise, taper error and stereo gang mismatch;
- output load noise is reported separately; analyzer/input noise is not modeled;
- PSU ripple, heater hum, magnetic coupling, microphonics, grid-current noise, relay/contact noise and channel cross-coupling;
- noise below 200 Hz and above 20 kHz;
- tube production spread, ageing, component tolerance and temperature variation;
- XLR output path and its differential-driver noise.

The ECC83/E88CC Blencowe coefficients are empirical average-population estimates. ECC99 noise coefficients are not available from the JJ datasheet and remain an explicit uncertainty. The E88CC 150 Ω output impedance and gain are candidate assumptions. The ECC99 1 MΩ grid return, 1 kΩ grid stoppers and AC-grounded +96.41 V bias reference are proposed assumptions.

No SPICE noise simulation, physical measurement, complete PERF-006 verification or safety review was performed.

## 6. Engineering disposition

Carry **22.59 µV nominal / 24.99 µV stress A-weighted** as the current modeled RCA device-noise partial over 200 Hz–20 kHz, with ECC99 intrinsic noise represented by the stated proxy sensitivity. This is not a PERF-006 result. The remaining major tasks are E88CC grid-stopper/contact and bias-reference noise, noise below 200 Hz, XLR-path noise and confirmation of the measurement bandwidth.

No requirements or approved decisions are changed; no G1/G3/G4 gate is closed.

## 7. Sources

1. JJ Electronic ECC99 datasheet (undated; retailer-hosted copy): https://www.thetubestore.com/lib/thetubestore/JJ-ECC99.pdf. Capacitance values and typical operating point.
2. JJ Electronic official ECC99 product page: https://www.jj-electronic.com/en/ecc99.
3. docs/G3_D026_ECC99_INTEGRATED_RCA_MNA_REV0_2.md and analysis/line_stage/g3_tone_d026_ecc99_integrated_mna_rev0_2.py, integrated transfer and datasheet-capacitance model.
4. docs/G3_D026_COMBINED_TONE_LINE_STAGE_NOISE_REV0_1.md and analysis/line_stage/g3_tone_d026_combined_noise_mna.py, D-026/tone tube and resistor noise method.
5. docs/G3_VOLUME_CONTROL_PARTIAL_NOISE_REASSESSMENT_REV0_1.md and analysis/volume_control/tpad_buffer_partial_noise.py, T-pad and E88CC noise inputs.
6. Merlin Blencowe, “Noise in Triodes with Particular Reference to Phono Preamplifiers,” *Journal of the Audio Engineering Society*, Vol. 61, No. 11, November 2013, pp. 911–916.

No SPICE noise simulation, physical measurement, PERF-006 verification, design approval or G1/G3/G4 gate closure is claimed.
