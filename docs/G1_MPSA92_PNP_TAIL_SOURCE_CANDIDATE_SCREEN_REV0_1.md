# G1 Active ECC88 Tail Source — MPSA92 PNP Candidate Screen

**Created:** 2026-11-30  
**Revision:** 0.1  
**Status:** Preliminary analytical candidate; not selected or approved  
**Gate:** G1 OPEN  
**Requirements:** SYS-002, OUT-002, OUT-006, OUT-007, OUT-009, PERF-007, PSU-001/002, SAFE-001–004  
**Parent notes:** `docs/G1_ACTIVE_ECC88_DIFFERENTIAL_PROPOSED_OPERATING_POINT_REV0_1.md`; `docs/G1_ECC88_DIFFERENTIAL_TAIL_SOURCE_REQUIREMENTS_REV0_1.md`  
**Primary transistor source:** onsemi, *MPSA92, MPSA93*, manufacturer datasheet, https://www.onsemi.com/download/data-sheet/pdf/mpsa92-d.pdf  
**Tube source:** JJ Electronic, *E88CC* datasheet, https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf

## 1. Objective

Screen a physically realizable high-side PNP tail-current source for the candidate ECC88 long-tailed pair. The objective is to replace the ideal 16.227 mA current sink with a concrete bias concept and quantify its DC current, auxiliary supply demand, device stress and limitations.

This is a candidate calculation only. It does not approve a +12 V auxiliary rail, a transistor implementation, the 180 V XLR-stage rail or the active XLR architecture.

## 2. Inputs and assumptions

From the parent ECC88 operating-point calculation, per channel:

- Required nominal tail current: 16.227 mA.
- Common-cathode node: 2.0284 V.
- Candidate main B+: 180 V (unapproved).
- Nominal differential-pair grid DC reference: 0 V.

Candidate bias circuit assumptions:

- PNP high-side device: onsemi MPSA92.
- Auxiliary rail: +12.0 V relative to the circuit's defined low-voltage reference (not presently established in the PSU architecture).
- Base reference: ideal 4.30 V clamp/reference for first-order arithmetic; no reference component selected.
- Assumed nominal base-emitter voltage magnitude: 0.70 V. This is an engineering assumption, not a guaranteed MPSA92 datasheet value at this operating point.
- Emitter resistor: 412 Ω, 1% assumed.
- Reference feed resistor: 1.50 kΩ, 1% assumed.
- Candidate current-gain bracket for sensitivity: β = 25 to 40. The onsemi datasheet specifies minimum hFE = 40 at 10 mA and 25 at 30 mA, both at VCE = 10 V. It does not specify a minimum at 16.2 mA; using β = 25 at the intended current is a conservative screening assumption, not a guaranteed limit.

## 3. Candidate topology

Per channel:

- MPSA92 emitter fed from +12 V through 412 Ω.
- MPSA92 base held at nominal +4.30 V by a reference clamp.
- The reference node is fed from +12 V through 1.50 kΩ.
- MPSA92 collector connects to the ECC88 common-cathode tail node.

The nominal emitter voltage is:

\[
V_E=V_B+|V_{BE}|=4.30+0.70=5.00\;V
\]

The emitter-resistor current is:

\[
I_E=\frac{12.0-5.00}{412}=16.990\;mA
\]

The collector current is:

\[
I_C=I_E\frac{\beta}{\beta+1}
\]

| Assumed β | Emitter current | Base current | Collector/tail current |
|---:|---:|---:|---:|
| 25 | 16.990 mA | 0.653 mA | 16.337 mA |
| 40 | 16.990 mA | 0.414 mA | 16.576 mA |

The calculated collector current is +0.11 to +0.35 mA above the 16.227 mA target over this assumed β bracket (+0.7% to +2.2%). This apparent agreement is not a production tolerance result because β at 16.2 mA and the actual VBE are not guaranteed by the cited datasheet.

The emitter resistor that would produce exactly 16.227 mA collector current at β = 25 and the assumed 0.70 V VBE is:

\[
R_E=\frac{12.0-4.30-0.70}{16.227\,mA(26/25)}
=414.8\;\Omega
\]

The 412 Ω value is a convenient nearby candidate, not an optimized or selected value.

## 4. Reference bias and auxiliary-rail demand

Reference-feed current:

\[
I_{REF,feed}=\frac{12.0-4.30}{1.50\,k\Omega}=5.133\;mA
\]

The PNP base current also flows into the reference node, so the reference clamp current is approximately:

- β = 25: 5.787 mA.
- β = 40: 5.548 mA.

At β = 25:

- 1.50 kΩ feed-resistor dissipation: (7.70 V)^2 / 1.50 kΩ = 39.5 mW.
- 4.30 V reference dissipation: approximately 24.9 mW.
- 412 Ω emitter-resistor dissipation: approximately 119 mW.
- +12 V supply current per channel: approximately 22.12 mA (emitter current plus reference-feed current).
- +12 V supply power per channel: approximately 265 mW.
- Stereo supply demand for two identical sources: approximately 44.2 mA / 0.531 W.

The reference clamp must be specified at its actual operating current, tolerance, dynamic impedance, temperature coefficient, noise and startup behavior. The ideal 4.30 V assumption is not a component specification.

## 5. Nominal transistor stress and compliance

At β = 25, using the nominal candidate voltages:

- Emitter: 5.00 V.
- Collector/tail node: 2.0284 V.
- Emitter-to-collector voltage magnitude: 2.972 V.
- Collector current: 16.337 mA.
- Transistor dissipation: approximately 48.5 mW.

The onsemi MPSA92 datasheet specifies 300 V collector-emitter and collector-base breakdown ratings, 500 mA maximum continuous collector current, 625 mW total dissipation at TA = 25 °C, and 5 V emitter-base breakdown. The nominal candidate point is comfortably below the headline current, voltage and dissipation ratings. These are absolute-maximum ratings, not design operating targets; package thermal derating, fault voltage, transient stress and lifetime still require review.

The MPSA92 is a high-voltage PNP device, which is preferable to a low-voltage BC556/BC557 candidate if a tube fault can drive the tail node toward the main B+ rail. However, the actual maximum no-load B+, transient voltage and fault topology are not yet established. No claim of fault withstand or safety compliance is made.

Nominal collector-emitter compliance is about 2.97 V. The device will lose current regulation as the tail node approaches the emitter voltage; the actual minimum compliance and saturation behavior must be checked in a validated model and then on a safely constructed test fixture by competent personnel.

## 6. Current-setting sensitivity

The current depends on the small difference:

\[
V_{RE}=V_{AUX}-V_{REF}-|V_{BE}|
\]

The nominal resistor drop is 7.00 V, which is better than the 1.00 V headroom of a +6 V version, but it does not eliminate reference and VBE sensitivity.

Illustrative sensitivity only, holding the 412 Ω resistor exact:

| Case | Auxiliary rail | Reference | Assumed VBE | Emitter current |
|---|---:|---:|---:|---:|
| Low-current corner | 11.76 V (−2%) | 4.343 V (+1%) | 0.90 V | 15.82 mA |
| Nominal | 12.00 V | 4.300 V | 0.70 V | 16.99 mA |
| High-current corner | 12.24 V (+2%) | 4.257 V (−1%) | 0.60 V | 17.92 mA |

These are arithmetic corners using explicitly assumed VBE values, not manufacturer-guaranteed limits or a statistical tolerance analysis. The resulting emitter-current span is approximately 13.3% peak-to-peak around the nominal value, before β error, resistor tolerance, temperature, reference dynamic impedance and startup effects. The simple zener/reference-plus-resistor implementation therefore does not yet demonstrate sufficiently controlled tail current.

## 7. Output resistance and CMRR limitation

The preceding tail-source requirements note derived approximately 51.3 kΩ minimum small-signal tail impedance for a simplified 60 dB CMRR screen using the candidate ECC88 local gm. An investigation target of approximately 0.5 MΩ was identified for an 80 dB first-order screen.

The onsemi MPSA92 datasheet does not provide a guaranteed Early voltage or minimum small-signal output resistance at this operating point. Therefore:

- No numerical tail-source output resistance can be claimed from the datasheet.
- No 60 dB or 80 dB CMRR result can be claimed for this circuit.
- The single-transistor source must not be accepted as satisfying the tail-impedance target without a validated model and measurement.

For scale only, the simple BJT approximation \(r_o\approx V_A/I_C\) would require an effective Early voltage of approximately 0.83 kV to obtain 51.3 kΩ at 16.2 mA, and approximately 8.3 kV to obtain 0.513 MΩ. The actual MPSA92 Early voltage is not specified here; these figures demonstrate why a single transistor's output resistance cannot be presumed adequate.

**Engineering conclusion:** this circuit is a plausible current-setting/bias starting point, but it is not demonstrated to be a sufficiently high-output-impedance tail source. A Wilson/cascode or other regulated source must be investigated, with the low compliance and startup/fault behavior explicitly solved.

## 8. Safety, reliability and fault analysis still required

- The +12 V rail and its reference must have defined isolation, grounding, startup and shutdown behavior. The PSU architecture remains unknown and separate.
- A reference short, reference open, emitter-resistor open/short, transistor C-E short/open and auxiliary-rail overvoltage must be analyzed.
- A tail-source failure can force the differential pair away from its intended bias and may drive direct-coupled follower grids toward hazardous voltages through the plate-load network.
- The MPSA92's 300 V rating does not replace checking the actual highest B+ and transient/fault voltage, including derating and applicable construction standards.
- No live probing or construction is implied. High-voltage work requires a competent person, suitably rated equipment, safe discharge and voltage verification. Protective earth must never be disconnected to cure hum.

## 9. Next calculation

1. Compare a PNP Wilson current source and a PNP cascode/current-regulator arrangement against this single-transistor baseline.
2. Calculate minimum compliance at the 2.028 V nominal tail node and at worst-case common-mode movement.
3. Establish a defensible output-resistance estimate from manufacturer output curves or a validated transistor model; do not infer it from hFE.
4. Calculate reference startup, base-current margins, temperature sensitivity and all single faults.
5. Re-solve the complete ECC88 differential pair with the selected candidate, then run tube and resistor tolerance analysis.
6. Only after the circuit and model provenance are complete, prepare a reproducible LTspice test with netlist, models, simulator version, directives, logs and raw data.

## 10. Verification status

**Performed:** hand/analytical DC current, base-current, resistor-dissipation, transistor-dissipation, auxiliary-rail and illustrative sensitivity calculations.

**Not performed:** SPICE simulation, transistor output-resistance characterization, curve digitization, statistical Monte Carlo, physical measurement, hardware work, safety review, component selection, PSU architecture selection, topology approval or G1 closure.

G1 remains OPEN.
