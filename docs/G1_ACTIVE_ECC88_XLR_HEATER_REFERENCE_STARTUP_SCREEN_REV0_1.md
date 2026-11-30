# G1 Active ECC88 XLR — Heater Reference and Startup H-K Voltage Screen

**Created:** 2026-11-30T10:12:04+02:00  
**Revision:** 0.1  
**Status:** Preliminary analytical constraint calculation; heater winding and reference circuit not selected  
**Gate:** G1 OPEN  
**Requirements:** PSU-002, SAFE-002, SAFE-003, EMC-001, OUT-002  
**Parent:** `docs/G1_ACTIVE_ECC88_DIFFERENTIAL_PROPOSED_OPERATING_POINT_REV0_1.md`  
**Primary source:** JJ Electronic, E88CC datasheet, page 1, official PDF linked below

## 1. Objective

Revisit the candidate active-ECC88 XLR heater-reference calculation with two conditions omitted from the earlier static optimization:

1. The heater is an AC waveform, so its instantaneous voltage moves about its DC elevation.
2. During startup, the heater may be energized while the cathodes are still near 0 V.

The purpose is to establish a preliminary feasible reference interval and a conservative reference target for the proposed 180 V active differential candidate. This is not a heater-supply design, winding specification, or safety approval.

## 2. Confirmed source data and candidate assumptions

### JJ manufacturer data

The current JJ E88CC datasheet specifies:

- Heater: 6.3 V, 300 mA per tube.
- Heater-to-cathode limit for cathode positive relative to heater: 120 V.
- Heater-to-cathode limit for heater positive relative to cathode: 60 V.

Source: JJ Electronic, *E88CC R.F. double triode*, page 1, [official datasheet PDF](https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf).

The datasheet's two-page document does not state whether these H-K limits are specified as DC, RMS AC or peak AC. For this preliminary screen, the instantaneous peak H-K voltage is conservatively compared against the stated magnitudes. The interpretation must be confirmed against fuller manufacturer documentation before design release.

### Candidate operating values — unapproved

From the existing Koren-model candidate analysis:

- Differential-pair common cathode: approximately 1.9708 V DC.
- Follower cathode quiescent voltage: approximately 100.1612 V DC.
- Follower cathode range at 5 V RMS differential output: approximately 96.6274 V to 103.6979 V.
- Candidate heater complement: four E88CC tubes for stereo active XLR (two tubes per channel: one differential pair and two follower sections).

The 180 V rail, topology, operating points and tube complement remain proposals. The Koren model has not been validated against digitized JJ curves.

## 3. AC heater waveform

Assume a 6.3 V RMS heater winding with its electrical midpoint referenced to a DC elevation (V_H). A physical center tap or symmetrical artificial center reference is required for this calculation.

The heater ends are each 3.15 V RMS relative to the midpoint. The peak excursion of either end relative to the midpoint is:

[
V_{H,pk}=rac{6.3}{2}sqrt{2}=4.455;V
]

Therefore the instantaneous heater potential lies in:

[
V_H-4.455;V leq v_h(t) leq V_H+4.455;V
]

This assumes a balanced heater waveform and negligible midpoint movement from unequal heater wiring, leakage or reference-network loading.

## 4. H-K constraints including startup

Use the conservative instantaneous limits:

[
V_k-v_h(t)leq120;V
]

[
v_h(t)-V_kleq60;V
]

### 4.1 Cathode-positive limit

The highest candidate follower cathode voltage is 103.6979 V. The worst heater polarity for this condition is the negative heater peak:

[
103.6979-(V_H-4.455)leq120
]

Rearranging:

[
V_Hgeq -11.8471;V
]

### 4.2 Heater-positive limit during startup

Assume the heater can be at full voltage before the cathode rises, so (V_k=0;V) is used as the startup boundary. The worst condition is the positive heater peak:

[
(V_H+4.455)-0leq60
]

Therefore:

[
V_Hleq55.545;V
]

### 4.3 Feasible common-reference interval

Combining the two constraints:

[
oxed{-11.85;Vleq V_Hleq55.55;V}
]

This interval is a mathematical result for the stated candidate cathode range and startup boundary. It does not include heater-reference ripple, winding imbalance, mains variation, cathode overshoot, reference startup dynamics, tube spread or fault conditions.

## 5. Maximin reference target

To maximize the smaller of the two limiting-voltage margins, set the lower- and upper-bound margins equal:

[
V_H-(-11.8471)=55.545-V_H
]

[
oxed{V_H=21.84895;V}
]

At this reference:

- Worst cathode-positive H-K stress at the 103.6979 V follower cathode and negative heater peak:

[
103.6979-(21.84895-4.455)=86.30395;V
]

Margin to 120 V:

[
120-86.30395=33.69605;V
]

- Worst heater-positive H-K stress at startup, with cathode at 0 V and positive heater peak:

[
21.84895+4.455=26.30395;V
]

Margin to 60 V:

[
60-26.30395=33.69605;V
]

<text>For a nominal 6.3 V RMS balanced AC heater, the analytical maximin reference is therefore approximately +21.85 V DC, with approximately 33.70 V of nominal margin to each polarity limit under the stated assumptions.</text>

This refines and supersedes the earlier static-only +21.07 V estimate in Section 9 of the parent operating-point note. The earlier calculation did not include the AC waveform or the startup boundary.

## 6. Heater load and partition implication

For four E88CC tubes:

[
I_H=4(0.300)=1.200;A
]

[
S_H=6.3(1.200)=7.56;VA
]

A dedicated 6.3 V nominal heater domain for the four candidate XLR E88CC tubes, with a DC-elevated balanced midpoint near +21.85 V, is a candidate partition for further study. This does **not** size the transformer winding: voltage regulation, cold-start current, copper temperature, mains range, winding insulation, heater waveform distortion and required margin remain to be calculated.

The reference must not automatically be shared with other E88CC stages, ECC83S, ECC99, 6E5 or the EZ81. Their cathode potentials, H-K limits and fault conditions must be checked before combining heater domains.

## 7. Startup, fault and reliability items still open

The simple startup boundary (V_k=0;V) is conservative for heater-positive stress only if the heater reference itself is already at its intended value. The following remain unmodelled:

- Heater-reference rail ramp, overshoot, ripple and loss of reference.
- B+ ramp and cathode-voltage trajectories, including cold-tube behavior.
- One open or shorted artificial-center resistor, if an artificial midpoint is used.
- Heater-to-cathode leakage or insulation failure.
- Winding-to-core and winding-to-other-secondary insulation under the elevated common-mode voltage.
- One tube section or cathode resistor fault that moves the cathode outside the calculated range.
- AC imbalance between heater legs and the effect of unequal heater lead impedances.
- Actual manufacturer's interpretation of the stated H-K limits under AC conditions.

A center-tap/artificial-midpoint network and any reference supply must be reviewed for single-fault behavior. A nominal DC divider value alone is not a safe reference design.

## 8. Options and trade-offs

| Option | Potential benefit | Main unresolved issue |
|---|---|---|
| Balanced 6.3 V AC with elevated midpoint | Low complexity; no heater rectifier switching loop; calculation supports a feasible common reference | Heater hum, reference integrity, winding insulation and H-K startup margin |
| DC heater supply with +21.85 V reference | No 50/60 Hz heater waveform at the tube pins if sufficiently filtered | Rectifier charging pulses, regulator heat/noise, ripple and startup overshoot |
| Separate references for pair and follower tubes | Can optimize each tube's own H-K conditions | More isolated winding/reference domains and more complex fault/insulation review |

**Engineering judgment:** retain balanced AC as the first candidate for the active-XLR E88CC domain, with a nominal elevated midpoint around +21.85 V for the next analysis pass. Do not select or implement it until the H-K limits' AC interpretation, startup trajectory, reference fault behavior and transformer insulation requirements are resolved.

## 9. Verification plan

Before accepting this heater domain:

1. Obtain manufacturer clarification or fuller JJ documentation for the AC/DC interpretation of the H-K ratings.
2. Model the heater waveform and reference network, including winding imbalance and reference ripple.
3. Calculate cathode trajectories from cold startup through steady-state and shutdown using the actual circuit.
4. Calculate worst-case H-K stress for each section with tube and component tolerances and credible single faults.
5. Calculate winding RMS current, regulation, cold-start behavior and thermal rise from the selected transformer data.
6. Verify winding-to-core and winding-to-other-secondary insulation against the applicable product safety standard and actual construction.
7. Only then define a controlled winding/reference specification and perform qualified prototype measurements.

No SPICE simulation, physical measurement, transformer selection or qualified safety review has been performed.

## 10. Safety and gate status

This is an analytical voltage-constraint screen, not authorization to construct or probe a hazardous circuit. Mains and B+ work requires competent personnel, suitable rated equipment, safe discharge procedures and voltage verification. Protective earth must remain bonded. Generic creepage/clearance values are not specified; insulation design must follow the applicable standard and actual working-voltage conditions.

G1 remains OPEN. No heater winding, reference circuit, tube operating point, topology or PSU architecture is approved.

## 11. Sources

- JJ Electronic, *E88CC R.F. double triode*, page 1: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf
- Project candidate operating point: `docs/G1_ACTIVE_ECC88_DIFFERENTIAL_PROPOSED_OPERATING_POINT_REV0_1.md`
- Project heater-domain proposal: `docs/G5_HEATER_SUPPLY_ANALYSIS.md`
