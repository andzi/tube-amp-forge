# G2 — LL1941 Loaded Magnetizing-Inductance Requirement Envelope

**Revision:** 0.1  
**Recorded:** 2026-12-01T15:45:00+02:00 (Europe/Vilnius)  
**Status:** Analytical feasibility requirement; actual transformer parameter unknown  
**Gate:** G2 PHONO MM/MC — OPEN  
**Calculation:** `analysis/phono/ll1941_loaded_lm_requirement.py`

## 1. Objective

Extend the LL1941 1:16 magnetizing-inductance sensitivity to both manufacturer connection ratios and all three candidate cartridge-referred loads. Determine the primary-referred magnetizing inductance required for no more than 1.0 dB first-order attenuation at 20 Hz.

This calculation answers a design requirement question: **what Lm would be needed?** It does not claim that the LL1941 meets that requirement.

## 2. Inputs and evidence classification

**Manufacturer data already transcribed in** `docs/G2_LL1941_LOADED_MC_SUT_SCREEN_REV0_2.md`:
- 1:16 primary winding DCR: 1.6 Ω (two 0.8 Ω windings in series).
- 1:32 primary winding DCR: 0.4 Ω (two 0.8 Ω windings in parallel).
- Secondary DCR: 210 Ω (two 105 Ω windings in series).
- Manufacturer response statement: 10 Hz–100 kHz ±1 dB for 1:16, 10 Ω source and open secondaries. No equivalent 1:32 condition is specified.

**Cartridge nominal resistive approximations:** DL-103 = 40 Ω; Quintet Red = 7 Ω. These are treated as frequency-independent source resistances solely for this first-order screen.

**Secondary load networks** are the existing nominal E96 arrangements from PH-003:
- 1:16: 40 Ω target = 12.1 kΩ || 47 kΩ; 100 Ω = 53.6 kΩ || 47 kΩ; 500 Ω = 127 kΩ.
- 1:32: 40 Ω target = 287 kΩ || 47 kΩ; 100 Ω = 102 kΩ; 500 Ω = 511 kΩ.

The reflected cartridge load includes primary DCR and secondary DCR. Resistor tolerances, contact resistance and winding tolerances are not included.

## 3. Method

For turns ratio (n=N_s/N_p), cartridge source resistance (R_c), primary DCR (R_p), secondary DCR (R_s), and external secondary load (R_L), the primary-referred resistance loading the magnetizing inductance is:

[
R_{eq}=(R_c+R_p)parallelrac{R_L+R_s}{n^2}
]

With a shunt magnetizing inductance (L_m), the first-order high-pass corner is:

[
f_c=rac{R_{eq}}{2pi L_m}
]

The normalized magnitude is:

[
|H(f)|=rac{f}{sqrt{f^2+f_c^2}}
]

For maximum attenuation of 1.0 dB at 20 Hz:

[
|H(20)|ge 10^{-1/20}
]

[
f_{c,max}=20sqrt{10^{1/10}-1}=10.176 	ext{Hz}
]

[
L_{m,min}=rac{R_{eq}}{2pi f_{c,max}}
]

## 4. Results

Required primary-referred (L_m) for no more than 1.0 dB loss at 20 Hz:

| Ratio | Cartridge | Target load | Actual nominal reflected load | (R_{eq}) | Required (L_m) |
|---|---|---:|---:|---:|---:|
| 1:16 | DL-103 | 40 Ω | 40.009 Ω | 19.970 Ω | 0.3123 H |
| 1:16 | DL-103 | 100 Ω | 100.240 Ω | 29.260 Ω | 0.4576 H |
| 1:16 | DL-103 | 500 Ω | 498.514 Ω | 38.386 Ω | 0.6003 H |
| 1:16 | Quintet Red | 40 Ω | 40.009 Ω | 7.027 Ω | 0.1099 H |
| 1:16 | Quintet Red | 100 Ω | 100.240 Ω | 7.910 Ω | 0.1237 H |
| 1:16 | Quintet Red | 500 Ω | 498.514 Ω | 8.454 Ω | 0.1322 H |
| 1:32 | DL-103 | 40 Ω | 40.045 Ω | 20.009 Ω | 0.3129 H |
| 1:32 | DL-103 | 100 Ω | 100.214 Ω | 28.760 Ω | 0.4498 H |
| 1:32 | DL-103 | 500 Ω | 499.629 Ω | 37.375 Ω | 0.5845 H |
| 1:32 | Quintet Red | 40 Ω | 40.045 Ω | 6.236 Ω | 0.0975 H |
| 1:32 | Quintet Red | 100 Ω | 100.214 Ω | 6.889 Ω | 0.1077 H |
| 1:32 | Quintet Red | 500 Ω | 499.629 Ω | 7.292 Ω | 0.1140 H |

The 1:32 required values are requirements on the actual parallel-primary connection's effective magnetizing inductance. They are **not** inferred from the 1:16 datasheet response.

## 5. Cross-check and ideal-winding sensitivity

An independent direct substitution of each (R_{eq}) into (L_m=R_{eq}/(2picdot10.176)) reproduces the table. The dimensional result is (Omega/(	ext{s}^{-1})=	ext{H}).

For scale only, an ideal pair of identical, perfectly coupled primary windings would give (L_{m,1:32}=L_{m,1:16}/4). If the earlier 1:16 lower-bound scenario of 0.363 H were used, the hypothetical 1:32 value would be 0.09075 H. The resulting 20 Hz losses are:

| Cartridge | 1:32 load | Hypothetical 20 Hz loss |
|---|---:|---:|
| DL-103 | 40 Ω | −6.11 dB |
| DL-103 | 100 Ω | −8.67 dB |
| DL-103 | 500 Ω | −10.70 dB |
| Quintet Red | 40 Ω | −1.14 dB |
| Quintet Red | 100 Ω | −1.35 dB |
| Quintet Red | 500 Ω | −1.49 dB |

This ideal scaling scenario shows why the 1:32 connection must not inherit the 1:16 response claim. It is not a measured value or a validated LL1941 prediction. The 0.363 H starting point itself is a first-order inference from the 1:16 unloaded manufacturer test condition, not an actual Lm measurement.

## 6. Engineering interpretation

1. For the DL-103, a 1.0 dB/20 Hz target requires approximately 0.31–0.60 H across the three candidate loads for either ratio in this simplified model.
2. For Quintet Red, the corresponding requirement is approximately 0.098–0.132 H.
3. Higher cartridge-referred load raises (R_{eq}), increasing the required (L_m) and worsening low-frequency attenuation for a fixed (L_m).
4. The 1:32 configuration is not disqualified by this calculation; it is simply uncharacterized until its connected primary Lm and loaded response are known.
5. The 40–500 Ω load selector therefore cannot be assessed on gain/noise alone. Low-frequency response is a coupled function of cartridge resistance, ratio, load and transformer Lm.

## 7. Limitations and required next evidence

This is a one-pole model. It omits leakage inductance, winding capacitance, interwinding capacitance, core loss, nonlinear permeability, frequency-dependent winding resistance, cartridge inductance/complex impedance, cable capacitance, electrostatic coupling and physical magnetic pickup. It does not model saturation or large-signal core flux.

The following evidence is needed before the MC transformer response can be closed:
1. Manufacturer-supplied equivalent-circuit data or measured primary magnetizing inductance for each actual connection.
2. Loaded complex frequency response with representative 7 Ω and 40 Ω source impedances and the actual candidate secondary loads.
3. Low-frequency level/flux sweep to identify level-dependent response and distortion.
4. High-frequency loaded response to characterize leakage/capacitance resonance.
5. Repeat with representative cartridge/cable impedance and input capacitance.

No SPICE simulation, transformer measurement, physical test, circuit approval or G2 gate closure is claimed.

## 8. Provenance

- Lundahl LL1941 one-page datasheet: https://www.lundahltransformers.com/wp-content/uploads/datasheets/1941.pdf
- Existing project load/DCR derivation: `docs/G2_LL1941_LOADED_MC_SUT_SCREEN_REV0_2.md`, Sections 1, 12–14.
- Reproducible calculation: `analysis/phono/ll1941_loaded_lm_requirement.py`.

**Classification:** manufacturer specifications (DCR, connection ratios, stated response test condition); analytical calculation (resistive loading and required Lm); assumptions (frequency-independent cartridge resistance and one-pole model); hypothetical sensitivity (ideal Lm ratio scaling); engineering judgment (next evidence required). No topology or value is approved.
