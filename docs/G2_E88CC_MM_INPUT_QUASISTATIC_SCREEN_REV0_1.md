# G2 — E88CC MM Input-Triode Quasi-Static Headroom Screen

**Revision:** 0.1  
**Status:** Preliminary Koren-model calculation; proposal only  
**Recorded:** 2026-11-30T22:24:00+02:00 (Europe/Vilnius; Git commit timestamp)  
**Gate:** G2 PHONO MM/MC  
**Calculation:** `analysis/phono/e88cc_mm_input_quasistatic.py`

## 1. Objective

Screen the first E88CC common-cathode MM gain triode at the representative 1 kHz cartridge levels already calculated for MM and the LL1941 SUT cases. This isolates the first gain triode; it is not an integrated phono overload result.

## 2. Inputs and model

- B+ = 250 V.
- Plate resistor = 100 kΩ.
- Unbypassed cathode resistor = 1.5 kΩ.
- AC-coupled plate load = 1 MΩ (next E88CC follower grid).
- E88CC model: third-party Koren parameter set in `simulation/models/JJ_Triodes_Koren.lib`.
- Input stimulus is specified as RMS at the E88CC grid at 1 kHz.
- THD is calculated from harmonic orders H2–H10 of the quasi-static plate-voltage waveform.
- 4,096 and 8,192 equally spaced phase samples are compared.

The Q-point is solved from the Koren current equation and DC load line. For each instantaneous input voltage, the current is solved with cathode degeneration and the AC load line:

\[
\frac{250-V_P}{100\,\mathrm{k\Omega}}
=I_A+\frac{V_P-V_{P,Q}}{1\,\mathrm{M\Omega}}
\]

with \(V_K=I_A\cdot1.5\,\mathrm{k\Omega}\), \(V_{PK}=V_P-V_K\), and \(V_{GK}=V_{in}-V_K\).

The model does not include grid current. The reported maximum \(V_{GK}\) remains negative in every evaluated case, so the omitted positive-grid conduction is not reached in these cases. This does not validate the model's distortion accuracy.

## 3. Results

| Input case | Grid input | Fundamental plate output | Gain | H2–H10 THD |
|---|---:|---:|---:|---:|
| Ortofon 2M Red, 5 cm/s | 5.500 mV RMS | 0.1050 V RMS | 25.618 dB | 0.007449% |
| Ortofon 2M Red, 50 cm/s (10× velocity) | 55.000 mV RMS | 1.0502 V RMS | 25.618 dB | 0.074494% |
| Denon DL-103 via LL1941 1:16 | 3.899 mV RMS | 0.07445 V RMS | 25.618 dB | 0.005281% |
| Ortofon Quintet Red via LL1941 1:16 | 7.610 mV RMS | 0.14531 V RMS | 25.618 dB | 0.010307% |
| Ortofon Quintet Red via LL1941 1:32 | 13.726 mV RMS | 0.26209 V RMS | 25.618 dB | 0.018590% |

At the 2M Red 5 cm/s reference level, the predicted plate waveform spans approximately 86.724–87.021 V and the maximum grid-to-cathode voltage is approximately −2.442 V. At the 10× velocity case, the plate spans approximately 85.385–88.355 V and maximum \(V_{GK}\) is approximately −2.394 V. These cases are not close to plate-voltage clipping or positive-grid conduction in this model.

The calculated THD is stable to the shown precision between 4,096 and 8,192 phase samples. The script prints both values for each case.

## 4. Interpretation

- The first E88CC input triode has ample *modelled 1 kHz voltage headroom* for the cited cartridge reference levels, including the 1:32 Quintet Red SUT case.
- The 10× velocity 2M Red case produces approximately 1.05 V RMS at the first-stage plate. The following E88CC cathode follower and the RIAA network must be checked at this level; this report does not establish their headroom.
- The Koren model's previously documented mismatch against JJ typical E88CC data is material (approximately −11.8% current, −8.5% transconductance and +18.1% plate resistance at the JJ typical point). Therefore, the THD figures are model-screen estimates, not reliable predictions or compliance evidence.
- The result is only at 1 kHz. RIAA low-frequency boost, high-frequency cartridge loading, record warp and high-frequency groove velocity require separate integrated analysis.
- Cartridge source levels are taken from the existing LL1941 loaded screen; its transformer model is resistive only. No transformer frequency-response behavior is included.

## 5. Limitations and required follow-on

- No grid-current model, frequency-dependent tube capacitances, microphonics, noise, supply impedance, heater effects or parasitic coupling.
- No RIAA network, follower, post-RIAA gain stage or output stage is included.
- No SPICE simulation, physical measurement or hardware test was performed.
- No phono THD or overload acceptance limit has been approved. Do not compare this result with line-stage THD requirements as though they applied to PHONO.
- Next: perform a coupled nonlinear headroom calculation through the E88CC follower and loaded RIAA network; then check the ECC83S post-RIAA stage at low-frequency RIAA boost and high groove velocity. Validate the E88CC model against multiple JJ curves before relying on THD values.

No circuit value or architecture is approved by this screen. G2 remains open.
