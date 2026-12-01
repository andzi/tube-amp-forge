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

For a cathode follower with voltage gain magnitude Av, the first-order grid capacitance is:

\(C_{grid}=C_{gk}+C_{ga}(1-A_v)\)

The candidate calculation script uses the current JJ typical values Cgk = 5.8 pF and Cga = 5.1 pF. At the rounded Av = 0.94:
- Cgrid, JJ typical = 5.8 + 5.1(1 − 0.94) = 6.106 pF.
- Cgrid, unmodified model = 2.3 + 2.2(1 − 0.94) = 2.432 pF.

For Rgrid = 200 kΩ:

\(f_c=1/(2\pi R_{grid}C_{grid})\)

| Basis | Cgrid | fc | Attenuation at 20 kHz |
|---|---:|---:|---:|
| JJ typical capacitances | 6.106 pF | 130.3 kHz | −0.1011 dB |
| Unmodified Koren subcircuit | 2.432 pF | 327.2 kHz | −0.0162 dB |

Thus the candidate screen's approximately 0.10 dB estimate is consistent with JJ typical capacitances, but an LTspice run using the current unmodified ECC99 subcircuit would instead model approximately 0.016 dB from this simplified pole. The difference is approximately 0.085 dB at 20 kHz. This is not a full-stage AC simulation; it is a one-pole consistency calculation.

The corresponding first-order thermal noise of the 200 kΩ grid-return resistor, integrated over 200 Hz–20 kHz through this RC pole at 293.15 K, is 7.98 µV RMS at the grid node for either capacitance basis to the displayed precision. The pole is far above the integration band, so this noise result changes negligibly. This is a resistor-only contribution, not total ECC99 tube noise or full-chain noise.

## 5. Reproducible calculation

Inputs: Rgrid = 200 kΩ; Av = 0.94 (rounded candidate gain used only for the Miller estimate); JJ Cgk = 5.8 pF; JJ Cga = 5.1 pF; Koren-library CCG = 2.3 pF; CGP = 2.2 pF; T = 293.15 K; noise integration 200 Hz to 20 kHz.

Equations:
- Cgrid = Cgk + Cga(1 − Av)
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
5. The previous 200 kΩ grid-return noise estimate is not materially changed by this correction; the high-frequency attenuation must be modelled using the JJ capacitances.
6. No operating point, resistor, tube complement, supply or topology is approved by this audit.

## 7. Evidence limits

This is a manufacturer-specification comparison and independent analytical calculation. It is not calibrated curve digitization, nonlinear-model validation, an LTspice simulation, a physical measurement, a tube-spread/ageing/temperature analysis or a safety assessment.

The ECC99 curve-validation protocol remains mandatory before the candidate's DC current, gm, rp, distortion or headroom is relied upon.
## 8. Capacitance-adjusted LTspice wrapper

Added simulation/models/JJ_ECC99_JJ_TYPICAL_CAPS.lib. It defines separate section-I and section-II wrappers using the unchanged third-party nonlinear Koren parameters and current JJ typical capacitances. Load simulation/models/JJ_Triodes_Koren.lib first, then this wrapper file. The original JJ-ECC99 subcircuit is preserved unchanged.

The wrapper is a model-configuration artifact only. Its LTspice syntax and operation have not yet been exercised in LTspice; no simulation result is claimed. It remains a typical-capacitance nominal model, not a tube-spread model or a validated nonlinear model.
