# G3 A-Weighted Maximum-Volume Partial Noise Reassessment

**Revision:** 0.1  
**Date:** 2026-12-01  
**Status:** Partial analytical calculation; candidate-only, not a PERF-006 verification  
**Affected requirements:** PERF-006; G3 volume-buffer interface

## 1. Objective

Convert the previously calculated maximum-volume T-pad thermal-noise contribution and the limited-bandwidth Blencowe E88CC estimate to a consistent A-weighted basis. The calculation does not attempt to claim a complete system noise budget.

## 2. Inputs and classifications

| Input | Value | Classification |
|---|---:|---|
| T-pad output Thevenin resistance | 25.000 kΩ | Prior analytical result; ideal matched network |
| Resistor temperature | 290 K | Assumption |
| T-pad integration band | 20 Hz–20 kHz | Calculation boundary |
| E88CC candidate gm / Ia | 11.143 mS / 12.007 mA | Reused Koren-model candidate point |
| Blencowe constants | sigma = 0.6; K = 6.2e-14 | Empirical average-ECC88 model |
| Blencowe integration band | 200 Hz–20 kHz | Deliberately restricted; no extrapolation below 200 Hz |
| Follower gain | 0.959813 | Prior analytical estimate |
| Downstream gain after follower | +15.966 dB | D-026 +22.586 dB, tone −6.00 dB, RCA correction −0.62 dB; all candidate |
| A-weighting | Standard analog A-weighting magnitude expression | Numerical weighting function; not a sound-level-meter compliance claim |

## 3. Method

The A-weighting power factor is evaluated from:

[
R_A(f)=\frac{12194^2 f^4}{(f^2+20.6^2)\sqrt{(f^2+107.7^2)(f^2+737.9^2)}(f^2+12194^2)}
]

[
A(f)=20\log_{10}(R_A(f))+2.0\;\mathrm{dB}
]

The +2.0 dB normalization gives approximately 0 dB at 1 kHz. Noise variance is integrated as the one-sided PSD multiplied by (10^{A(f)/10}). Composite integration uses 1 Hz spacing and Simpson's rule.

For the passive network:

[
S_{e,R}=4kTR_{th}
]

For the empirical tube model:

[
S_{e,tube}(f)=\frac{3.5\times10^{-20}g_m/\sigma+K I_a^2/f}{g_m^2}
]

The tube expression is applied only over 200 Hz–20 kHz, consistent with the previously documented empirical model boundary.

## 4. Results

| Contribution | Reference plane / band | A-weighted RMS |
|---|---|---:|
| Passive T-pad network | Buffer input, 20 Hz–20 kHz | 2.23428 µV |
| E88CC empirical model | Buffer grid, 200 Hz–20 kHz | 0.56618 µV |
| T-pad network | RCA connector, 20 Hz–20 kHz | 13.47788 µV |
| E88CC model | RCA connector, 200 Hz–20 kHz | 3.41542 µV |
| Two-source RSS | RCA connector, partial | **13.90390 µV** |

The conditional buffer-grid-to-RCA gain is +15.6097 dB, including the 0.959813 follower gain. The two-source partial corresponds to 103.16 dB relative to 2 V RMS.

PERF-006's 95 dB requirement corresponds to a total A-weighted noise ceiling of:

[
e_{n,max}=2/10^{95/20}=35.5656\;\mu V_{RMS}
]

If (and only if) the two modeled contributions are uncorrelated and all transfer assumptions hold, their RSS leaves 32.7352 µV RMS as a conditional remaining allocation for every other noise source. This is not evidence that the full preamplifier meets PERF-006.

## 5. Cross-checks

- A-weighting evaluates to +0.00014 dB at 1 kHz, consistent with the intended 0 dB normalization.
- The A-weighted passive input noise (2.23428 µV) is below its unweighted 20 Hz–20 kHz value (2.8284 µV), as expected for a weighting curve that attenuates low and high frequencies.
- The tube result (0.56618 µV) is below the prior unweighted 200 Hz–20 kHz result (0.6597 µV), also as expected.
- Both output-referred components use the same conditional gain; RSS is performed only after conversion to the same RCA connector reference plane.
- The calculation script uses an independent numerical Simpson integration of the explicit PSD and A-weighting functions.

## 6. Limitations and engineering disposition

This closes only the A-weighted conversion of these two partial sources. It excludes passive tone-network resistor noise, D-026 ECC83S noise, RCA output-stage noise, phono/source-selector noise, relay/contact noise, PSU ripple, heater hum, magnetic coupling, microphonics, grid-current noise, tube spread and layout coupling. The empirical tube term is not extended below 200 Hz. The XLR output transfer/noise path remains undefined.

The 22 Hz–22 kHz analyzer method and actual A-weighting filter tolerance are not specified here; this is a mathematical A-weighting integration, not instrument conformance testing. The 25 kΩ network assumes ideal matched terminations and does not include actual source impedance or parasitics. Tone and RCA transfer values remain proposals.

**Disposition:** Retain 13.9039 µV RMS as a partial, conditional RCA A-weighted noise estimate only. Next highest-value work is to calculate the passive tone-network's exact loaded transfer and resistor-noise contribution after its network synthesis; then integrate D-026 and RCA-stage noise on the same reference plane. No SPICE noise simulation, physical measurement, requirement verification or gate approval is claimed.

## 7. Reproduction

Run:

`python3 analysis/volume_control/tpad_buffer_a_weighted_noise.py`

The script uses only the Python standard library. The numerical results above were independently evaluated in the analysis runtime; the committed script itself must still be executed in the project environment before claiming script execution verification.
