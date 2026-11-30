# G1 ECC88 Differential-Pair Tail-Source Requirement Calculation

**Created:** 2026-11-30T09:18:00+02:00  
**Revision:** 0.1  
**Status:** Preliminary analytical calculation; tail-source circuit and active XLR architecture not approved  
**Gate:** G1 OPEN  
**Requirements:** SYS-002, OUT-002, OUT-006, OUT-007, OUT-009, PERF-007, PSU-001/002, SAFE-001–004  
**Parent analysis:** `docs/G1_ACTIVE_ECC88_DIFFERENTIAL_PROPOSED_OPERATING_POINT_REV0_1.md`  
**Primary device source:** JJ Electronic, E88CC datasheet, https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf

## 1. Objective

Replace the ideal tail-current boundary condition in the active ECC88 XLR candidate with quantified requirements for a realizable tail element. This note calculates the DC set point, the inadequacy of a simple cathode-tail resistor for high common-mode rejection, and a first-order output-impedance target for a current source.

This is not a selected circuit, component, rail architecture or approval.

## 2. Confirmed inputs and assumptions

The parent candidate uses, per channel:

- Candidate B+ = 180 V (unapproved assumption).
- Two ECC88 sections in a long-tailed differential pair.
- Both grids nominally at 0 V DC.
- Plate loads: 10.0 kΩ each.
- Koren-model symmetrical operating point: 8.1136 mA per triode.
- Shared cathode node: 1.9708 V.
- Ideal tail current: 16.227 mA.

JJ's E88CC datasheet gives a typical transconductance of 12.5 mA/V at its stated 90 V, −1.3 V, 15 mA operating point. The actual candidate model local gm is 10.001 mA/V at the proposed 8.114 mA operating point. Both are retained below to show the sensitivity; neither is a guaranteed production value.

## 3. DC tail-element arithmetic

For a resistor from the common cathode node to signal reference:

\[
R_{tail,DC}=\frac{V_k}{I_{tail}}
=\frac{1.9708}{0.016227}
=121.5\;\Omega
\]

Its nominal dissipation is:

\[
P_R=V_k I_{tail}=1.9708(0.016227)=31.96\;\text{mW}
\]

This resistor can reproduce the nominal DC current at one operating point, but it is not a high-impedance current source. Its current changes with cathode-node voltage, tube parameters, grid common-mode voltage and temperature. A practical resistor rating cannot be selected from the 31.96 mW nominal value alone; fault and transient stress plus derating remain to be assessed.

## 4. First-order common-mode rejection screen

For a symmetrical long-tailed pair with high-impedance plate loads and a finite tail impedance, a useful first-order estimate is:

\[
CMRR_{lin}\approx 2g_m Z_{tail}
\]

This approximation excludes plate-load mismatch, tube mismatch, finite and unequal plate resistances, wiring capacitance, grid-source impedance mismatch and frequency-dependent parasitics. It is a sizing screen, not a predicted complete-circuit CMRR.

Using the JJ typical-point gm of 12.5 mS:

| Tail impedance | Approximate CMRR ratio | Approximate CMRR |
|---:|---:|---:|
| 121.5 Ω | 3.04 | 9.65 dB |
| 4.00 kΩ | 100 | 40 dB |
| 40.0 kΩ | 1,000 | 60 dB |
| 400 kΩ | 10,000 | 80 dB |

Using the candidate model local gm of 10.001 mS, the corresponding impedance requirements are:

| Approximate CMRR target | Required tail impedance |
|---:|---:|
| 40 dB | 5.13 kΩ |
| 60 dB | 50.0 kΩ |
| 80 dB | 500 kΩ |

The simple 121.5 Ω resistor is therefore inadequate if the design is to pursue high CMRR. The result is not a claim that the complete XLR stage achieves any listed CMRR value.

## 5. Tail-current-source electrical requirements

A realizable source should meet the following preliminary design envelope before a topology is selected:

| Parameter | Preliminary requirement / result |
|---|---:|
| Nominal sink current | 16.227 mA per channel |
| Nominal common-cathode voltage | 1.971 V |
| Nominal DC dissipation at tail element | 31.96 mW |
| Minimum small-signal output resistance for 60 dB first-order screen | 50.0 kΩ using candidate local gm |
| More conservative design target for investigation | ≥0.5 MΩ over 20 Hz–20 kHz |
| Available nominal voltage compliance to ground | Only about 1.97 V |
| Candidate supply context | 180 V B+; actual PSU topology is unknown and separate |

The ≥0.5 MΩ figure is an investigation target, not an approved requirement. It is approximately the 80 dB first-order impedance requirement using the candidate local gm. Actual CMRR must be calculated from the complete differential circuit and tube/resistor tolerances.

The low available compliance is important: a simple high-voltage depletion device cannot be assumed suitable merely because its drain rating exceeds B+. The selected current-source topology must be characterized at approximately 16.2 mA with only about 2 V nominal voltage across its current-controlling element, including startup, minimum-node-voltage and fault conditions.

## 6. Topology options — not selected

1. **Cathode resistor:** simplest and lowest component count; fails the high tail-impedance screen and is sensitive to operating-point variation.
2. **Semiconductor constant-current sink:** potentially high output resistance and compact implementation; needs a suitable low-compliance device, defined bias/startup behavior, thermal analysis and single-fault analysis. Auxiliary semiconductors are not prohibited by the tube-only audio-output-stage requirement, but the complete audio output signal path remains tube-based.
3. **Tube-based current source:** preserves an all-tube bias implementation but adds tube sections, heater load, B+ demand, startup complexity and another operating point requiring full dissipation/H-K checks.
4. **Negative-rail resistor or active source:** may provide greater compliance and bias flexibility, but requires a negative supply and its own transformer/rectifier/filter, startup and fault analysis. No negative rail is currently defined.

No option is selected by this comparison.

## 7. Safety, reliability and fault considerations

- The tail node is near signal reference in the nominal candidate, but the surrounding differential pair and output circuit operate from hazardous B+. Do not infer that the assembly is safe to touch or service.
- A failed-open tail element can extinguish pair current and drive both plates toward B+, potentially overstressing direct-coupled follower grids or downstream sections.
- A failed-short tail element can pull the common cathodes toward reference and produce excessive current; upstream plate resistors and device dissipation must be checked for this fault.
- Bias-source startup and shutdown must not create transient overcurrent or exceed grid/cathode/heater-cathode limits.
- A semiconductor current sink must be checked for voltage/current safe operating area, dissipation, temperature, gate/base failure modes and transient rating.
- Protective earth must remain bonded. Any live testing and high-voltage servicing require competent personnel, suitable rated equipment, safe discharge and voltage verification.

## 8. Calculation conclusion and next work

The ideal 16.227 mA sink can be replaced at the DC arithmetic level by a 121.5 Ω resistor, but that resistor provides only about 7.7 dB first-order CMRR using the candidate model gm (about 9.65 dB using JJ's 12.5 mS typical gm) in the simplified estimate. A current source with at least approximately 50 kΩ small-signal output resistance is indicated for a 60 dB first-order screen using the candidate model gm; approximately 0.5 MΩ is a reasonable investigation target for an 80 dB screen.

The next calculation must compare actual low-compliance CCS implementations and calculate their bias network, output resistance versus frequency, compliance, dissipation, startup and single-fault behavior. It must then be inserted into the complete differential-pair circuit and the operating point re-solved across tube and resistor tolerances.

## 9. Verification status

**Performed:** analytical DC resistor arithmetic and first-order tail-impedance/CMRR sizing.

**Not performed:** full circuit solution with a physical CCS, tube-variation sweep, curve digitization, SPICE simulation, nonlinear transient/THD, physical measurement, safety review, component selection or architecture approval.

G1 remains OPEN.


## Operating-point correction — 2026-11-30T09:46:00+02:00

The ECC88 common-cathode voltage was recalculated with the Koren equation evaluated at plate-to-cathode voltage. The corrected candidate node is 1.9708 V at 16.2272 mA total tail current. Any earlier 2.0284 V references in this note are superseded. These tail-device calculations remain preliminary model-based screens and do not approve a topology or PSU rail.
