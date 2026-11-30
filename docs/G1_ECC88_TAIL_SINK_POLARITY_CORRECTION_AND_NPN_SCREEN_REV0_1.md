# G1 ECC88 Differential-Pair Tail Sink — Polarity Correction and NPN Candidate Screen

**Created:** 2026-11-30  
**Revision:** 0.1  
**Status:** Preliminary analytical correction and candidate screen; no device, rail or topology approved  
**Gate:** G1 OPEN  
**Requirements:** SYS-002, OUT-002, OUT-006, OUT-007, OUT-009, PERF-007, PSU-001/002, SAFE-001–004  
**Parent notes:** `docs/G1_ACTIVE_ECC88_DIFFERENTIAL_PROPOSED_OPERATING_POINT_REV0_1.md`; `docs/G1_ECC88_DIFFERENTIAL_TAIL_SOURCE_REQUIREMENTS_REV0_1.md`; `docs/G1_MPSA92_PNP_TAIL_SOURCE_CANDIDATE_SCREEN_REV0_1.md`  
**Primary device source:** onsemi, *MPSA42, MPSA43*, https://www.onsemi.com/download/data-sheet/pdf/mpsa42-d.pdf  
**Tube source:** JJ Electronic, *E88CC*, https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf

## 1. Objective and correction

A topology-direction error was found in the preceding MPSA92 candidate note. The ECC88 long-tailed pair has conventional anode current flowing from B+ through each triode to its cathode and then out of the common-cathode node. The tail element must therefore **sink** the combined cathode current.

The previously described high-side PNP MPSA92 circuit, with its emitter fed from +12 V and collector connected to the common-cathode node, sources conventional current into that node. It is not the required tail sink and must not be used as the ECC88 tail circuit.

The earlier MPSA92 calculations of emitter current, base current, resistor dissipation and auxiliary-rail demand remain arithmetic for that PNP source topology only. They do not establish a valid ECC88 tail sink. The prior document is retained for auditability and is superseded as a tail-topology candidate by this correction. No approved decision is changed.

## 2. Confirmed inputs and explicit assumptions

Per channel, from the parent proposed operating-point screen:

| Quantity | Value | Status |
|---|---:|---|
| ECC88 pair tail current | 16.227 mA | Model-derived candidate requirement |
| Common-cathode node | 1.9708 V | Model-derived candidate DC point |
| Both grid DC references | 0 V | Parent-circuit assumption |
| Main B+ | 180 V | Unapproved candidate assumption |
| Candidate transistor | onsemi MPSA42 NPN | Device under investigation only |
| Negative auxiliary rail | −5.0 V | Illustrative arithmetic only; PSU architecture remains unknown |
| Base reference | +0.700 V relative to signal reference | Ideal assumption; no reference circuit selected |
| Assumed VBE | 0.700 V | Arithmetic assumption, not a guaranteed MPSA42 value |
| Assumed conservative beta | 25 | Screening assumption; not guaranteed at 16.2 mA |

The negative rail and base reference are not project requirements and are not an approval of a split-rail PSU. The user instruction that PSU architecture remains unknown and separate is preserved.

## 3. Correct polarity and illustrative single-transistor sink

A valid low-side NPN sink has:
- collector connected to the ECC88 common-cathode node;
- emitter connected through an unbypassed emitter resistor to a negative auxiliary rail;
- base held at a stable positive reference relative to signal ground.

For the illustrative point:
- (V_B=+0.700\;V);
- (V_{BE}=0.700\;V);
- (V_E=0\;V);
- (V_{NEG}=-5.00\;V);
- (I_C=16.227\;mA).

The emitter current is (I_E=I_C(1+1/\beta)). With the conservative screening assumption \(\beta=25\):

\[
I_E=16.227\;mA\times\frac{26}{25}=16.876\;mA
\]

\[
R_E=\frac{V_E-V_{NEG}}{I_E}
=\frac{5.00\;V}{16.876\;mA}
=296.3\;\Omega
\]

At this illustrative point:
- (I_B=I_C/\beta=0.649\;mA);
- emitter-resistor dissipation (P_{RE}=5.00\;V\times16.876\;mA=84.4\;mW);
- transistor dissipation (P_Q\approx V_{CE}I_C=1.9708\;V\times16.227\;mA=31.96\;mW);
- nominal collector-emitter voltage is 1.9708 V.

The arithmetic uses ideal reference voltages and assumed VBE. A practical base reference must supply base current, have sufficiently low AC impedance, and be evaluated for noise, startup, temperature coefficient, tolerance and open/short faults. A base-reference fault can change tail current or turn the sink off/on.

## 4. Device-data screen: MPSA42

The onsemi MPSA42 datasheet specifies:
- minimum collector-emitter breakdown voltage: 300 V;
- minimum hFE: 25 at 1 mA, 40 at 10 mA and 40 at 30 mA, with (V_{CE}=10\;V);
- maximum (V_{CE(sat)}=0.5\;V) at (I_C=20\;mA), (I_B=2\;mA);
- maximum (V_{BE(sat)}=0.9\;V) at that saturation test point;
- transition frequency minimum 50 MHz at 10 mA and 20 V;
- collector-base capacitance maximum 3 pF under the datasheet test condition.

The datasheet does not state a guaranteed hFE minimum at 16.227 mA, nor a guaranteed Early voltage or small-signal output resistance at the proposed operating point. The β=25 assumption is a conservative screening value, not a guarantee. The saturation voltage specification is not a suitable substitute for an active-region compliance model.

**Important:** the 300 V breakdown rating does not prove single-fault suitability. Actual maximum B+, startup/transient voltage, fault-current limitation, package thermal derating and circuit insulation still require analysis.

## 5. Emitter degeneration and output-resistance requirement

With the base held at AC ground by a sufficiently low-impedance reference, an approximate small-signal collector output resistance for an emitter-degenerated BJT is:

\[
r_{out}\approx r_o\left[1+(g_m+1/r_\pi)R_E\right]+R_E
\]

where (r_o\) is the intrinsic transistor output resistance, (g_m\approx I_C/V_T), and (r_\pi\approx\beta/g_m). This is a low-frequency small-signal approximation; it omits reference impedance, transistor capacitances, wiring, supply impedance and Early-effect variation with operating point.

At 25 °C, using (V_T=25.85\;mV), (I_C=16.227\;mA), β=25 and (R_E=296.3\;\Omega):

- (g_m\approx0.628\;S);
- (1/r_\pi=g_m/\beta\approx25.1\;mS);
- emitter-degeneration multiplier (1+(g_m+1/r_\pi)R_E\approx194.4).

For the preceding first-order CMRR screen:
- 50.0 kΩ tail impedance (about 60 dB first-order screen) requires intrinsic (r_o\approx256\;\Omega);
- 0.500 MΩ investigation target (about 80 dB first-order screen) requires intrinsic (r_o\approx2.57\;k\Omega).

Using the rough relation (r_o\approx V_A/I_C), these correspond to effective Early voltages of approximately:
- 4.15 V for 50.0 kΩ;
- 41.7 V for 0.500 MΩ.

These are **required transistor characteristics**, not MPSA42 specifications or measured results. The datasheet does not guarantee either output resistance. Thus the MPSA42 plus emitter resistor is a promising low-compliance topology for investigation, but the required 0.5 MΩ target is not yet demonstrated.

The base reference must be AC-bypassed/decoupled in a manner that does not inject unacceptable noise or create a low-frequency pole in the tail impedance. Its actual impedance over 20 Hz–20 kHz must be included in the complete small-signal model.

## 6. Compliance and Wilson/cascode comparison

The single-transistor sink has approximately 1.97 V nominal (V_{CE}) at the proposed ECC88 tail node. It therefore has substantially more nominal active-region voltage than a source that would require two stacked base-emitter junction drops, but the margin must be checked over the actual common-mode and startup range.

| Candidate | Expected output resistance | Compliance impact at 2.03 V tail node | Current disposition |
|---|---|---|---|
| NPN sink with emitter degeneration | Intrinsic (r_o) multiplied by approximately 194 in this illustrative bias | Lowest headroom burden; nominal transistor (V_{CE}\approx1.97\;V) | Best candidate to characterize first |
| NPN Wilson sink | Can improve mirror accuracy and output resistance; exact result depends on topology and device matching | Additional junction/stack headroom; likely limited margin at a 1.97 V output node | Do not select without a fully drawn topology and verified minimum-compliance analysis |
| NPN cascode sink | Can raise output resistance by reducing output-device voltage variation | Extra stacked device consumes scarce collector-to-emitter headroom; may force one device toward saturation | Poor first choice under the present low-compliance condition |
| Tube CCS | Thermionic active element, but adds heater/B+ load and another operating point | Device choice and available cathode-node voltage must be solved | Retain as an alternative, not calculated here |
| Negative-rail resistor | Simple and can provide adequate DC voltage drop | Tail impedance remains approximately the resistor value | Does not meet the high-impedance screen without a very large resistor and corresponding rail/current redesign |

No universal compliance voltage is assigned to “Wilson” or “cascode”: both names cover different circuits. A valid comparison requires a specific schematic, transistor types, bias references and worst-case node voltages. At this stage, claiming a numerical Wilson/cascode advantage would be false precision. Their extra device stack is a concern because the nominal tail node is only 2.028 V above signal reference.

## 7. Sensitivity and control limitations

The current is approximately:

\[
I_C\approx\frac{V_B-V_{BE}-V_{NEG}}{R_E}\frac{\beta}{\beta+1}
\]

The set point is sensitive to the small difference between base reference, VBE and negative rail. For the 296.3 Ω resistor, a 10 mV change in the net voltage across the resistor changes emitter current by approximately 33.8 µA, or about 0.21% of the nominal tail current before beta effects.

This is a local linear sensitivity only. It is not a worst-case tolerance result. The actual VBE temperature dependence, reference drift/noise, rail regulation, resistor tolerance/tempco, beta spread and startup trajectory must be sourced and swept. A simple untrimmed 0.7 V base reference should not be presumed to hold the tail current accurately.

## 8. Safety and single-fault items

At minimum, the complete candidate must analyze:
- negative auxiliary rail absent, high, low or reversed;
- base reference open, shorted to ground, shorted to a supply, or noisy;
- emitter resistor open/short/drift;
- transistor C-E open/short and B-E open/short;
- loss of base drive and excessive base drive;
- tail node driven toward the highest credible B+ during a tube or plate-load fault;
- startup/shutdown ordering between B+, negative rail and reference;
- transistor reverse B-E stress and absolute maximum ratings;
- failure effects on both ECC88 plate voltages and directly coupled follower grids.

The tail-source circuit is inside a hazardous high-voltage assembly even though its nominal node voltage is low. No construction or live probing is implied. Work requires a competent person, suitably rated equipment, safe discharge and voltage verification. Protective earth must remain bonded.

## 9. Engineering disposition and next calculations

1. **Correction accepted as an engineering record correction:** the previous high-side PNP circuit is not a valid tail sink. This is not a user-approved circuit decision.
2. Carry the emitter-degenerated NPN sink forward as the first topology to characterize, with the negative rail explicitly provisional.
3. Obtain a transistor model with traceable provenance or digitize manufacturer output characteristics to establish (r_o) around 16.2 mA and (V_{CE}\approx2.0\;V). Do not use hFE as a proxy for output resistance.
4. Calculate reference generation and impedance, temperature and rail sensitivity, beta variation and startup.
5. Draw explicit Wilson and cascode circuits only if their minimum compliance can be shown to fit the common-cathode voltage range.
6. Re-solve the ECC88 differential pair using the real sink model and verify tail impedance/CMRR over 20 Hz–20 kHz, mismatch and tube spread.
7. Only then create a reproducible LTspice test with the exact model provenance, simulator version, netlist, directives, logs and raw data.

## 10. Verification status

**Performed:** polarity review; analytical emitter-current, base-current, resistor-power and transistor-power calculations; first-order emitter-degeneration/output-resistance requirement calculation; qualitative compliance comparison.

**Not performed:** transistor curve digitization, model validation, SPICE simulation, Monte Carlo, nonlinear transient/THD, physical measurement, hardware work, safety review, component selection, PSU architecture selection, topology approval or G1 closure.

G1 remains OPEN.


## Operating-point correction — 2026-11-30T09:46:00+02:00

The ECC88 common-cathode voltage was recalculated with the Koren equation evaluated at plate-to-cathode voltage. The corrected candidate node is 1.9708 V at 16.2272 mA total tail current. Any earlier 2.0284 V references in this note are superseded. These tail-device calculations remain preliminary model-based screens and do not approve a topology or PSU rail.
