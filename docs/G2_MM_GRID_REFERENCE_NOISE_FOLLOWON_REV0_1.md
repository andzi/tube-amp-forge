# G2 — MM Follower Grid-Reference Resistor Noise Follow-On

**Revision:** 0.1  
**Recorded:** 2026-11-30T23:35:00+02:00 (Europe/Vilnius)  
**Status:** Analytical thermal-noise calculation; partial MM/SUT budgets corrected  
**Gate:** G2 PHONO MM/MC — OPEN

## 1. Objective and omission correction

The earlier partial MM/SUT noise budgets omitted the 1 MΩ grid-return resistors that reference the E88CC RIAA follower (Q2) and ECC83S final follower (Q4) to the proposed +80 V DC grid-bias reference. Their Johnson noise is not removed by calling the DC reference "quiet". This report adds both resistor contributions.

The 80 V reference itself is treated as an ideal, noiseless AC ground solely to isolate the two resistor contributions. The real reference source's voltage noise, output impedance, decoupling and shared-channel coupling remain unmodelled and must be specified separately.

## 2. Inputs and method

- Q2 grid return: 1.0 MΩ to VREF; JJ E88CC typical Cgk=3.1 pF used as the first-order grid capacitance.
- Q4 grid return: 1.0 MΩ to VREF; JJ ECC83S typical Cgk=1.6 pF used as the first-order grid capacitance.
- Resistor temperature: 293.15 K.
- Bandwidth: 200 Hz–20 kHz; 100,001 logarithmically spaced points.
- Each resistor's open-circuit voltage-noise PSD is \(S_e=4kTR\).
- Noise is propagated through the complete existing complex MM stage transfer. Q2 noise passes through the RIAA network, Q3 and Q4; Q4 noise passes through the final follower and output coupling.
- The first-order grid-capacitance attenuation is \(1/(1+j2\pi f R C_g)\). The datasheet capacitances are typical, not guaranteed maximums.

## 3. Calculated contributions

Each 1 MΩ resistor has open-circuit thermal-noise density:

\[
e_n=\sqrt{4kTR}=127.24\ \mathrm{nV}/\sqrt{\mathrm{Hz}}
\]

| Noise source | Output-referred contribution, 200 Hz–20 kHz |
|---|---:|
| Q2 E88CC 1 MΩ grid-reference resistor | 48.6725 µV RMS |
| Q4 ECC83S 1 MΩ grid-reference resistor | 17.3061 µV RMS |
| **RSS** | **51.6576 µV RMS** |

The Q2 term is large because its grid noise is followed by the post-RIAA gain stage. The Q4 term is directly transferred through the final cathode follower.

## 4. Corrected partial noise totals

Adding the two resistor terms in RSS to the already corrected stage-resistor, tube, cartridge/input and N1 RIAA groups gives:

### MM, 200 Hz–20 kHz, unweighted

| Total cartridge capacitance | Previous partial RSS | Corrected partial RSS |
|---:|---:|---:|
| 150 pF | 114.8725 µV | 125.9532 µV RMS |
| 200 pF | 115.8649 µV | 126.8589 µV RMS |
| 250 pF | 116.4629 µV | 127.4053 µV RMS |
| 300 pF | 116.7984 µV | 127.7121 µV RMS |

### LL1941 SUT-fed MC, 200 Hz–20 kHz, unweighted

| Cartridge / ratio | Previous partial RSS | Corrected partial RSS | Revised 1 kHz partial S/N |
|---|---:|---:|---:|
| Denon DL-103, 1:16 | 122.7671 µV | 133.1926 µV RMS | 70.66 dB |
| Ortofon Quintet Red, 1:16 | 97.2597 µV | 110.1270 µV RMS | 78.18 dB |
| Ortofon Quintet Red, 1:32 | 115.0648 µV | 126.1286 µV RMS | 82.09 dB |

The S/N values are only the 1 kHz reference signal divided by the revised partial unweighted noise integrated over 200 Hz–20 kHz. They are not final phono S/N predictions or compliance results.

### Shorted-input A-weighted comparison

The earlier shorted-input A-weighted 200 Hz–20 kHz estimate omitted these two bias-resistor terms. Applying the same A-weighting curve to the newly calculated transfer functions gives:
- Q2 1 MΩ grid-reference resistor: 44.0376 µV RMS A-weighted.
- Q4 1 MΩ grid-reference resistor: 13.7771 µV RMS A-weighted.
- Their RSS: 46.1424 µV RMS A-weighted.
- Revised included-source A-weighted RSS: 85.0320 µV RMS, versus the previous 71.4235 µV RMS.

This remains a partial model estimate, not a PERF-006 result. D-017 scopes PERF-006 to the line preamplifier, not automatically to PHONO.

## 5. Reference-source noise sensitivity

Because VREF drives both follower grid-reference resistors, reference-source noise is a separate correlated source, not two independent resistor-noise terms. With the present topology, a common reference-noise voltage drives Q2 and Q4 through their respective grid-resistor/grid-capacitance networks. Their output contributions must be added as complex transfer functions before calculating the output PSD.

For a white reference-noise density of 1 nV/√Hz, the calculated single-channel output contribution is approximately:
- 0.3748 µV RMS unweighted, 200 Hz–20 kHz.
- 0.3276 µV RMS A-weighted, 200 Hz–20 kHz.

These figures are a sensitivity coefficient only. No acceptable reference-noise limit is approved. A real 80 V reference must be designed with explicit broadband/low-frequency noise, output impedance, decoupling, startup and single-fault requirements. Shared VREF coupling between left and right channels must also be assessed.

## 6. Cross-checks and limitations

- The resistor voltage-noise density follows the Johnson-Nyquist relation \(4kTR\); units are V²/Hz.
- The small-signal transfer from Q2 and Q4 grids is derived from the same candidate gm/rp and loaded AC network used by the MM integrated model.
- The two independent resistor sources are RSS-combined; the common VREF source is treated separately and coherently.
- First-order grid capacitances use JJ typical datasheet values. Actual tube, socket, wiring and layout capacitance are not known.
- The model omits grid current, tube capacitance variation, reference source impedance/noise, B+ ripple, heater hum, parasitic coupling and component excess noise.
- The integration starts at 200 Hz to remain within the Blencowe empirical tube-noise source bandwidth. This is not the final measurement band.
- No clean-checkout execution of the committed script, SPICE simulation or physical measurement is claimed.

## 7. Engineering disposition

**Classification:** analytical calculation / manufacturer-typical capacitance assumption / model-dependent estimate.  
**Status:** proposal only; no grid-reference resistor value or bias-supply architecture approved.

The 1 MΩ Q2/Q4 grid-reference resistors are material noise contributors. Their values must not be changed without recalculating DC reference loading, grid-current/fault behavior, low-frequency response, startup and safety. The 80 V grid-bias source must not be treated as an ideal noiseless supply in the eventual complete noise budget.

## 8. Reproducible calculation

- analysis/phono/mm_grid_reference_noise.py — Q2/Q4 grid-reference resistor noise and transfer calculation.
- analysis/phono/mm_integrated_partial_noise_budget.py — updated MM subtotal.
- analysis/phono/sut_integrated_partial_noise.py — updated LL1941 SUT-fed subtotal.

No SPICE simulation, physical noise measurement, tube characterization, qualified safety review or G2 gate closure is claimed.


## Calculation-script unit correction — 2026-11-30T23:40:00+02:00

A source inspection found that the new grid-reference module returns volts RMS, while the existing integrated MM/SUT scripts store their other noise groups in microvolts RMS. The first integration edit added these unlike units directly in the RSS expression. This was an implementation error in the integrated scripts, not in the independently evaluated transfer calculation or the tabulated results above. Both integrated scripts were corrected to convert the grid-reference result from volts to microvolts before RSS combination. The exact corrected source was read back from GitHub.

A clean-checkout execution remains blocked because this environment could not resolve github.com during clone. The table values above were independently recalculated in Python from the stated complex transfer equations; the committed integrated scripts have not yet been executed as a checkout. Do not treat script-execution verification as complete.


## Proposed 50 kΩ T-pad input-load sensitivity — 2026-12-01

Repeating the 200 Hz–20 kHz calculation with the proposed 50 kΩ phono output termination gives:

| Noise source | Output-referred contribution |
|---|---:|
| Q2 E88CC 1 MΩ grid-reference resistor | 48.4367 µV RMS |
| Q4 ECC83S 1 MΩ grid-reference resistor | 17.2223 µV RMS |
| **RSS** | **51.4074 µV RMS** |

The 50 kΩ termination changes the two-resistor RSS from 51.6576 µV to 51.4074 µV. The 80 V reference itself remains ideal/noiseless in this isolated calculation. Actual T-pad resistor-network noise and real VREF source noise/output impedance remain excluded.

The calculation function and script now accept an explicit output-load argument and the command-line run prints both 100 kΩ and 50 kΩ cases. The script was inspected after editing but has not been executed as a file in this runtime.
