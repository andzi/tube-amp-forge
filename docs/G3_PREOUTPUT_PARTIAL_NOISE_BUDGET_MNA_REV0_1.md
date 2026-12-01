# G3 Maximum-Volume T-Pad + E88CC + Tone + D-026 — Combined Pre-Output Noise Budget

**Revision:** 0.1  
**Date:** 2026-12-01  
**Status:** Expanded analytical partial noise budget; candidate model only  
**Affected requirements:** PERF-006; G3 volume/tone and D-026 G1 line-stage candidate  
**Calculation:** analysis/line_stage/g3_preoutput_partial_noise_budget_mna.py

## 1. Objective and reference plane

Add the maximum-volume T-pad thermal-noise contribution and the proposed E88CC buffer's intrinsic tube-noise estimate to the already calculated combined G3 tone-network + D-026 tube/resistor noise model.

All contributions are propagated to the **internal D-026 output node**, before the RCA/XLR output stage. The common integration band is 200 Hz–20 kHz because the empirical Blencowe tube models are restricted to that band. A-weighting is mathematical analog weighting, normalized at 1 kHz; no analyzer conformance is claimed.

## 2. Upstream T-pad and E88CC model

At maximum volume, the variable T-pad sections are bypassed. The fixed 50 kΩ series resistor and 50 kΩ E88CC buffer input termination produce the shorted-input equivalent:

Rth = 50 kΩ || 50 kΩ = 25 kΩ

At 290 K the T-pad equivalent input-node noise PSD is 4*k*T*Rth. This equivalent includes the fixed series resistor and the buffer grid termination; neither is added again as a separate noise source.

The E88CC buffer candidate uses:
- gm = 11.143 mS;
- Ia = 12.007 mA;
- sigma = 0.6;
- K = 6.2e−14;
- small-signal follower gain Av = 0.959813.

The average-ECC88 grid-referred PSD is:

S_e,g(f) = [3.5e−20*gm/sigma + K*Ia^2/f] / gm^2

The T-pad noise and E88CC intrinsic grid noise are each multiplied by Av² to obtain equivalent buffer-output voltage-noise PSDs. These are then propagated through the tone-network + D-026 MNA using the assumed 150 Ω active-buffer output impedance. The 150 Ω is a termination assumption, not a physical resistor noise source.

## 3. Combined MNA reference

The downstream transfer is the same combined model recorded in:
- docs/G3_D026_COMBINED_TONE_LINE_STAGE_MNA_REV0_1.md;
- docs/G3_D026_COMBINED_TONE_LINE_STAGE_NOISE_REV0_1.md.

It includes the proposed passive tone network, the actual D-026 input coupling/grid network, all three ECC83 small-signal sections, global feedback, compensation, nominal/stress grid stoppers and parasitics. No separate equivalent-C input load is added.

The already calculated downstream contributions include:
- Blencowe ECC83 Q1/Q2/Q3 tube noise, correctly inserted as series grid sources;
- all explicit passive tone-network resistor thermal noise;
- D-026 plate/cathode/grid-return/feedback/grid-stopper/output-load resistor thermal noise.

## 4. Results

A-weighted RMS contributions at the internal D-026 output, 200 Hz–20 kHz:

| Contribution | Nominal | Stress |
|---|---:|---:|
| Maximum-volume T-pad resistor noise | 13.7633 µV | 13.7111 µV |
| E88CC buffer intrinsic tube noise | 3.4797 µV | 3.4657 µV |
| T-pad + E88CC RSS | 14.1964 µV | 14.1423 µV |
| D-026 ECC83 tube noise | 11.3194 µV | 11.3237 µV |
| Tone-network resistor noise | 11.7289 µV | 11.6833 µV |
| D-026 resistor noise | 10.9387 µV | 15.9190 µV |
| **All modeled sources RSS** | **24.2258 µV** | **26.7982 µV** |

Unweighted 200 Hz–20 kHz:
- Nominal: T-pad 17.3712 µV, E88CC 4.0611 µV, combined upstream 17.8396 µV; all modeled sources 30.0767 µV RMS.
- Stress: T-pad 17.3161 µV, E88CC 4.0461 µV, combined upstream 17.7825 µV; all modeled sources 33.3796 µV RMS.

For reference only, applying the candidate scalar RCA output correction of −0.62 dB gives 22.5568 µV nominal and 24.9520 µV stress A-weighted at the connector **from these modeled sources only**. This does not include RCA output-stage noise and is not an output-connector PERF-006 result. No XLR output-referred value is available.

## 5. Interpretation

1. The T-pad remains the largest upstream contribution; E88CC intrinsic noise is smaller but material.
2. The tone network and D-026 resistors together contribute substantially; omitting tone-network resistor noise would understate the pre-output noise.
3. D-026 K1 cathode-resistor and input grid-stopper noise remain significant. The 4.7 kΩ stress stopper increases its contribution.
4. The complete modeled partial is 24.23 µV nominal / 26.80 µV stress A-weighted at the internal D-026 output over 200 Hz–20 kHz.
5. The scalar RCA correction is only a provisional gain transfer; actual output-stage noise, frequency response and XLR path must be modeled before comparing with PERF-006.

## 6. Exclusions and limitations

Excluded:
- E88CC cathode-resistor noise, grid-stopper/contact noise and buffer layout parasitics;
- potentiometer wiper/contact noise, taper error and stereo gang mismatch;
- RCA/XLR output-stage tube/resistor noise and exact connector transfer;
- source selector, relay contacts, heater hum, PSU ripple, magnetic coupling, microphonics and grid-current noise;
- noise below 200 Hz and above 20 kHz;
- tube production spread, ageing, temperature variation and component tolerance.

The E88CC and ECC83 noise models are empirical average-population estimates, not JJ-specific measured predictions. The 150 Ω buffer output impedance and −0.62 dB RCA correction are assumptions/candidate values. The maximum-volume T-pad Rth assumes the documented 50 kΩ fixed series / 50 kΩ buffer-input termination. No SPICE noise simulation, physical measurement, complete system noise budget or safety review was performed.

## 7. Engineering disposition

Carry **24.23 µV nominal / 26.80 µV stress A-weighted** as the current modeled pre-output partial noise budget, restricted to 200 Hz–20 kHz and referenced to the internal D-026 output. This remains a partial estimate, not PERF-006 verification. Next calculate buffer resistor noise, output-stage noise and the exact RCA/XLR connector transfer; then reconcile the measurement bandwidth and complete the full noise budget. No requirements or approved decisions are changed; no gate is closed.

## 8. Sources

1. docs/G3_VOLUME_CONTROL_PARTIAL_NOISE_REASSESSMENT_REV0_1.md and analysis/volume_control/tpad_buffer_partial_noise.py, maximum-volume T-pad and E88CC empirical noise inputs.
2. docs/G3_D026_COMBINED_TONE_LINE_STAGE_NOISE_REV0_1.md and analysis/line_stage/g3_tone_d026_combined_noise_mna.py, tone/D-026 tube and resistor noise propagation.
3. docs/G3_D026_COMBINED_TONE_LINE_STAGE_MNA_REV0_1.md, combined tone/D-026 transfer and stability model.
4. Merlin Blencowe, “Noise in Triodes with Particular Reference to Phono Preamplifiers,” *Journal of the Audio Engineering Society*, Vol. 61, No. 11, November 2013, pp. 911–916.

No SPICE simulation, physical measurement, PERF-006 verification, design approval or G1/G3 gate closure is claimed.
