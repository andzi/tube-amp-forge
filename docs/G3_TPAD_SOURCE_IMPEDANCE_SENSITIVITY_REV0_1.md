# G3 — 50 kΩ Binary T-Pad Source-Impedance Sensitivity

**Revision:** 0.1  
**Recorded:** 2026-12-01  
**Status:** Analytical sensitivity; attenuator remains a proposal  
**Gate:** G3 line/control/tone — OPEN  
**Calculation:** `analysis/volume_control/tpad_source_impedance_sensitivity.py`

## 1. Objective

Quantify how source-selector output resistance, in series with the proposed fixed 50 kΩ source resistor, affects the seven-section matched T-pad's maximum-volume insertion loss, attenuation law, output thermal noise and channel balance.

## 2. Model

- Seven ideal matched T sections: 0.5, 1, 2, 4, 8, 16 and 32 dB.
- 128 codes, 0–63.5 dB in 0.5 dB increments.
- Fixed series resistor: 50 kΩ.
- Following E88CC volume-buffer termination: 50 kΩ.
- External source resistance cases: 0, 100, 600 and 2,200 Ω, added in series with the fixed 50 kΩ.
- All resistors at 290 K; ideal relay contacts; exact nominal T-section values.
- The 2.2 kΩ case is a reference sensitivity inherited from the earlier IEC 61938 interface discussion, not a confirmed source-selector output impedance or a project requirement.

The nodal model contracts bypassed T sections exactly. For each of 128 codes it calculates both the 1 V Thevenin-source transfer and the output Thevenin resistance using a 1 A test current.

## 3. Maximum-volume insertion loss

At maximum volume all T sections are bypassed. The 50 kΩ load is driven through the fixed 50 kΩ series resistor plus external source resistance (R_s):

\[
A_v=\frac{50\,k\Omega}{50\,k\Omega+50\,k\Omega+R_s}
\]

| External source resistance | Maximum-volume insertion loss | Additional loss vs 0 Ω |
|---:|---:|---:|
| 0 Ω | −6.0206 dB | 0 dB |
| 100 Ω | −6.0293 dB | −0.0087 dB |
| 600 Ω | −6.0726 dB | −0.0520 dB |
| 2.2 kΩ | −6.2096 dB | −0.1890 dB |

The external source resistance changes the common gain offset. Because every T section remains terminated in its nominal 50 kΩ image impedance, the normalized attenuation from one code to another remains the intended binary law in this ideal resistive model. Maximum calculated code-law error was below numerical precision (less than (10^{-10}) dB).

## 4. Output thermal-noise sensitivity

The output Thevenin resistance was solved independently at every code with the signal source set to zero and the 50 kΩ output termination connected.

| External source resistance | Output (R_{th}), min–max across codes | Integrated noise range, 20 Hz–20 kHz |
|---:|---:|---:|
| 0 Ω | 25,000.000–25,000.000 Ω | 2.8284–2.8284 µV RMS |
| 100 Ω | 25,000.000–25,024.975 Ω | 2.8284–2.8298 µV RMS |
| 600 Ω | 25,000.000–25,149.105 Ω | 2.8284–2.8368 µV RMS |
| 2.2 kΩ | 25,000.000–25,538.160 Ω | 2.8284–2.8587 µV RMS |

The external source resistance is treated as a physical resistor at the same 290 K temperature. Its Johnson noise is included by the output Thevenin calculation. Actual active-source noise and frequency-dependent output impedance are not represented.

## 5. Inter-channel source-resistance mismatch

If one channel has 0 Ω external source resistance and the other 2.2 kΩ, the maximum-volume channel-level difference is:

\[
\Delta G=20\log_{10}\left(\frac{100\,k\Omega+2.2\,k\Omega}{100\,k\Omega}\right)
=0.1890\,dB
\]

This is below PERF-009's 0.5 dB limit in isolation, but consumes 0.189 dB of the total channel-balance budget before resistor mismatch, relay contact resistance, source-stage gain mismatch, buffer mismatch, temperature and frequency-dependent effects. It is not a guarantee of system tracking.

For an ideal purely resistive source mismatch, the 0.5 dB threshold corresponds to an external source-resistance difference of approximately:

\[
\Delta R_{s,max}=100\,k\Omega\left(10^{0.5/20}-1\right)=5.93\,k\Omega
\]

This is only the isolated source-resistance contribution; the real design needs margin.

## 6. Engineering disposition

- The earlier 0.19 dB common insertion-loss estimate at 2.2 kΩ is confirmed.
- The 2.2 kΩ case does not change the ideal 0.5 dB-step attenuation law, but it does change absolute insertion loss and slightly increases code-dependent output noise.
- The source selector's actual left/right output impedance must be measured or bounded before the volume-control tracking budget is closed.
- Do not use the 2.2 kΩ reference as a substitute for the actual phono-buffer, Bluetooth-module or source-selector impedances.

## 7. Limitations and next work

Relay contact resistance, parasitic capacitance/inductance, finite bypass resistance, resistor tolerances, temperature coefficients, actual source/buffer impedance versus frequency, tube noise, input capacitance and physical layout remain excluded. No SPICE simulation, physical measurement or design approval is claimed.

**Evidence classification:** analytical nodal calculation, deterministic source-resistance sensitivity, explicit assumptions.
