# D-026 ECC83S Line-Stage Resistor Thermal Noise — Closed-Loop MNA Screen

**Revision:** 0.1  
**Date:** 2026-12-01  
**Status:** Analytical resistor-noise propagation; candidate model only  
**Affected requirements:** PERF-006; D-026 G1 line-stage candidate  
**Calculation:** `analysis/line_stage/d026_ecc83_resistor_noise_mna.py`

## 1. Objective

Calculate the thermal-noise contribution of every explicit D-026 resistor in the existing small-signal MNA and propagate it to the internal D-026 output with the global-feedback loop closed. Use shorted input conditions for the PERF-006 noise context: external source resistance is set to 0 Ω. Tube noise is excluded from this calculation and combined separately only over the common 200 Hz–20 kHz band.

## 2. Method

For a resistor directly shunting two nodes, use its Norton current-noise PSD:

`S_i = 4 k T / R`

For a resistor R in a series RC branch with total branch impedance Z, the equivalent terminal current-noise PSD is:

`S_i,terminal(f) = 4 k T R / |Z(f)|^2`

Each resistor source is independent. A current source is stamped across the same branch terminals as the corresponding branch admittance; its output transfer is solved through the complete augmented MNA. Three zero-volt series sources remain between external and internal tube-grid nodes so the topology is identical to the tube-noise model.

Temperature is 290 K. A-weighting uses the same mathematical analog function as the D-026 tube-noise report. No analyzer conformance is claimed.

## 3. Included resistors and assumptions

| Resistor | Value | Connection / treatment |
|---|---:|---|
| R_A1, R_A2 | 68 kΩ each | Plate resistors to AC ground |
| R_K1, R_K2 | 2.26 kΩ each | Gain-triode cathode resistors |
| R_K3 | 40.2 kΩ | Follower cathode resistor |
| R_G1, R_G2, R_G3 | 1 MΩ each | External grid returns |
| R_FB | 30 kΩ | In series with 22 µF global-feedback capacitor |
| R_STOP1, R_STOP2 | scenario value | In series with 0.47 µF interstage coupling capacitors |
| R_SOURCE | 0 Ω | Shorted input condition; no source-resistor thermal noise |
| R_STOP,input | scenario value | In series with 0.47 µF input coupling capacitor |
| R_LOAD | 100 kΩ | D-026 output load / following-stage input model |

Nominal scenario: 1.0 kΩ grid stoppers, 5 pF internal-node stray capacitance and 10 pF output-stage input capacitance. Stress scenario: 4.7 kΩ grid stoppers, 15 pF internal-node stray capacitance and 50 pF output-stage input capacitance. The input source is shorted in both noise scenarios; the source-resistance values used in the earlier AC stability cases are not included as input noise sources here.

The 100 kΩ output-load resistor is included as a thermal-noise source because it is an explicit resistive load in the MNA. It is an interface/load contribution, not an internal D-026 component.

## 4. Resistor-noise results

A-weighted contributions at the internal D-026 output, integrated 200 Hz–20 kHz:

| Resistor source | Nominal | Stress |
|---|---:|---:|
| P1 plate, 68 kΩ | 2.0709 µV | 2.0718 µV |
| K1 cathode, 2.26 kΩ | 8.5070 µV | 8.5102 µV |
| P2 plate, 68 kΩ | 0.1210 µV | 0.1226 µV |
| K2 cathode, 2.26 kΩ | 0.5060 µV | 0.5121 µV |
| K3 cathode, 40.2 kΩ | 0.0025 µV | 0.0027 µV |
| G1 grid return, 1 MΩ | 0.1924 µV | 0.8916 µV |
| G2 grid return, 1 MΩ | 0.5500 µV | 0.5870 µV |
| G3 grid return, 1 MΩ | 0.0322 µV | 0.0354 µV |
| 100 kΩ output load | 0.0016 µV | 0.0017 µV |
| 30 kΩ feedback resistor | 2.3366 µV | 2.3375 µV |
| G2 grid stopper | 0.3143 µV | 0.6829 µV |
| G3 grid stopper | 0.0302 µV | 0.0709 µV |
| Input source resistance (0 Ω) | 0 | 0 |
| G1 grid stopper | 6.0163 µV | 12.9993 µV |
| **RSS resistor total** | **10.9098 µV** | **15.9076 µV** |

The G1 cathode resistor and first-grid stopper dominate. The 4.7 kΩ stress grid stopper increases the G1 stopper contribution from approximately 6.02 µV to 13.00 µV A-weighted. This is a material noise sensitivity and should be weighed against RF stability and layout requirements before fixing the stopper value.

The A-weighted resistor-only RSS over 20 Hz–20 kHz is 10.9118 µV nominal and 15.9104 µV stress; the 200 Hz–20 kHz values above are used for like-bandwidth combination with the Blencowe tube model.

## 5. Combined D-026 tube-plus-resistor partial

The series-grid-source tube-noise report gives the following 200 Hz–20 kHz internal-output values for shorted input conditions:
- Nominal: 14.1006 µV RMS unweighted; 11.3208 µV RMS A-weighted.
- Stress: 14.1153 µV RMS unweighted; 11.3248 µV RMS A-weighted.

RSS-combining independent tube and resistor contributions at the same internal reference plane and over the same 200 Hz–20 kHz band:

| Result | Nominal | Stress |
|---|---:|---:|
| Tube-only A-weighted | 11.3208 µV | 11.3248 µV |
| Resistor-only A-weighted | 10.9098 µV | 15.9076 µV |
| **Tube + resistor A-weighted partial** | **15.7221 µV** | **19.5270 µV** |
| Tube-only unweighted | 14.1006 µV | 14.1153 µV |
| Resistor-only unweighted | 13.7345 µV | 20.0405 µV |
| **Tube + resistor unweighted partial** | **19.6841 µV** | **24.5125 µV** |

These are D-026 internal-output partials, not output-connector noise or PERF-006 verification. They exclude the E88CC volume buffer, tone network, output stage, source selector, relay contacts, heater/PSU coupling, layout/magnetic coupling, microphonics, grid current, tube spread and ageing. The Blencowe tube term remains restricted to 200 Hz–20 kHz; resistor terms are also reported over 20 Hz–20 kHz.

## 6. Cross-checks and limitations

- Each direct shunt resistor uses the standard (4kT/R) Norton current-noise PSD.
- Each resistor embedded in a series RC branch uses (4kTR/|Z|^2), consistent with a series thermal voltage source transformed to the branch Norton equivalent.
- The input source resistance is 0 Ω for the shorted-input noise case; the G1 grid stopper remains present and contributes noise.
- The global-feedback resistor is treated as a resistor in series with the feedback capacitor; its noise injection is frequency-dependent through the branch impedance.
- The MNA is linearized at the D-026 nominal Q points. No resistor tolerance, temperature variation, tube spread, or correlated noise is included.
- No SPICE noise analysis, physical measurement, complete-system noise budget or safety review was performed.

## 7. Engineering disposition

Carry the nominal/stress D-026 tube-plus-resistor partials of 15.72 / 19.53 µV RMS A-weighted over 200 Hz–20 kHz at the internal D-026 output. The dominant resistor terms are the first gain-stage cathode resistor and first grid stopper. Do not reduce grid-stopper values without a separate stability/RF/layout assessment. Next integrate the volume-buffer, passive tone-network and RCA/XLR output-stage noise at a common connector reference plane and reconcile the complete measurement bandwidth before evaluating PERF-006. No requirement or design decision is changed.

## 8. Sources

1. `docs/G1_ECC83S_GLOBAL_FEEDBACK_AC_MNA_REV0_3.md` and `analysis/line_stage/ecc83_global_feedback_ac_mna.py`, D-026 topology, Q points and scenario assumptions.
2. `docs/G1_D026_ECC83_SERIES_GRID_NOISE_MNA_REV0_1.md`, series grid-noise formulation and Blencowe tube-noise propagation.
3. Standard Johnson–Nyquist resistor thermal-noise relation, (S_v=4kTR) and (S_i=4kT/R), at the stated resistor temperature.

No SPICE simulation, physical measurement, requirement verification, design approval or G1 gate closure is claimed.
