# G2 — PHONO Noise Screen Against PERF-006

**Revision:** 0.1  
**Recorded:** 2026-11-30T23:14:54+02:00 (Europe/Vilnius)  
**Status:** Conditional requirement compatibility screen; decision required  
**Gate:** G2 PHONO / system performance — OPEN

## 1. Objective

Determine whether the current MM phono-stage candidate's calculated noise, with its input connector shorted, is compatible with the user-approved PERF-006 system S/N target if that target is intended to apply to the PHONO input.

PERF-006 is ≥95 dB A-weighted, referred to 2 V RMS output, inputs shorted and volume maximum. The requirements baseline does not yet state whether this measurement applies to every input path or only to line-level inputs.

## 2. Method and assumptions

The calculation uses the current candidate MM chain and includes:
- Blencowe empirical shot/flicker noise for the four triode sections.
- Q1/Q2/Q3/Q4 plate/cathode resistor thermal noise.
- 100 kΩ phono output-load resistor thermal noise.
- N1 RIAA network resistor thermal noise.
- 1 MΩ input grid-return resistor noise with the input connector shorted.

The 49.3 kΩ cartridge load and cartridge winding noise are not included in the shorted-input case: the connector short shunts the load resistor, and the cartridge source is replaced by the ideal short. The grid-return resistor is shunted through the 2.2 µF input coupling capacitor.

All resistor noise uses 293.15 K. The tube-noise model uses the Blencowe empirical average-triode constants. The candidate E88CC/ECC83S gm and rp values are Koren-derived and have material uncertainty.

A-weighting is applied using the IEC/ANSI standard A-weighting transfer function. The integration band is 200 Hz–20 kHz to avoid extrapolating the Blencowe empirical model below its stated test band. This is not a complete 20 Hz–20 kHz result.

The following +10 dB line gain is a provisional gain-budget assumption, not an approved final value. Line-stage noise is omitted.

## 3. Calculated A-weighted phono output noise

| Included source group | A-weighted output noise |
|---|---:|
| Four-triode Blencowe empirical noise | 61.5184 µV RMS |
| Q1/Q2/Q3/Q4 plate/cathode resistors and 100 kΩ output load | 34.0878 µV RMS |
| N1 RIAA resistors | 12.4425 µV RMS |
| 1 MΩ input grid-return resistor, input shorted | 0.0652 µV RMS |
| **RSS total** | **71.4235 µV RMS** |

The 1 kHz A-weighting gain check is 0.00014 dB, confirming the weighting normalization at 1 kHz.

With the provisional +10 dB line gain, the phono-stage noise alone becomes:

\[
V_{n,system}=71.4235\ \mu\mathrm{V}\times10^{10/20}
=225.86\ \mu\mathrm{V RMS}
\]

The PERF-006 maximum noise at 2 V RMS for 95 dB S/N is:

\[
V_{n,max}=\frac{2.00}{10^{95/20}}
=35.57\ \mu\mathrm{V RMS}
\]

If PERF-006 applies to the phono input, the calculated phono-stage contribution alone corresponds to approximately 78.94 dB S/N at 2 V system output, about 16.06 dB below the target. This excludes line-stage noise and other omitted sources, so it is not a worst-case total.

## 4. Interpretation

This is a material conditional incompatibility:

- **If PERF-006 applies to a shorted PHONO input**, the current candidate is not close to the 95 dB target under the present average-triode noise model and +10 dB line-gain assumption. The design would require a substantial noise reduction or a separately approved PHONO noise criterion.
- **If PERF-006 is intended for line-level inputs only**, this result does not establish a PERF-006 failure. A separate PHONO input-referred noise/SNR requirement and measurement method would still be needed.
- The result is a model-based screening estimate, not a JJ-specific prediction or physical measurement. The Koren E88CC mismatch and historical population nature of the Blencowe constants materially limit confidence.
- The 200 Hz lower limit is not suitable for a final performance claim if the required audio bandwidth is 20 Hz–20 kHz. A valid final measurement band and weighting must be specified.

Do not silently relax PERF-006, change the tube type, alter the gain distribution or add a bypass capacitor to Q1. Any such design change needs its own gain, distortion, overload, stability, RIAA and operating-point analysis.

## 5. Required clarification

The one unresolved requirement interpretation that materially changes the design is:

**Does PERF-006's ≥95 dB A-weighted S/N requirement apply to the PHONO MM/MC inputs with those inputs shorted, or is it a line-input/system noise target with a separate PHONO noise specification?**

This must be resolved before G2 can claim noise compliance or select the phono architecture.

## 6. Limitations and remaining work

- Add the actual 80 V follower grid-bias reference/divider noise and all grid-stopper noise.
- Add capacitor ESR/leakage and realistic component excess-noise terms where material.
- Include B+ ripple, rectifier charging-current coupling, heater hum, grounding and physical pickup.
- Include downstream line-stage noise and the actual final line gain.
- Obtain representative JJ tube-noise measurements or frequency-resolved noise evidence.
- Extend the analysis to the approved 20 Hz–20 kHz or other specified measurement bandwidth.
- Repeat the calculation with a clean-checkout execution of the committed scripts and independent verification of the full A-weighting integration.

No SPICE simulation, physical noise measurement, tube characterization, qualified safety review or G2 gate closure is claimed.


## A-weighting reference — 2026-11-30

The frequency-weighting curve used is the standard A-weighting transfer associated with IEC 61672-1:2013. The IEC standard specifies frequency-weighted sound-level meter response; the present calculation applies the A-weighting transfer to electrical noise PSD as an audio measurement weighting. It does not claim that the complete analyzer/measurement chain conforms to IEC 61672-1.
