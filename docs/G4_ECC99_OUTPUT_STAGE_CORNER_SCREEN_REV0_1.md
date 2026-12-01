# ECC99 RCA Output Stage — Deterministic B+, Bias and Resistor Corner Screen

**Revision:** 0.1  
**Date:** 2026-12-01  
**Status:** Deterministic sensitivity analysis; not a worst-case guarantee  
**Affected requirements:** PERF-002, PERF-005, PERF-007; G4 RCA output stage  
**Calculation:** analysis/rca/ecc99_output_stage_corner_screen.py

## 1. Objective

Quantify how the parallel-ECC99 RCA output stage responds to plausible B+, common cathode resistor, individual cathode ballast, output-load and grid-reference variations. The objective is to identify whether the nominal 2.8 kΩ / 22 Ω / +96.41 V operating point has sufficient THD, plate-dissipation and output-impedance margin before the bias-reference circuit and component ratings are released.

This is a deterministic corner screen using the project's third-party ECC99 Koren model. It is not a statistical Monte Carlo analysis, SPICE simulation or physical validation.

## 2. Screening assumptions

No approved component tolerance envelope or ECC99 production-spread distribution is present in the requirements baseline. The following are explicit **screening assumptions**, not approved specifications:

| Parameter | Baseline corner envelope | Tightened candidate |
|---|---:|---:|
| ECC99 B+ | 250 V ±5% | 250 V ±5% |
| Common cathode resistor | 2.8 kΩ ±5% | 2.8 kΩ ±1% |
| Individual cathode ballast | 22 Ω ±1% | 22 Ω ±1% |
| RCA load | 10 kΩ ±1% | 10 kΩ ±1% |
| Grid reference, independent-source case | 96.41 V ±1 V | 96.41 V ±0.5 V |
| Grid reference, divider case | Proportional to B+ (ideal divider ratio) | Not applicable |

Three corner sets are evaluated:
1. **Divider tracking:** 16 combinations; grid reference scales with B+.
2. **Fixed reference ±1 V:** 32 combinations; B+ varies independently of the grid reference.
3. **Tightened candidate:** 32 combinations; common cathode resistor ±1% and fixed reference ±0.5 V.

The bias-reference source impedance, ripple, noise and fault behavior are not modeled. No ECC99 tube/section spread, ageing or temperature coefficient is included.

## 3. Results

### 3.1 Output-stage THD and conservative total-system bound

The table gives the worst ECC99 output-stage THD in each corner set. The conservative total-system figure adds the nominal D-026 THD magnitude (0.002494% at 1 V and 0.012631% at 5 V) without crediting harmonic cancellation.

| Corner set | ECC99 THD at 1 V | D-026 + ECC99 bound | ECC99 THD at 5 V | D-026 + ECC99 bound |
|---|---:|---:|---:|---:|
| Divider tracking | 0.006681% | 0.009175% | 0.033561% | 0.046192% |
| Fixed reference ±1 V | **0.006914%** | **0.009408%** | **0.034710%** | **0.047341%** |
| Tightened candidate | 0.006713% | 0.009207% | 0.033700% | 0.046331% |
| Requirement limit | — | **0.010%** | — | **0.100%** |

The fixed-reference ±1 V set is the most demanding of the three for THD. Its conservative 1 V total-system bound is 0.009408%, leaving only 0.000592 percentage points (5.9% of the limit) before the 0.010% requirement. The 5 V bound retains substantially more margin.

The tightened candidate improves the conservative 1 V bound to 0.009207%, but still does not establish production compliance. Tube spread and D-026 tolerance corners remain unmodeled.

### 3.2 Plate dissipation and cathode-resistor power

Values are **average / peak instantaneous** power. Average plate dissipation is compared with the 3.5 W/section conservative working interpretation; instantaneous peak is shown separately.

| Corner set | Worst average plate dissipation per section | Peak at same corner | Margin to 3.5 W | Worst common-resistor average / peak |
|---|---:|---:|---:|---:|
| Divider tracking | **3.0985 W** | 3.1230 W | 0.4015 W | **4.1435 / 4.7106 W** |
| Fixed reference ±1 V | 3.0612 W | 3.0879 W | 0.4388 W | 3.8661 / 4.4142 W |
| Tightened candidate | 2.9337 W | 2.9600 W | 0.5663 W | 3.6823 / 4.2063 W |

The divider-tracking corner produces the highest average plate dissipation and common-resistor power. The tightened candidate improves average plate-dissipation margin by approximately 0.165 W and reduces common-resistor average power by approximately 0.46 W relative to that baseline corner envelope.

A **10 W resistor rating class** remains the minimum candidate starting point for the common 2.8 kΩ cathode resistor. Actual chassis temperature, mounting, ventilation and manufacturer derating still require review.

### 3.3 Bias, current and output impedance

Across the baseline divider and fixed-reference corner sets:
- Quiescent current range: approximately 16.16–19.71 mA per triode section.
- Maximum instantaneous current: approximately 21.40 mA per section.
- At 5 V RCA output, the overall modeled grid-to-cathode envelope remains negative: approximately −5.071 to −2.777 V. The model therefore predicts no positive-grid interval.
- Small-signal output impedance range: approximately 57.43–61.13 Ω, below the 150 Ω connector limit.

The tightened candidate reduces the quiescent-current range to approximately 17.50–18.20 mA/section and output impedance to approximately 58.48–60.13 Ω.

### 3.4 Limiting-corner verification

The 512-point corner sweep's worst-THD and worst-average-plate corners were repeated at 1024 phase samples. The limiting THD and average-power results remained consistent to the displayed precision. This is a numerical sampling check, not an independent model validation.

## 4. Engineering interpretation

1. The nominal 2.8 kΩ cathode resistor is retained as the preferred working value for now. It places the quiescent current close to JJ's typical 18 mA/section point and avoids the higher plate dissipation of lower cathode resistance.
2. The 1 V THD budget is tight under the assumed tolerance envelope. The model does not support declaring PERF-002 robustly satisfied across production tubes.
3. A tighter 1% common cathode resistor and ±0.5 V grid-reference accuracy are useful candidate targets. They improve plate-dissipation and THD margins, but are not approved requirements.
4. The bias-reference architecture is still unresolved. A divider tracking B+ and an independent fixed reference produce different worst corners; the actual circuit must be modeled before choosing either.
5. The 10 W common cathode resistor remains necessary as a starting rating class; a lower rating would have inadequate thermal margin under the screened envelope.

## 5. Source and model limitations

- ECC99 Koren model parameters are third-party and not JJ-endorsed.
- JJ ECC99 datasheet copies accessible during this work disagree on Wa (3.5 W versus 5 W without a clear per-section qualifier). Use 3.5 W/section as the conservative working interpretation until the exact current manufacturer revision is confirmed.
- The corner screen varies B+, common cathode resistor, ballast, load and bias reference only. It does not vary ECC99 mu, gm, rp, section matching, tube ageing, temperature or heater conditions.
- D-026 is held at its nominal nonlinear model; its own resistor/tube corners are not included in the conservative THD sum.
- Grid-reference source impedance/noise and single-fault behavior are not included.
- No physical resistor temperature calculation, SPICE simulation, physical measurement or safety review is performed.

## 6. Next engineering stage

Design and analyze the actual +96.41 V ECC99 grid-reference network, including output impedance, ripple/noise, startup/shutdown behavior and single-fault behavior. Then combine its tolerance with the D-026 resistor/tube corner screen. Do not close G4 or claim production THD compliance before tube-spread evidence and physical measurements exist.

No requirements or approved decisions are changed.
