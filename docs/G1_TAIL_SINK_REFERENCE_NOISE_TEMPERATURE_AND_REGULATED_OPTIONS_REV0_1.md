# G1 ECC88 Tail-Sink — Reference Noise, Temperature Tracking and Regulated-Sink Alternatives

**Created:** 2026-11-30  
**Revision:** 0.1  
**Status:** Preliminary analytical comparison; no bias circuit, auxiliary rail or tail topology approved  
**Gate:** G1 OPEN  
**Requirements:** SYS-002, OUT-002, OUT-006, OUT-007, OUT-009, PERF-007, PSU-001/002, SAFE-001–004  
**Parents:** `docs/G1_ECC88_TAIL_SINK_POLARITY_CORRECTION_AND_NPN_SCREEN_REV0_1.md`; `docs/G1_MPSA42_TAIL_SINK_MODEL_OUTPUT_RESISTANCE_SCREEN_REV0_1.md`; `docs/G1_MPSA42_TAIL_SINK_BIAS_TOLERANCE_AND_TEMPERATURE_SCREEN_REV0_1.md`

## 1. Objective and boundary

Continue the analytical characterization of the provisional 16.227 mA ECC88 differential-pair tail sink. Compare (a) a fixed reference plus emitter resistor, (b) a thermally tracking reference, and (c) a closed-loop low-side current sink. Quantify reference-noise and reference-impedance sensitivities, and establish why a Wilson/cascode claim cannot yet be made.

This is not a schematic, component selection, PSU decision, safety certification, SPICE result or approval. The previously used −5 V auxiliary rail remains an illustrative calculation assumption only. The project PSU architecture remains unknown and separate.

## 2. Inputs and equations

Per channel, retain the parent candidate values solely as calculation inputs:

- Tail collector current target: 16.227 mA.
- Common-cathode / sink collector node: 1.9708 V nominal.
- Illustrative low-side NPN emitter: 0 V.
- Illustrative base reference: +0.700 V.
- Illustrative negative rail: −5.000 V.
- Emitter resistor: 296.3 Ω.
- Conservative beta assumption: 25.
- Thermal voltage for small-signal estimates: 25.85 mV at 25 °C.

The approximate DC relationships are:

\[
I_E=\frac{V_B-V_{BE}-V_{NEG}}{R_E},\qquad
I_C=I_E\frac{\beta}{\beta+1}
\]

At the stated point, the emitter current is approximately 16.876 mA and base current approximately 0.649 mA. The 5.000 V nominal resistor drop is a deliberately assumed bias arrangement, not a defined supply requirement.

For small changes in base-reference voltage, with the other quantities fixed:

\[
\frac{\partial I_C}{\partial V_B}\approx
\frac{\beta}{\beta+1}\frac{1}{R_E}
=3.243\;\mathrm{mA/V}
\]

Thus 1 µV RMS of base-reference noise corresponds to approximately 3.24 nA RMS of collector-current modulation in this simplified low-frequency model. This does not directly predict output noise or XLR CMRR; the complete differential circuit and the reference's AC return path are required.

## 3. Reference impedance and noise requirements

The nominal base current is approximately 0.649 mA. A finite DC reference source resistance therefore creates a base-voltage error:

| Reference source resistance | Approximate DC drop at 0.649 mA | Relative to 5.000 V set drop |
|---:|---:|---:|
| 1 Ω | 0.649 mV | 0.013% |
| 5 Ω | 3.245 mV | 0.065% |
| 10 Ω | 6.49 mV | 0.130% |
| 100 Ω | 64.9 mV | 1.30% |
| 1 kΩ | 0.649 V | 13.0% |

These are uncorrected drops; a real reference could be calibrated around its loading, but then its load regulation, temperature coefficient and dynamic impedance still matter. The table shows why a nominally accurate but high-impedance reference cannot be connected directly to this base without accounting for base-current loading.

At low frequency, the fixed-reference candidate's approximate current-noise conversion is 3.243 mA/V. Illustrative values:

| Base-reference noise (integrated RMS) | Tail-current modulation (RMS) |
|---:|---:|
| 1 µV | 3.24 nA |
| 10 µV | 32.4 nA |
| 100 µV | 324 nA |
| 1 mV | 3.24 µA |

The noise bandwidth, spectral density, bypass network and correlation between channels must be stated before any noise budget is assigned. A capacitor on the base-reference node can reduce some noise, but its impedance, leakage, dielectric behavior, turn-on time and interaction with the reference source must be included. An arbitrary bypass capacitor is not a design.

**Preliminary engineering implication:** for the open-loop resistor-biased sink, a buffered low-impedance base reference is likely necessary. A candidate design target of ≤5 Ω DC source resistance at the base would limit the uncorrected base-current drop to about 3.25 mV (0.065% of the assumed 5 V set drop). This is a proposed design target for investigation, not an approved requirement.

## 4. Temperature-tracking reference alternative

A simple conceptual arrangement is to generate the base bias using a forward-biased silicon junction thermally coupled to the tail transistor, so its forward-voltage temperature movement partially tracks the transistor's VBE. The intent is to reduce the net temperature coefficient of:

\[
V_B-V_{BE}-V_{NEG}
\]

This concept has important limitations:
- The tracking junction and transistor must operate at controlled and relevant current densities.
- Their actual VBE-versus-temperature curves, device spread and thermal time constants will not be identical.
- Physical thermal coupling must be reproducible; proximity alone does not establish tracking.
- Reference current changes can alter the tracking diode's voltage and noise.
- The negative rail and emitter resistor also have temperature coefficients.
- A single diode's typical temperature coefficient is not a guaranteed matched compensation value.

For sensitivity only, assume a residual mismatch of 0.2 mV/°C between the tracking reference and the sink transistor. Across a ±50 °C change:

\[
|\Delta V_{res}|=0.2\;\mathrm{mV/°C}\times50\;°\mathrm C=10\;\mathrm{mV}
\]

\[
|\Delta I/I|\approx10\;\mathrm{mV}/5.000\;\mathrm V=0.20\%
\]

This 0.20% result is an illustrative target case, not a measured or datasheet-supported result. If the full assumed −2 mV/°C VBE coefficient remains uncompensated, the prior screen gives approximately ±2% over ±50 °C. Device matching and thermal behavior must be measured or supported by guaranteed data before the tracking option can be credited with improvement.

**Trade-off:** lower component count and potentially lower noise than an active regulator, but temperature compensation is only as good as junction matching, thermal coupling and reference-current stability.

## 5. Closed-loop regulated current-sink alternative

A conceptually stronger alternative is an op-amp-controlled NPN sink with an emitter sense resistor. The amplifier compares the sense voltage with a low-noise reference and drives the NPN base to regulate current. The transistor remains a low-side current sink; this preserves the corrected current direction.

For an illustrative 100 mV sense target:

\[
R_S=\frac{0.100\;\mathrm V}{16.227\;\mathrm{mA}}=6.162\;\Omega
\]

\[
P_{R_S}=I^2R_S=1.62\;\mathrm{mW}
\]

A practical resistor rating cannot be selected from this nominal dissipation alone; fault current, pulse stress, derating and thermal environment remain to be calculated.

The reference-to-current sensitivity is approximately:

\[
\frac{\partial I}{\partial V_{REF}}\approx\frac{1}{R_S}
=0.1623\;\mathrm{A/V}
\]

Therefore 1 µV RMS reference noise would produce about 0.162 µA RMS current modulation, or 10 ppm (0.001%) of the nominal tail current in the idealized loop. This is approximately 50 times more current-sensitive per volt than the 296.3 Ω open-loop emitter-resistor candidate. The benefit is reduced sensitivity to transistor VBE and beta; the cost is a much tighter reference/op-amp noise and offset requirement.

If the same illustrative −5 V rail is used, the emitter sits near −4.900 V at a 100 mV sense drop. With the collector node at  +1.971 V, the NPN would have about 6.87 V VCE nominal. This is more collector-emitter headroom than the simple 0 V-emitter candidate, but it relies on the unapproved negative rail and does not establish the op-amp's common-mode range, output swing, startup state or minimum compliance. It also introduces:
- op-amp input offset, voltage/current noise, bias current and stability;
- reference noise and drift;
- loop compensation and capacitive-load stability;
- supply rails and power-up sequencing;
- possible oscillation or uncontrolled current if the op-amp saturates or loses a supply;
- semiconductor failure modes and common-mode coupling into the audio stage.

The loop must be designed and verified as a complete circuit. No generic op-amp or NPN is selected here. The op-amp must be able to sense near the negative rail and drive the base under all specified supply and fault conditions; a conventional single-supply op-amp cannot be assumed to do so.

## 6. Wilson and cascode disposition

The prior note correctly identified that Wilson and cascode labels cover multiple circuits. No exact Wilson schematic, device count, bias network or transistor assignment has yet been frozen. Consequently, a numerical minimum-compliance claim would be false precision.

At a nominal 2.028 V collector/tail node, a multi-junction stack may consume a significant fraction of available voltage. Whether a particular Wilson arrangement can operate is topology- and device-dependent; it cannot be decided by simply counting nominal VBE values. A valid next calculation must draw the complete topology and solve:
1. every transistor's VBE and VCE at 16.227 mA;
2. minimum compliance at low tail-node voltage and worst-case device/temperature corners;
3. bias-current error and matching;
4. output resistance including Early effect and base-node impedances;
5. startup/shutdown and open/short faults.

**Disposition:** retain the emitter-degenerated NPN sink as the baseline characterization candidate; retain the op-amp-regulated sink as a comparison candidate; defer Wilson/cascode until a fully specified low-compliance schematic can be solved. No topology is approved.

## 7. Startup, shutdown and single-fault review items

For each candidate, the complete system review must include:
- Negative rail absent, slow, reversed, shorted or outside tolerance while B+ is present.
- Reference absent, open, shorted, noisy or out of regulation.
- Op-amp supply loss, output saturation, oscillation and input common-mode violation (regulated option).
- NPN collector-emitter short/open, base-emitter short/open, excessive leakage and reverse base-emitter stress.
- Sense/emitter resistor open, short, drift and overload.
- B+ applied before the tail bias is established; tail bias removed while B+ remains.
- Differential-pair cathode node rising toward the highest credible voltage under tube, plate-load or tail-device faults.
- Consequences for both differential-pair plates and directly coupled follower grids.
- Fault current, device safe operating area, resistor pulse energy and enclosure temperature.

The tail network is part of a hazardous high-voltage assembly. This analysis does not authorize construction, live probing or servicing. Work on energized or stored-energy equipment requires a competent person, suitably rated instruments, a safe discharge procedure and voltage verification. Protective earth must never be disconnected to address hum.

## 8. Options and current disposition

| Option | Main benefit | Main cost/risk | Disposition |
|---|---|---|---|
| Fixed reference + 296.3 Ω emitter resistor | Simple, low component count | VBE/rail/reference drift; low reference impedance required | Characterization baseline only |
| Thermally tracking junction reference | Can reduce VBE temperature drift | Matching, thermal coupling, current dependence, noise | Calculate/measure as a refinement |
| Op-amp-regulated NPN sink | Reduces beta and VBE set-point sensitivity | Noise/offset, stability, supply, startup and fault complexity | Comparison candidate |
| Wilson/cascode | Potentially higher output resistance | Low-compliance topology must be explicitly solved | Deferred pending exact schematic |
| Tube CCS | Tube-only bias element | Extra heater/B+ load, dissipation and startup constraints | Retained as unquantified alternative |

## 9. Next verification sequence

1. Choose no topology yet; define the complete negative-rail/reference assumptions for analytical comparison only.
2. Build an explicit op-amp/NPN sink schematic and calculate worst-case input common-mode, output swing, VCE, power and fault behavior.
3. Source candidate reference and op-amp noise/offset/drift data, and calculate integrated 20 Hz–20 kHz tail-current noise.
4. Calculate the thermal-tracking pair using manufacturer curves or measured paired devices; do not assume the illustrative 0.2 mV/°C residual.
5. Draw one exact Wilson topology only if it can meet minimum compliance with margin at the lowest tail-node voltage.
6. Insert each surviving sink into the complete ECC88 differential pair and calculate common-mode-to-differential conversion with tube/plate-resistor mismatch.
7. Only then create reproducible LTspice models and run DC, AC, transient, temperature and corner analyses. Preserve model provenance, simulator version, netlist, directives, logs, raw data and plots.

## 10. Verification status

**Performed:** analytical base-current, reference-resistance drop, reference-noise conversion, temperature-tracking sensitivity and 100 mV closed-loop sense-resistor calculations.

**Not performed:** component selection, detailed regulator schematic, validated transistor/op-amp models, guaranteed temperature analysis, LTspice/SPICE simulation, Monte Carlo, physical measurement, thermal test, safety review, hardware work, PSU architecture selection or G1 closure.

G1 remains OPEN.


## Operating-point correction — 2026-11-30T09:46:00+02:00

The ECC88 common-cathode voltage was recalculated with the Koren equation evaluated at plate-to-cathode voltage. The corrected candidate node is 1.9708 V at 16.2272 mA total tail current. Any earlier 2.0284 V references in this note are superseded. These tail-device calculations remain preliminary model-based screens and do not approve a topology or PSU rail.
