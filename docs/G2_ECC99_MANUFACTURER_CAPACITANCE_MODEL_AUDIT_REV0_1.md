# G2 — ECC99 Manufacturer Capacitance vs Koren Subcircuit Audit

**Revision:** 0.1  
**Recorded:** 2026-12-01 (Europe/Vilnius)  
**Status:** Analytical source/model consistency audit; candidate remains exploratory  
**Gate:** G2 PHONO / G5 auxiliary power — OPEN

## 1. Objective

Audit the ECC99 parallel Q4 candidate's 200 kΩ grid-return calculation against the capacitances embedded in the repository's LTspice Koren subcircuit. This check is independent of the still-incomplete nonlinear curve validation.

## 2. Source hierarchy and ratings reconciliation

Current JJ Electronic ECC99 datasheet (official manufacturer PDF):

https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc99.pdf

The current official PDF gives:
- Heater: 6.3 V / 0.8 A or 12.6 V / 0.4 A.
- Typical point: 150 V, −4 V, 18 mA, gm 9.5 mS, ri 2.3 kΩ, μ 22.
- Limiting values: 400 V anode voltage, 60 mA cathode current, 200 V heater-cathode voltage, **3.5 W anode dissipation**.
- Capacitances: Cgk = 5.8 pF (both sections); Cga = 5.1 pF (both sections); Ca = 0.91 pF (section I) and 0.81 pF (section II).

An older third-party-hosted JJ ECC99 datasheet copy surfaced during source comparison and states 5 W anode dissipation. The current official JJ PDF states 3.5 W. The project must use the current official manufacturer's 3.5 W value unless JJ supplies a newer controlled document. The existing project use of 3.5 W is retained; the 5 W mirror is not used as a design rating.

The official PDF is indexed and its numerical specification text is retrievable, but its original PDF bytes have not been archived into this repository and no SHA-256 has been recorded. The plotted curve coordinates remain undigitized.

## 3. Repository Koren subcircuit mismatch

The current simulation/models/JJ_Triodes_Koren.lib ECC99 subcircuit contains:
- CCG = 2.3 pF
- CGP = 2.2 pF
- CCP = 1.0 pF

These are third-party Koren-library parasitic values, not the current JJ typical capacitances. They materially understate the grid capacitances compared with JJ's current typical data:
- Cgk: 2.3 pF in model vs 5.8 pF from JJ (+3.5 pF omitted).
- Cga: 2.2 pF in model vs 5.1 pF from JJ (+2.9 pF omitted).
- Plate-cathode capacitance: 1.0 pF in model vs 0.91/0.81 pF in JJ data (model is 0.09/0.19 pF higher).

The nonlinear DC Koren current law is unaffected by this capacitance discrepancy. AC input capacitance, high-frequency response, grid-current transient behavior and noise bandwidth calculations using the unmodified subcircuit can be affected.

Do not silently edit the third-party model in place: preserve its provenance and parameters. Any later LTspice candidate should use an explicitly named JJ-capacitance-adjusted variant (or explicit external correction capacitors), with section-I/II values distinguished and the original model retained.

## 4. Independent calculation of the 200 kΩ grid-return pole

For a cathode follower with voltage gain magnitude Av, the plate is at AC ground. The grid-to-plate capacitance is therefore directly connected to AC ground, while the grid-to-cathode capacitance is bootstrapped by the cathode voltage:

\(C_{in}=C_{ga}+C_{gk}(1-A_v)\)

The earlier audit used the opposite Miller assignment. That was an error: it treated Cgk as the direct shunt capacitance and attenuated Cga. The corrected calculation and affected project script have now been updated.

Using the current JJ typical values Cgk = 5.8 pF and Cga = 5.1 pF at rounded Av = 0.94:
- Cgrid, JJ typical = 5.1 + 5.8(1 − 0.94) = 5.448 pF.
- Cgrid, unmodified model = 2.2 + 2.3(1 − 0.94) = 2.338 pF.

For Rgrid = 200 kΩ:

\(f_c=1/(2\pi R_{grid}C_{grid})\)

| Basis | Cgrid | fc | Attenuation at 20 kHz |
|---|---:|---:|---:|
| JJ typical capacitances | 5.448 pF | 146.1 kHz | −0.08067 dB |
| Unmodified Koren subcircuit | 2.338 pF | 340.4 kHz | −0.01497 dB |

The difference between these first-order poles is approximately 0.0657 dB at 20 kHz. This is not a full-stage AC simulation; it is a one-pole consistency calculation.

The corresponding first-order thermal noise of the 200 kΩ grid-return resistor, integrated over 200 Hz–20 kHz through this RC pole at 293.15 K, is 7.982 µV RMS at the grid node with JJ typical capacitances and 8.002 µV RMS with the unmodified model capacitances. The pole is far above the integration band, so the resistor-noise result changes negligibly. This is a resistor-only contribution, not total ECC99 tube noise or full-chain noise.

## 5. Reproducible calculation

Inputs: Rgrid = 200 kΩ; Av = 0.94 (rounded candidate gain used only for the Miller estimate); JJ Cgk = 5.8 pF; JJ Cga = 5.1 pF; Koren-library CCG = 2.3 pF; CGP = 2.2 pF; T = 293.15 K; noise integration 200 Hz to 20 kHz. For this cathode-follower configuration use Cgrid = Cga + Cgk(1 − Av), not Cgk + Cga(1 − Av).

Equations:
- Cgrid = Cga + Cgk(1 − Av) for this cathode-follower topology
- fc = 1/(2πRC)
- |H(f)| = 1/sqrt(1 + (f/fc)^2)
- vn² = integral from f1 to f2 of 4 k T R |H(f)|² df
- vn² = 4 k T R fc [atan(f2/fc) − atan(f1/fc)]

Dimensional check: 4kTR has units V²/Hz; multiplying by bandwidth (Hz) gives V².

## 6. Engineering disposition

1. Retain the current JJ 3.5 W per-section dissipation limit; do not adopt the older 5 W mirror.
2. Keep the existing ECC99 nonlinear Koren parameters unchanged pending calibrated curve extraction and independent validation.
3. Do not use the unmodified Koren subcircuit's ECC99 capacitances as JJ manufacturer-typical AC data.
4. Before any LTspice full-chain Q4 simulation, create and review a provenance-preserving capacitance-adjusted ECC99 model variant or explicit correction network. Keep the nonlinear model's status as unvalidated.
5. Corrected the reversed Miller-capacitance assignment in the original ECC99 screen and audit. The 200 kΩ attenuation is now approximately −0.081 dB at 20 kHz using JJ typical capacitances; the output-referred resistor-noise contribution remains approximately 7.49 µV RMS in the detailed follower calculation.
6. No operating point, resistor, tube complement, supply or topology is approved by this audit.

## 7. Evidence limits

This is a manufacturer-specification comparison and independent analytical calculation. It is not calibrated curve digitization, nonlinear-model validation, an LTspice simulation, a physical measurement, a tube-spread/ageing/temperature analysis or a safety assessment.

The ECC99 curve-validation protocol remains mandatory before the candidate's DC current, gm, rp, distortion or headroom is relied upon.
## 8. Capacitance-adjusted LTspice wrapper

Added simulation/models/JJ_ECC99_JJ_TYPICAL_CAPS.lib. It defines separate section-I and section-II wrappers using the unchanged third-party nonlinear Koren parameters and current JJ typical capacitances. Load simulation/models/JJ_Triodes_Koren.lib first, then this wrapper file. The original JJ-ECC99 subcircuit is preserved unchanged.

The wrapper is a model-configuration artifact only. Its LTspice syntax and operation have not yet been exercised in LTspice; no simulation result is claimed. It remains a typical-capacitance nominal model, not a tube-spread model or a validated nonlinear model.


## 9. Error correction record — 2026-12-01

The first revision of this audit and the earlier ECC99 candidate script used Cgk + Cga(1 − Av). That expression is incorrect for a cathode follower because the plate is AC-grounded: Cga is the direct grid-to-ground capacitance and Cgk is bootstrapped by the cathode. The correct expression is Cga + Cgk(1 − Av). The script analysis/phono/ecc99_capacitance_model_audit.py and the candidate script analysis/phono/ecc99_parallel_phono_follower_screen.py have been corrected. The earlier 6.106 pF / 130.3 kHz / −0.1011 dB result is superseded by 5.448 pF / 146.1 kHz / −0.08067 dB for Av=0.94. The earlier resistor-noise estimate is essentially unchanged. No DC Q-point, nonlinear result or power budget is changed by this small-signal capacitance correction.
