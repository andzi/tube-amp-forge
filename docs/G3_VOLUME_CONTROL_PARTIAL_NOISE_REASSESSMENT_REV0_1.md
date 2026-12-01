# G3 Volume-Control Resistor and E88CC Buffer Partial Noise Reassessment

**Revision:** 0.1  
**Status:** Partial analytical noise budget; proposals only  
**Date:** 2026-12-01  
**Affected requirements:** PERF-006 (≥95 dB A-weighted at 2 V RMS, volume maximum); G3 volume interface

## 1. Objective and correction

Reassess the maximum-volume 50 kΩ T-pad noise contribution using the current D-026 ECC83S line-stage MNA gain, and add an empirical average-triode noise estimate for the proposed E88CC volume buffer.

The earlier output-referred T-pad noise estimate in Section 11 of `docs/G3_VOLUME_CONTROL_COMPARISON.md` used the now-rejected D-023 line-stage gain of 21.995 dB and did not explicitly include the E88CC buffer's less-than-unity gain. That output-referred estimate is superseded here. The underlying T-pad input-node thermal-noise calculation remains valid.

## 2. Inputs and evidence classification

| Input | Value | Classification |
|---|---:|---|
| T-pad output Thevenin resistance at maximum volume | 25.000 kΩ | Prior analytical result, ideal matched network |
| Resistor temperature | 290 K | Calculation assumption |
| Bandwidth for resistor thermal-noise comparison | 20 Hz–20 kHz and 200 Hz–20 kHz | Explicit integration bands |
| Volume-buffer candidate | JJ E88CC cathode follower | Proposal |
| Buffer gm / Ia | 11.143 mS / 12.007 mA | Koren-model candidate point reused from existing record |
| Buffer small-signal gain | 0.959813 | First-order analytical estimate |
| Blencowe ECC88 constants | sigma = 0.6; K = 6.2e-14 | Empirical average-triode source values |
| D-026 active line-stage gain | +22.586 dB | Existing small-signal MNA nominal candidate result |
| Tone-network flat insertion loss | −6.00 dB | G3 proposal, not synthesized/verified |
| RCA output-stage correction | −0.62 dB | G4 candidate estimate, not verified |

The Blencowe constants are population averages and are not JJ-specific measurements. The candidate E88CC model has documented mismatch against JJ typical data. The tone network and output-stage transfers remain proposals.

## 3. T-pad resistor thermal noise

At maximum volume, the 50 kΩ source termination and 50 kΩ buffer grid termination produce:

```
Rth = 50 kΩ || 50 kΩ = 25 kΩ
en = sqrt(4*kB*T*Rth)
```

At 290 K:
- Noise density: 20.0097 nV/√Hz.
- 20 Hz–20 kHz: 2.8284 µV RMS.
- 200 Hz–20 kHz: 2.8156 µV RMS.

This equivalent Thevenin result includes the thermal noise of the passive matched termination network at the output reference plane. Do not add a separate 50 kΩ grid-return resistor noise term again at that same plane.

## 4. E88CC volume-buffer intrinsic noise estimate

Apply Blencowe's empirical average-ECC88 shot-plus-flicker model:

```
S_e(f) = [3.5e-20*gm/sigma + K*Ia^2/f] / gm^2
```

The exact rectangular-band integral is:

```
e_rms^2 = [3.5e-20/(sigma*gm)]*(f2-f1)
        + [K*Ia^2/gm^2]*ln(f2/f1)
```

Using gm = 11.143 mS, Ia = 12.007 mA, sigma = 0.6, K = 6.2e-14 and 200 Hz–20 kHz:

- White contribution: 0.3220 µV RMS.
- Flicker contribution: 0.5758 µV RMS.
- Combined grid-referred estimate: 0.6597 µV RMS.

The follower gain estimate is 0.959813, so its output noise estimate is approximately 0.6332 µV RMS over 200 Hz–20 kHz. This estimate excludes grid-current noise, microphonics, heater coupling, B+ noise and actual tube-to-tube variation.

## 5. Output-referred partial comparison

The candidate flat-tone RCA transfer from the volume-buffer grid to the connector is approximated by:

```
G = Av_buffer * 10^(-6/20) * 10^(22.586/20) * 10^(-0.62/20)
  = 6.03235 V/V = +15.6097 dB
```

Under that conditional transfer:
- T-pad thermal noise, 200 Hz–20 kHz: 16.985 µV RMS at the RCA connector.
- E88CC buffer intrinsic noise, 200 Hz–20 kHz: 3.979 µV RMS at the RCA connector.
- RSS of these two uncorrelated contributions: 17.445 µV RMS.

For reference, the T-pad thermal contribution alone over 20 Hz–20 kHz is 17.062 µV RMS at the RCA connector. Do **not** RSS-combine this 20 Hz–20 kHz value with the 200 Hz–20 kHz tube estimate; the bandwidths differ.

The 17.445 µV figure is a partial, unweighted 200 Hz–20 kHz estimate, not total output noise and not an A-weighted PERF-006 result. It excludes the passive tone-network resistor noise, D-026 tube noise, RCA output-stage noise, PSU/heater coupling, relay/layout coupling and all other stages. XLR output-referred noise is not calculated because the active XLR feedback/output transfer is not yet designed.

## 6. Cross-checks

- The Blencowe PSD integral was evaluated both from the closed-form white-plus-logarithmic expression and from the stated spectral density form.
- Thermal-noise integration uses (e_n^2=4kTR\Delta f); the 20 Hz–20 kHz and 200 Hz–20 kHz results differ only by the expected bandwidth ratio.
- Output transfer is checked in dB: 0.959813 follower gain, −6.00 dB tone, +22.586 dB D-026 and −0.62 dB RCA correction sum to +15.6097 dB.
- RSS is used only for the two contributions evaluated over the same 200 Hz–20 kHz band.

## 7. Engineering disposition and limitations

1. The old +15.375 dB downstream gain used in the previous T-pad output-noise estimate is stale because it depends on the D-023-rejected line-stage circuit. The current conditional gain basis is +15.6097 dB from buffer grid to RCA connector.
2. The E88CC buffer's empirical average-tube noise is smaller than the matched T-pad resistor noise in this model, but it is not negligible in a partial noise budget.
3. The Blencowe model is supported only as an average ECC88 estimate over its 200 Hz–20 kHz test band. It is not a JJ-specific prediction and cannot establish the 20 Hz–200 Hz contribution.
4. The passive tone network has not been synthesized; its actual flat transfer and resistor noise are unknown. The D-026 and RCA transfer values are candidate analytical results, not measured system transfers.
5. A complete PERF-006 assessment requires a consistent A-weighted end-to-end noise model and, ultimately, measurement under the approved shorted-input and 2 V RMS reference conditions.

No SPICE noise simulation, physical measurement, complete S/N prediction or design approval is claimed.

## 8. Sources

1. Merlin Blencowe, “Noise in Triodes with Particular Reference to Phono Preamplifiers,” *Journal of the Audio Engineering Society*, Vol. 61, No. 11, November 2013, pp. 911–916. The project copy is user-supplied and the paper's empirical average-triode equations/constants are transcribed in `docs/G2_MM_BLENCOWE_NOISE_SCREEN_REV0_1.md`.
2. JJ Electronic, E88CC / 6922 official datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf.
3. `docs/G1_INTEGRATED_LINE_STAGE_AND_POWER_RECONCILIATION.md`, Section 3.2 (candidate E88CC volume-buffer point).
4. `docs/G1_ECC83S_GLOBAL_FEEDBACK_AC_MNA_REV0_3.md` and `docs/G1_ECC83S_GLOBAL_FEEDBACK_LINE_STAGE_CANDIDATE_REV0_4.md` (D-026 candidate gain).
5. `docs/G3_VOLUME_CONTROL_COMPARISON.md`, Sections 9 and 11 (T-pad and previous partial noise estimate).

**Evidence classification:** empirical source model + model-derived operating point + analytical resistor noise and transfer calculation + engineering judgment. No SPICE or physical validation.
