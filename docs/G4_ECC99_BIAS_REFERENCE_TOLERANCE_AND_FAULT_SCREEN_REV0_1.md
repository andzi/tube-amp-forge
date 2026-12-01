# ECC99 Independent-Cathode Bias Reference — Tolerance and Single-Fault Screen

**Revision:** 0.1  
**Date:** 2026-12-01  
**Status:** Analytical DC screen; bias-reference topology and component values not approved  
**Affected design:** G4 independent-cathode ECC99 RCA output alternative  
**Requirements:** PERF-002, PERF-005, PERF-007; G4 output-stage bias and single-fault interface  
**Calculation:** `analysis/rca/ecc99_bias_reference_fault_screen.py`

## 1. Objective

Quantify the independent-cathode ECC99 output stage's sensitivity to grid-reference voltage, B+ and cathode-resistor tolerance; compare a B+-tracking divider with a regulated-reference tolerance envelope; and identify safe outcomes for reference open/overvoltage faults. Correct an ambiguity in the preceding isolated-branch proposal about grid-return redundancy.

This is a DC quasi-static calculation using the project's third-party Koren ECC99 model. It is not SPICE, a JJ production-tube guarantee, a complete bias-supply design or a safety review.

## 2. Controlled model and assumptions

The topology screened is the isolated-cathode alternative:
- B+ nominal 250 V;
- one independent 5.6 kΩ cathode resistor per ECC99 section;
- 22 Ω cathode/output isolation resistor;
- grid reference nominal 96.40993185 V;
- one ECC99 triode section per branch;
- Koren parameters MU=23.21, EX=1.482, KG1=460.3, KP=178.32, KVB=300, VCT=0 from `simulation/models/JJ_Triodes_Koren.lib`.

Deterministic tolerance envelope (proposal, not approved):
- B+ = 237.5–262.5 V (±5%);
- reference = 95.9099–96.9099 V (±0.5 V);
- each cathode resistor = 5.544–5.656 kΩ (±1%).

The model solves:

[
I_a=I_K(V_{PK},V_{GK}),quad
V_K=I_aR_K,quad V_{PK}=V_{B+}-V_K,quad V_{GK}=V_{REF}-V_K
]

The small-signal midband branch output-impedance estimate is:

[
Z_{out}approx22 Omega+left(rac{1}{R_K}+g_m+g_pight)^{-1}
]

This excludes output-coupling reactance, cable/load parasitics, tube spread and frequency-dependent model error.

## 3. Regulated-reference deterministic corners

All eight combinations of B+, reference and cathode-resistor endpoints were evaluated.

| Quantity | Minimum | Maximum |
|---|---:|---:|
| Section anode current | 17.566 mA | 18.271 mA |
| Cathode voltage | 99.317 V | 101.331 V |
| Plate-to-cathode voltage | 137.208 V | 162.146 V |
| Grid-to-cathode voltage | −4.480 V | −3.348 V |
| Average quiescent plate dissipation | 2.427 W | 2.945 W |
| Cathode-resistor dissipation | 1.745 W | 1.851 W |
| Midband branch output impedance | 117.87 Ω | 120.72 Ω |

The worst modeled average plate dissipation is 0.555 W below the conservative 3.5 W/section working limit. The result is a model-based margin only; it does not include tube spread, ageing, temperature, grid current or transient overload.

The 5.6 kΩ resistor's calculated quiescent dissipation is below 1.86 W across these corners. The actual resistor rating must account for chassis temperature, mounting, voltage rating, abnormal operation and manufacturer derating. No rating is selected here.

## 4. B+-tracking divider comparison

For an ideal divider with fixed ratio (V_{REF}/V_{B+}=96.4099/250), B+ ±5% produces:
- (V_{REF}=91.589) to 101.230 V (±4.82 V);
- section current 16.847–19.004 mA;
- average plate dissipation 2.396–2.986 W;
- cathode voltage 95.251–105.397 V.

This divider-tracking envelope remains below 3.5 W in the nominal Koren model, but it does not meet the previously screened ±0.5 V reference-accuracy target. A passive divider also does not provide a controlled response to an open divider leg or a reference-node overvoltage. It is therefore not the preferred reference architecture for further development.

The ±0.5 V reference band is a prior engineering screening target, not an approved requirement.

## 5. Reference-voltage fault sensitivity

At B+=250 V and Rk=5.6 kΩ:

| VREF | Ia | Vgk | Plate dissipation | Cathode-resistor power |
|---:|---:|---:|---:|---:|
| 0 V | 1.985 mA | −11.116 V | 0.474 W | 0.022 W |
| 96.410 V | 17.915 mA | −3.913 V | 2.681 W | 1.797 W |
| 100 V | 18.518 mA | −3.702 V | 2.709 W | 1.920 W |
| 105 V | 19.359 mA | −3.411 V | 2.741 W | 2.099 W |
| 110 V | 20.200 mA | −3.121 V | 2.765 W | 2.285 W |
| 120 V | 21.884 mA | −2.549 V | 2.789 W | 2.682 W |
| 250 V | 43.003 mA | +9.182 V | 0.395 W | **10.356 W** |

A reference collapse toward 0 V drives the stage toward cutoff in this model; this is a loss-of-function condition, not a predicted over-dissipation condition.

A reference node pulled toward B+ is a materially unsafe fault: the model predicts positive grid-to-cathode voltage and approximately 10.36 W in each 5.6 kΩ cathode resistor. The Koren model does not include grid current, so the 43.0 mA result is not a reliable upper bound on real fault current. Grid current, bias-source loading and resistor/transformer fault energy must be treated separately.

At the screened B+ and Rk corners, a reference ceiling of 105 V gives a maximum modeled average plate dissipation of approximately 3.017 W/section. This supports investigating an independent overvoltage clamp whose worst-case clamp voltage remains at or below 105 V. It does **not** select a clamp threshold or component: zener tolerance, dynamic resistance, minimum operating current, pulse rating, temperature, failure mode and the bias source's available fault current remain to be designed.

## 6. Grid-return redundancy correction and candidate load

The preceding isolated-branch report states that each grid has a 2 MΩ return, but later describes “two 2 MΩ returns per grid” as redundant. Those are not the same circuit. The documented proposal has one 2 MΩ return per grid (one per triode section); it does not provide redundancy against an open grid-return resistor.

An illustrative corrected arrangement is **two independent 3.9 MΩ resistors in parallel from each grid to the reference node**:
- nominal per-grid equivalent: 1.95 MΩ;
- two grids per channel: 975 kΩ;
- both channels: 487.5 kΩ;
- one resistor open on one grid: that grid retains a 3.9 MΩ DC return; total stereo loading changes but does not become open circuit.

This arrangement preserves approximately the existing 1 MΩ per-channel grid-return load while providing a single-open-resistor path. It is a proposal, not a selected circuit. Individual resistor voltage ratings, physical separation and failure mode still require review.

An illustrative 1 MΩ pull-down from the distributed reference node to signal ground would make an open/high-impedance bias-source failure tend toward 0 V (tube cutoff) rather than leave the reference node floating. With the above two-channel grid-return load and this pull-down:
- total DC reference load current at 96.410 V: 294.2 µA;
- droop at 1 kΩ reference-source output resistance: 0.294 V;
- maximum source resistance for 0.5 V droop: approximately 1.70 kΩ.

A practical design target of no more than 1 kΩ DC output resistance is therefore proposed to retain margin. The pull-down must be located at the actual distributed reference node; placing it only at the regulator does not protect against an open wire downstream.

The pull-down does **not** protect against a reference output short to B+. An independent overvoltage clamp and current-limited source are still required.

## 7. Engineering disposition

1. Do not use an unregulated B+-tracking divider as the preferred bias-reference solution.
2. Carry 96.410 V nominal, ±0.5 V at the grid-return node, as the current screening target only; it is not an approved requirement.
3. Require a defined low-failure reference state: an open/high-impedance source should pull the reference node toward signal ground and cut off the output stage.
4. Investigate an independent clamp with worst-case clamp voltage no higher than 105 V, plus current limiting. This is a model-derived protection target, not a component selection.
5. Correct the grid-return proposal before schematic integration: two independent 3.9 MΩ paths per grid are a candidate redundancy arrangement; the previously documented single 2 MΩ per grid is not redundant.
6. Re-run the integrated G3/D-026/ECC99 AC, noise and nonlinear cascade with the actual bias network, its output impedance, noise, ripple, startup and fault states before carrying the independent-branch topology into a schematic baseline.

No bias supply, zener string, regulator, resistor part, fuse, clamp part or PSU architecture is selected. No requirements or approved decisions are changed. G4 remains open.

## 8. Cross-checks and limitations

- The nominal point (17.9147 mA, 100.323 V cathode, 149.677 V plate-to-cathode, 2.6814 W) reproduces the preceding independent-branch calculation to the displayed precision.
- The eight regulated-reference corners were enumerated exhaustively for the stated three two-point variables; this is not a statistical or production worst-case analysis.
- The divider-tracking result was independently calculated using the same nominal divider ratio at both B+ endpoints.
- The 105 V ceiling screen was checked over the B+ and cathode-resistor corner endpoints.
- The model omits grid current, heater effects, tube/section spread, ageing, temperature, PSU source impedance, reference noise/ripple, transients and component failure physics.
- No SPICE simulation, physical measurement or qualified safety review was performed.

## 9. Sources

1. Project third-party model: `simulation/models/JJ_Triodes_Koren.lib`, ECC99 subcircuit parameters.
2. Project operating-point method: `analysis/rca/ecc99_independent_cathode_branch_proposal.py`.
3. JJ Electronic ECC99 datasheet and project source discussion: `docs/G4_RCA_ECC99_PARALLEL_CATHODE_FOLLOWER_SCREEN_REV0_1.md`. The accessible datasheet copies have a plate-dissipation rating ambiguity; 3.5 W/section is retained as the conservative working interpretation.

No SPICE simulation, physical measurement, requirement verification, design approval or G4 gate closure is claimed.
