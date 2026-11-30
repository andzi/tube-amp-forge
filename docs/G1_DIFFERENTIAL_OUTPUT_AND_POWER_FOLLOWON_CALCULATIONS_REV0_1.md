# G1 Differential Output and Power-Envelope Follow-on Calculations

**Revision:** 0.1  
**Recorded:** 2026-11-30T08:57:00+02:00 (Europe/Vilnius; session timestamp)  
**Status:** Preliminary analytical calculations; no circuit or PSU architecture approved  
**Gate:** G1 OPEN  
**Authority:** Approved requirements baseline; existing candidate circuits and manufacturer data  
**Evidence class:** First-order analytical calculations. No SPICE simulation, physical measurement, transformer characterization, or safety review is claimed.

## 1. Objective and scope

Continue the quantitative review using only values already present in the repository. This note closes additional arithmetic around the active ECC88 XLR candidate and reconciles the known B+ and heater envelopes. It does not invent the missing tone-network schematic, tube operating points, transformer winding data, or PSU topology.

Affected requirements: OUT-002, OUT-006, OUT-009, PERF-001, PERF-005, PERF-007, PSU-001/002, SAFE-001 through SAFE-004.

## 2. Active ECC88 differential candidate: 5 V RMS into 10 kΩ

### 2.1 Required leg swing and load current

For a symmetrical true-balanced output, the approved 5 V RMS differential test level means:

- Pin 2: +2.5 V RMS relative to the differential midpoint.
- Pin 3: −2.5 V RMS relative to the differential midpoint.
- Differential voltage: 5.0 V RMS between pins 2 and 3.

For a 10 kΩ resistor connected between pins 2 and 3, odd-mode half-circuit analysis gives 5 kΩ per leg to the virtual symmetry plane:

\[
I_{leg,rms}=\frac{2.5}{5,000}=0.500\;mA
\]

\[
I_{leg,pk}=0.500\sqrt{2}=0.707\;mA
\]

\[
V_{leg,pk}=2.5\sqrt{2}=3.536\;V
\]

Total differential load power is:

\[
P_L=\frac{(5.0)^2}{10,000}=2.50\;mW
\]

**Correction to prior document:** the earlier revision 0.1 text stated 0.625 mW. That arithmetic was incorrect; 5 V RMS across 10 kΩ is 2.50 mW. The leg-current and leg-voltage calculations remain correct.

### 2.2 Allowance for the 80 Ω per-leg small-signal estimate

The existing first-order E88CC cathode-follower estimate is 80 Ω per leg, or 160 Ω differential. Treating this as a purely resistive series source impedance, the differential load divider is:

\[
A_L=\frac{10,000}{10,000+160}=0.98425
\]

\[
20\log_{10}(A_L)=-0.138\;dB
\]

To deliver 5.000 V RMS at the connector under this simplified model, the unloaded differential source would need:

\[
V_{source,diff}=\frac{5.000}{0.98425}=5.080\;V_{RMS}
\]

or 2.540 V RMS per leg. This corresponds to 3.592 V peak per leg.

This is only a linear small-signal loading correction. The 80 Ω value is based on typical transconductance (1/gm) and is not a validated large-signal output impedance. Coupling capacitors, protection resistors, relay contacts, tube operating current, cable capacitance, and frequency dependence are excluded.

### 2.3 Output-impedance requirement remains unresolved

Two interpretations of PERF-007 remain possible:

- **Differential interpretation:** 160 Ω estimated open-loop is 10 Ω above the 150 Ω limit. A scalar feedback screen gives T ≥ 0.0667.
- **Per-leg interpretation:** 80 Ω estimated per leg is below 150 Ω, but the complete output network may increase it.

The approved requirement is ≤150 Ω from 20 Hz to 20 kHz. Neither interpretation is approved for XLR by this calculation. A balanced impedance measurement definition and common-mode behavior must be written before compliance can be claimed.

## 3. Conditional B+ power-envelope arithmetic

The existing integrated candidate schedule lists three distinct voltage domains:

| Candidate domain | Current range | DC load power |
|---|---:|---:|
| 250 V | 59.772–59.872 mA | 14.943–14.968 W |
| 180 V | 48.028 mA | 8.645 W |
| 270 V CT | 20–52 mA | 5.40–14.04 W |
| **Sum of rail powers** | Not a single-rail current | **28.988–37.653 W** |

The correct aggregate is \(P_{DC}=\sum V_i I_i\). The current values must not be added and multiplied by one nominal rail voltage because these are different voltage domains.

The above is conditional tube-load DC power only. It excludes:
- rectifier and transformer losses;
- dropping/filter resistor dissipation;
- regulator losses and optional 0D3/VR150 branch;
- startup charging and no-load/high-mains conditions;
- any still-unallocated loads or revised operating points.

Consequently, 28.99–37.65 W is not a transformer VA rating and cannot be converted directly into secondary RMS current.

## 4. Heater nominal VA reconciliation

The current tube complement estimate is:

| Candidate rectifier | Audio tubes + two 6E5 heaters | Rectifier heater | Nominal combined heater VA |
|---|---:|---:|---:|
| EZ81 | 32.76 VA | 6.30 VA (6.3 V, 1.0 A) | 39.06 VA |
| GZ34S | 32.76 VA | 9.50 VA (5.0 V, 1.9 A) | 42.26 VA |

These figures are nominal resistive heater nameplate VA sums. They are not transformer winding ratings. AC winding RMS current, winding regulation, DC heater rectification losses (if used), cold-start current, thermal rise, and design margin remain to be calculated from the final winding partition and supply method.

The 6E5 pair alone requires 0.60 A at 6.3 V = 3.78 VA. This known load must not be omitted from either heater architecture.

## 5. Why transformer sizing remains intentionally blocked

The repository explicitly leaves the PSU architecture unknown. The labels 250 V, 180 V and 270 V CT do not define whether the candidate rails are generated by:
- separate transformer secondaries;
- one rectified HV bus with RC/LC dropping branches;
- a regulated or stacked arrangement;
- or another topology.

Each option produces different transformer RMS currents, rectifier peak currents, PIV, effective series resistance, reservoir-capacitor stress, ripple, startup and fault behavior. Selecting a secondary voltage, VA, reservoir capacitor, choke, or rectifier operating point before choosing the topology would fabricate design inputs.

The G5 rectifier comparison lists JJ EZ81 and GZ34S datasheet operating examples. Those examples are conditional on their stated secondary voltage, reservoir capacitance and effective series resistance. The current 127.8–159.9 mA tube-load envelope is not sufficient by itself to select either rectifier.

## 6. Tone network and line-stage: no false closure

The exact project-owned restricted-range tone-network schematic and R/C/potentiometer values are still absent. The following are known but insufficient for a complete loaded transfer function:

- E88CC buffer output resistance estimate: approximately 89.7 Ω at its candidate point.
- ECC83S line-stage input model: 1 MΩ in parallel with estimated 35.9 pF.
- Resulting input impedance magnitude at 50 kHz: approximately 88.32 kΩ.
- Candidate tone network: approximately 6 dB flat insertion loss, 100 Hz bass and 10 kHz treble transition regions as proposals.

The 88.32 kΩ load at 50 kHz does not alone determine response error. The tone network's frequency-dependent Thevenin output impedance is required, and it depends on its actual component and control values. Therefore no exact 10 Hz–50 kHz transfer, control-extreme response, or matched DIRECT-pad response can be calculated yet.

The existing ECC83S stage also has a narrow first-order grid-to-cathode margin in the 2.1 V RMS LINE / maximum-volume / maximum-boost / 50 kΩ stress case. The estimated 155 mV residual negative-bias margin is a warning requiring nonlinear transient analysis, not a THD or clipping result.

## 7. Required next calculations and verification

1. Obtain or synthesize an explicit project-owned tone-network circuit, with exact component values and both potentiometer track models. Keep all values marked as proposals until reviewed.
2. Calculate the complete complex two-port transfer for the 89.7 Ω source and 1 MΩ || 35.9 pF load, including the DIRECT reference pad and control extremes.
3. Build the complete ECC83S nonlinear transient circuit and validate the tube model's grid-current behavior before interpreting maximum-boost headroom.
4. Complete the active ECC88 differential schematic and per-triode operating points; then calculate leg swing, dissipation, H-K voltage, balance, CMRR, output impedance and feedback/no-feedback alternatives.
5. Obtain the complete LL1970 feedback application circuit and manufacturer clarification of the 30 Hz/50 Hz saturation statement; model winding parasitics and loop stability.
6. Obtain explicit user resolution of XLR output-impedance convention and whether 10 kΩ is the minimum normal operating load.
7. Only after PSU topology and winding partition are chosen, calculate secondary RMS currents/VA, rectifier PIV/peak current, first-capacitance, ESR, ripple, startup, no-load/high-mains and loaded/low-mains conditions.
8. Complete heater winding voltage/current/regulation and heater-to-cathode transient/fault checks.

## 8. Safety and evidence limits

B+ and mains remain potentially lethal. No live probing, construction or servicing is authorized by this calculation. Work on energized equipment requires competent personnel, suitable rated equipment, an approved discharge procedure and voltage verification. Bleeders do not prove capacitors are discharged. Protective earth must remain bonded. Product creepage/clearance must be derived from the applicable standard and actual design conditions with qualified review.

No LTspice simulation, physical measurement, transformer selection, qualified safety review or gate approval is claimed.

## 9. Sources

- JJ Electronic E88CC datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf
- JJ Electronic EZ81 datasheet: https://www.jj-electronic.com/images/stories/product/rectifying_tubes/pdf/ez81.pdf
- JJ Electronic GZ34S datasheet: https://www.jj-electronic.com/images/stories/product/rectifying_tubes/pdf/gz34s.pdf
- Lundahl LL1970 datasheet, revision R240315 PL: https://www.lundahltransformers.com/wp-content/uploads/datasheets/1970.pdf
- Project-controlled calculations: `docs/G1_CIRCUIT_CALCULATIONS_REV0_1.md`, `docs/G1_XLR_DIFFERENTIAL_DRIVER_CALCULATIONS_REV0_1.md`, `docs/G1_INTEGRATED_LINE_STAGE_AND_POWER_RECONCILIATION.md`, `docs/G5_B_PLUS_RECTIFIER_COMPARISON.md`, and `docs/G5_HEATER_SUPPLY_ANALYSIS.md`.
