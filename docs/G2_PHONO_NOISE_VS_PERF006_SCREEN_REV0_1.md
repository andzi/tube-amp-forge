# G2 — PHONO Noise Screen Against PERF-006

**Revision:** 0.1  
**Recorded:** 2026-11-30T23:25:00+02:00 (Europe/Vilnius)  
**Status:** Scope interpretation resolved by approved D-017; PHONO-specific noise limits remain TBD  
**Gate:** G2 PHONO / system performance — OPEN

## 1. Objective

Determine the relationship between the MM phono candidate noise estimate and PERF-006, while respecting the approved scope in D-017.

D-017 in project/DECISIONS.md explicitly adopts the supplied line-preamplifier target specification and states that its targets do not automatically redefine MM/MC phono-stage performance requirements. Therefore PERF-006 (≥95 dB A-weighted, referred to 2 V RMS output, inputs shorted and volume maximum) applies to the line preamplifier, not automatically to the PHONO MM/MC stages. The 22 Hz–22 kHz A-weighted S/N bandwidth is also recorded in D-017.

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

The following +10 dB line gain is a provisional gain-budget assumption, not an approved final value. Line-stage noise is omitted. This comparison is retained only as a sensitivity illustration; it is not a PERF-006 compliance test because D-017 scopes PERF-006 to the line preamplifier.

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

Under the provisional +10 dB line-gain assumption, the phono-stage contribution alone would correspond to approximately 78.94 dB S/N at 2 V system output. This is a sensitivity illustration only. It must not be reported as a PERF-006 failure or compliance result because the approved D-017 scope excludes automatic application of line-stage targets to PHONO.

## 4. Interpretation

This is a material conditional incompatibility:

- **D-017 controls:** PERF-006 is a line-preamplifier target and does not automatically apply to the PHONO MM/MC stages. The 78.94 dB illustration is not a PERF-006 failure.
- A separate MM and MC noise specification is still needed. It should define source impedance/cartridge model, reference input signal or input-referred noise, weighting, integration bandwidth, gain/volume state, and whether cartridge winding noise is included.
- The result is a model-based screening estimate, not a JJ-specific prediction or physical measurement. The Koren E88CC mismatch and historical population nature of the Blencowe constants materially limit confidence.
- The 200 Hz lower limit is not suitable for a final performance claim if the required audio bandwidth is 20 Hz–20 kHz. A valid final measurement band and weighting must be specified.

Do not silently relax PERF-006, change the tube type, alter the gain distribution or add a bypass capacitor to Q1. Any such design change needs its own gain, distortion, overload, stability, RIAA and operating-point analysis.

## 5. Engineering disposition

**Scope decision:** retain D-017 as written. PERF-006 is the line-preamplifier S/N requirement; do not extend it to MM/MC or create a new exception to it.

**PHONO work required:** define separate MM and MC noise requirements and test methods. Prefer both input-referred equivalent noise and cartridge-referenced S/N at a declared reference level. State source resistance and cartridge sensitivity explicitly; separate intrinsic stage noise from cartridge thermal noise. Use the approved 22 Hz–22 kHz A-weighted bandwidth unless a technically justified PHONO-specific bandwidth is explicitly established.

No numerical PHONO limit is assigned by this report. The present partial 200 Hz–20 kHz calculation is not sufficient to set one.

## 6. Limitations and remaining work

- Add the actual 80 V follower grid-bias reference/divider noise and all grid-stopper noise.
- Add capacitor ESR/leakage and realistic component excess-noise terms where material.
- Include B+ ripple, rectifier charging-current coupling, heater hum, grounding and physical pickup.
- Include downstream line-stage noise and the actual final line gain.
- Obtain representative JJ tube-noise measurements or frequency-resolved noise evidence.
- Extend the analysis to the D-017 22 Hz–22 kHz A-weighted bandwidth; the current Blencowe empirical model's stated lower test limit is 200 Hz, so a defensible 22–200 Hz tube-noise model or measurement is required.
- Repeat the calculation with a clean-checkout execution of the committed scripts and independent verification of the full A-weighting integration.

No SPICE simulation, physical noise measurement, tube characterization, qualified safety review or G2 gate closure is claimed.


## A-weighting reference — 2026-11-30

The frequency-weighting curve used is the standard A-weighting transfer associated with IEC 61672-1:2013. The IEC standard specifies frequency-weighted sound-level meter response; the present calculation applies the A-weighting transfer to electrical noise PSD as an audio measurement weighting. It does not claim that the complete analyzer/measurement chain conforms to IEC 61672-1.


## Follower grid-reference resistor correction — 2026-11-30T23:35:00+02:00

The earlier 71.4235 µV RMS A-weighted shorted-input subtotal omitted Q2 and Q4 1 MΩ follower grid-reference resistor thermal noise. The follow-on calculation in docs/G2_MM_GRID_REFERENCE_NOISE_FOLLOWON_REV0_1.md adds 46.1424 µV RMS A-weighted RSS, giving a revised included-source subtotal of 85.0320 µV RMS A-weighted over 200 Hz–20 kHz. This remains a partial model result, not a PERF-006 failure or compliance result; D-017 continues to scope PERF-006 to the line preamplifier.


## Applicability after ECC83S Q4 reassessment — 2026-12-01

The earlier rejection of the original ECC83S Q4 was withdrawn after correcting the cathode-follower Vgk calculation. The 1 MΩ ECC83S Q4 grid-return candidate remains the reference. The 85.0320 µV RMS A-weighted subtotal is still the 100 kΩ output-load case; the proposed 50 kΩ load sensitivity is added below. Neither output load is an approved volume-control interface. PERF-006 remains scoped to the line preamplifier under D-017.


## Proposed 50 kΩ T-pad input-load sensitivity — 2026-12-01

Repeating the 200 Hz–20 kHz A-weighted shorted-input calculation with a 50 kΩ resistive output termination gives:

| Included source group | A-weighted output noise |
|---|---:|
| Four-triode Blencowe empirical noise | 61.2300 µV RMS |
| Q1–Q4 plate/cathode/output-load resistor noise | 33.9242 µV RMS |
| N1 RIAA resistor noise | 12.3829 µV RMS |
| Q2/Q4 1 MΩ grid-reference resistor noise | 45.9215 µV RMS |
| Q1 1 MΩ input grid-return resistor, input shorted | 0.0649 µV RMS |
| **Included-source RSS** | **84.6291 µV RMS** |

The 50 kΩ load changes the corrected 100 kΩ subtotal (85.0320 µV RMS) by approximately −0.40 µV. This small difference does not alter the scope interpretation. With the provisional +10 dB line gain, the 50 kΩ phono-noise contribution would be approximately 267.6 µV RMS at the system output; this remains a sensitivity illustration, not a PERF-006 failure or compliance result.

The actual T-pad resistor network noise versus attenuation setting is not represented by a single 50 kΩ resistor. The 22 Hz–22 kHz result remains open because the empirical tube-noise model is not substantiated below 200 Hz. The A-weighted script analysis/phono/mm_phono_noise_vs_perf006.py has been added and the supporting noise scripts parameterized for both loads. The script was inspected after editing but has not been executed as a file in this runtime; the reported 50 kΩ values were independently recalculated in Python from the stated PSD and transfer equations.

No PHONO noise limit is assigned. D-017 continues to scope PERF-006 to the line preamplifier only.
