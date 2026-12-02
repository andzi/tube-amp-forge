# G2 — LL1941 PH-003 Secondary-Load Resistor Tolerance Screen

**Revision:** 0.1  
**Recorded:** 2026-12-01T15:52:00+02:00 (Europe/Vilnius)  
**Status:** Analytical tolerance sensitivity; resistor tolerance is a design assumption  
**Gate:** G2 PHONO MM/MC — OPEN  
**Calculation:** `analysis/phono/ll1941_load_resistor_tolerance.py`

## 1. Objective

Quantify how ordinary external secondary-load resistor tolerances affect the cartridge-referred load for the existing E96 PH-003 networks. This supplements nominal load synthesis; it does not select resistor grade or approve the proposed 40–500 Ω range.

## 2. Inputs and method

Nominal secondary-load networks:
- 1:16: 40 Ω = 12.1 kΩ || 47 kΩ; 100 Ω = 53.6 kΩ || 47 kΩ; 500 Ω = 127 kΩ.
- 1:32: 40 Ω = 287 kΩ || 47 kΩ; 100 Ω = 102 kΩ; 500 Ω = 511 kΩ.

Use the existing nominal transformer winding DCR: primary 1.6 Ω at 1:16, 0.4 Ω at 1:32, and secondary 210 Ω. The cartridge-referred load is:

`R_MC = R_primary + (R_secondary_load + 210 Ω) / n²`

Each resistor in a network is moved simultaneously to its lower or upper tolerance limit. Because the network is monotonic, these give the worst-case minimum and maximum. Two resistor tolerance cases are screened: ±1% and ±5%.

**Held nominal / omitted:** transformer DCR tolerance, cartridge impedance tolerance/complexity, relay contact resistance, PCB/wiring resistance, temperature coefficient, resistor self-heating and measurement uncertainty. No distribution or statistical Monte Carlo is assumed.

## 3. Results

| Ratio | Target | Nominal load | With ±1% resistors | With ±5% resistors |
|---|---:|---:|---:|---:|
| 1:16 | 40 Ω | 40.009 Ω | 39.633–40.385 Ω | 38.129–41.888 Ω |
| 1:16 | 100 Ω | 100.240 Ω | 99.261–101.218 Ω | 95.349–105.131 Ω |
| 1:16 | 500 Ω | 498.514 Ω | 493.553–503.475 Ω | 473.709–523.319 Ω |
| 1:32 | 40 Ω | 40.045 Ω | 39.650–40.439 Ω | 38.073–42.017 Ω |
| 1:32 | 100 Ω | 100.214 Ω | 99.218–101.211 Ω | 95.234–105.195 Ω |
| 1:32 | 500 Ω | 499.629 Ω | 494.638–504.619 Ω | 474.677–524.580 Ω |

The resistor-tolerance contribution is approximately ±0.94–1.00% for ±1% resistors and ±4.70–4.99% for ±5% resistors. The fixed winding DCR reduces the percentage sensitivity slightly below the raw resistor tolerance.

## 4. Cross-check

The min/max corners were independently evaluated by applying the same tolerance factor to every secondary-load resistor, recomputing the parallel equivalent, adding nominal secondary DCR, dividing by the square of the turns ratio, and adding nominal primary DCR. All six nominal values reproduce the existing PH-003 load calculations to the displayed precision.

This is deterministic worst-case tolerance analysis, not Monte Carlo and not a statistical yield estimate.

## 5. Engineering interpretation

1. ±1% secondary-load resistors keep the resistor-only load error near ±1%; ±5% resistors produce approximately ±5%.
2. This does not establish the total cartridge-load accuracy because winding DCR tolerance and contact resistance have not been sourced.
3. For the DL-103, the nominal 1:32 40 Ω target is below the manufacturer's cited ≥100 Ω minimum and must remain excluded for that cartridge regardless of resistor tolerance.
4. A final load-selector specification should state resistor tolerance/tempco, contact resistance limits, and allowed cartridge-referred load error. These are design requirements to be established, not inferred from the nominal E96 values.

No relay topology, resistor grade, load value or circuit is approved.

## 6. Provenance and next work

- Nominal networks and LL1941 DCR: `docs/G2_LL1941_LOADED_MC_SUT_SCREEN_REV0_2.md`, PH-003 selectable-load section.
- Reproducible calculation: `analysis/phono/ll1941_load_resistor_tolerance.py`.

The next material uncertainty remains the actual loaded LL1941 response and its winding/core parameters. Resistor tolerance calculations cannot substitute for manufacturer equivalent-circuit data or transformer measurements.

**Classification:** existing manufacturer DCR specifications; analytical worst-case calculation; assumed ±1%/±5% resistor tolerance scenarios; engineering judgment. No simulation or physical measurement is claimed.


## Complete MM-interface correction — 2026-12-01

The nominal E96 networks and tolerance results in this revision were calculated using the resistive-only secondary load and winding DCR equation. They omit the 1 MΩ grid-return branch, 2.2 µF coupling capacitor, 50 pF fixed shunt and 31.24 pF E88CC input capacitance present in the integrated MM interface. Consequently, these tolerance figures are historical resistive-only results and must not be used as tolerance verification for the current candidate load network.

The corrected nominal arrangements and complex 1 kHz cartridge-referred impedances are in `docs/G2_LL1941_COMPLETE_MM_INTERFACE_LOAD_RECONCILIATION_REV0_1.md`. A new deterministic tolerance analysis is required using those corrected networks and including winding DCR tolerance, relay contact resistance and layout parasitics when supported. No resistor grade or load selector is approved by either revision.

## Corrected complete-MM-interface resistor networks — 2026-12-02

The legacy E96 resistor arrangements above used 47 kΩ as the external resistor. The actual MM input candidate uses a 49.3 kΩ physical resistor with the 1 MΩ grid return behind 2.2 µF, giving approximately 47 kΩ effective termination at 1 kHz. Current complete-interface networks are:
- 1:16: 12.1 kΩ ∥ 49.3 kΩ (40 Ω label); 59 kΩ ∥ 49.3 kΩ (100 Ω label); 147 kΩ with 49.3 kΩ removed (500 Ω label).
- 1:32: 287 kΩ ∥ 49.3 kΩ (40 Ω label); 116 kΩ with 49.3 kΩ removed (100 Ω label); 1.24 MΩ with 49.3 kΩ removed (500 Ω label).

For the 1:16 / 100 Ω label, the resulting cartridge-referred impedance is 104.571 − j1.364 Ω at 1 kHz; the assumed worst-low DCR/temperature/resistor corner is 103.163 Ω real. This is a nominal ≥100 Ω loading candidate, not an exact 100 Ω load. See docs/G2_LL1941_COMPLETE_MM_INTERFACE_LOAD_RECONCILIATION_REV0_1.md and docs/G2_LL1941_COMPLETE_INTERFACE_LOAD_TOLERANCE_REV0_1.md for the full model and corner calculations. The historical resistor-only calculations above are not the complete preamplifier load model.
