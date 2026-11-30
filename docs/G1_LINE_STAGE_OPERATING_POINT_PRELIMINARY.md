# G1 Line Stage — Preliminary Operating Point and Gain Allocation

**Revision:** 0.2  
**Status:** Proposed operating-point set for simulation; not approved or frozen  
**Gate:** G1 architecture / G3 tone-control and G4 output-stage dependencies  
**Date:** 2026-11-30T00:14:53+02:00 (initial Git commit; converted from GitHub UTC timestamp)

## 1. Objective and requirements

Translate the current system gain allocation into a plausible tube-only line-stage operating point. Relevant requirements: SYS-002, PERF-001 through PERF-009, PERF-011 through PERF-015, OUT-001/002/007/009 and CTRL-003.

## 2. Confirmed inputs and assumptions

- Approved line-stage connector gain range: +6 to +12 dB.
- Leading system target: approximately +10 dB from LINE input to output connector, with tone flat and volume maximum.
- Candidate 50 kΩ T-pad volume control insertion loss: approximately 6.02 dB at maximum setting.
- Candidate passive tone network flat insertion loss: approximately 6.0 dB. This remains a G3 proposal, not a selected topology.
- Candidate output-stage corrections from G4: RCA approximately −0.62 dB; XLR closed-loop gain plus mode-specific input pad is intended to be approximately 0 dB overall.
- The 50 kΩ output-stage input is a conservative stress load for this calculation. G4's current proposal is approximately 1 MΩ nominal and at least 100 kΩ minimum, subject to the actual balanced/single-ended topology; none is approved.
- ECC83S Koren model is used for analytical operating-point and small-signal calculations. The source library and validation limitations are recorded in `simulation/models/README.md`.

## 3. Proposed per-channel line-stage topology

1. Common volume control and passive tone network, driven by the E88CC volume buffer.
2. JJ ECC83S first triode: common-cathode voltage-gain stage.
3. JJ ECC83S second triode: cathode follower.
4. Output-mode relay routes the signal to the dedicated RCA or XLR tube output stage. The XLR branch includes a mode-specific input pad as required by the G4 gain analysis.

The physical DIRECT switch must preserve the matched reference attenuation assumed in the G3 tone-control gain budget. The bypass network must be verified for level match, source/load impedance and switching transients.

## 4. Candidate ECC83S gain-stage operating point

| Parameter | Candidate |
|---|---:|
| B+ | 250 V |
| Plate resistor | 47 kΩ |
| Cathode resistor | 2.26 kΩ, unbypassed |
| Ia | 0.829 mA |
| Plate voltage | 211.05 V |
| Cathode voltage | 1.873 V |
| Plate-to-cathode voltage | 209.18 V |
| gm | 1.428 mA/V |
| rp | 66.77 kΩ |
| μ (model local value) | 95.34 |
| Plate dissipation | 0.173 W |
| Small-signal gain at 1 kHz into 1 MΩ | +22.274 dB |
| Output resistance estimate | 40.34 kΩ |
| Miller input capacitance estimate | 35.9 pF |

The stage is deliberately unbypassed to set gain and reduce sensitivity to cathode-bypass component behavior. The output node drives the following ECC83S grid through a coupling capacitor; it does not directly drive the RCA/XLR connector.

## 5. Candidate ECC83S cathode follower

| Parameter | Candidate |
|---|---:|
| Plate rail | 250 V |
| Grid DC reference | 80 V |
| Cathode resistor | 40.2 kΩ |
| Load | 50 kΩ resistive stress case at output-stage input |
| Ia | 2.009 mA |
| Cathode voltage | 80.765 V |
| Vgk | −0.765 V |
| Plate-to-cathode voltage | 169.235 V |
| gm | 1.999 mA/V |
| rp | 49.02 kΩ |
| Plate dissipation | 0.340 W |
| Cathode-resistor dissipation | 0.162 W |
| Output resistance estimate | 500 Ω |
| Gain into 50 kΩ | −0.279 dB |

A 1 W cathode resistor is a preliminary rating class, subject to thermal derating and fault review. The actual output-stage input impedance must be confirmed at G4; the 50 kΩ case is retained as a conservative stress test.

## 6. Integrated line gain

| Block | Gain |
|---|---:|
| ECC83S common-cathode gain stage | +22.274 dB |
| ECC83S cathode follower into 50 kΩ | −0.279 dB |
| **Active line block** | **+21.995 dB** |
| 50 kΩ T-pad at maximum setting | −6.02 dB |
| Passive tone network, flat | −6.00 dB |
| **Gain before dedicated output stage** | **+9.975 dB** |

Including the G4 output-stage corrections:
- RCA: approximately +9.36 dB connector gain.
- XLR: approximately +9.98 dB connector gain, assuming the proposed feedback and mode-specific input pad achieve approximately unity net XLR output-stage transfer.

Both are within the approved +6 to +12 dB range. The small difference between RCA and XLR is not yet a requirement violation; exact matching may be adjusted after the complete output stages are simulated.

### Representative line-source levels

| LINE input | RCA output estimate | XLR output estimate |
|---:|---:|---:|
| 0.50 V RMS | 1.47 V RMS | 1.58 V RMS |
| 2.00 V RMS | 5.88 V RMS | 6.32 V RMS |
| 2.10 V RMS | 6.17 V RMS | 6.64 V RMS |

These are small-signal gain calculations at maximum volume and tone flat. PERF-005 requires at least 5 V RMS differential XLR output at the stated distortion limit; it does not define a maximum output ceiling. The volume control must attenuate high-level sources as required. Actual clipping, THD, overload recovery and 10 kΩ connector-load behavior belong to G4 simulation and verification.

## 7. Heater, B+ and thermal contribution

Per channel:
- ECC83S gain-stage current: approximately 0.829 mA.
- ECC83S cathode-follower current: approximately 2.009 mA.
- Total line-stage ECC83S B+ current: approximately 2.838 mA.

Stereo line stage:
- B+ current: approximately **5.68 mA**.
- Heater current: 2 × 0.30 A = **0.60 A at 6.3 V**, or **3.78 VA**.
- Candidate heater reference: 80 V. Nominal heater-cathode difference is approximately +78.1 V at the gain triode and −0.76 V at the follower. Both are within the cited ECC83S nominal heater-cathode rating, but cold start, shutdown and single-fault conditions remain open.

The line-stage B+ rail is provisionally 250 V. Actual DC power must be included in the per-rail power budget, not combined with unrelated rails using a single nominal voltage.

## 8. Model and calculation limitations

The JJ ECC83S Koren model predicts approximately 1.261 mA at its published 250 V / −2 V typical point versus the 1.2 mA datasheet value, with gm and rp within roughly 8%. This is adequate for an initial analytical screen but not a manufacturer-validated model. The calculations use local gm/rp and a small-signal model; they do not establish THD, noise, microphonics, tube spread, aging or parasitic behavior.

The passive tone-network transfer and its output impedance must be checked with the actual G3 circuit. The 50 kΩ output-stage input load is a conservative stress scenario, not a nominal interface or approved minimum. G4's proposed nominal input is approximately 1 MΩ with a ≥100 kΩ minimum, subject to topology-specific verification. The common output-mode relay, DIRECT reference pad and XLR input pad must be included in the full model.

The gain-stage input is estimated at 35.9 pF Miller capacitance in parallel with its 1 MΩ grid return. The tone network therefore sees a complex load of approximately 405.3 kΩ ∠−66.09° at 10 kHz, 216.4 kΩ ∠−77.50° at 20 kHz and 88.32 kΩ ∠−84.93° at 50 kHz, rather than a purely resistive 1 MΩ. The corrected calculation is documented in `docs/G3_PASSIVE_TONE_CONTROL_ANALYSIS.md` revision 0.6. The G3 Figure 3 reference reports about 0.3 dB flat-position deviation with a 100 kΩ load versus 0.03 dB at 1 MΩ; the present load approaches 81 kΩ at 50 kHz. This could consume a significant part of PERF-001's 0.5 dB allowance and must be checked in the integrated AC simulation. The 35.9 pF estimate is model-dependent. Earlier rough load magnitudes in this document are superseded by the corrected complex values in G3 tone analysis revision 0.6.

## 9. Safety and verification plan

- 250 V B+ and 80 V elevated heater/grid reference are hazardous DC domains.
- Verify ECC83S heater-cathode stress at cold start, warm-up, shutdown, open heater, loss of reference and loss of B+.
- Check plate/cathode resistor dissipation at high mains, tube variation and no-signal conditions.
- Run the full line-stage and tone network in LTspice using the curated Koren model, then include the dedicated output stages and their actual loads.
- Verify 10 Hz–50 kHz response, 1 kHz gain, clipping/headroom, THD, overload recovery, noise and output-stage stability.
- Repeat with resistor/capacitor tolerances, tube model variation and realistic source/load capacitance.
- Measure gain, response, THD, noise and channel balance on a safely constructed prototype under competent supervision.

No LTspice simulation, physical measurement or qualified safety review has been performed.

## 10. Sources

- JJ Electronic ECC83S datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc83s.pdf
- Koren triode model source and curated JJ model provenance: https://github.com/smalcolmbrown/Koren_Tubes
- Project gain and output-stage integration: `docs/G1_SOURCE_AND_GAIN_BUDGET.md`, `docs/G4_OUTPUT_STAGE_COMPARISON.md`, `docs/G3_PASSIVE_TONE_CONTROL_ANALYSIS.md`, `docs/G3_VOLUME_CONTROL_COMPARISON.md`

**Evidence classification:** Operating points, small-signal gain, Miller capacitance and heater/B+ current are analytical Koren-model calculations. No SPICE simulation, physical measurement or gate approval is claimed.


## 11. Coupling-capacitor low-frequency pole screen — 2026-11-30T09:03:35+02:00

The existing LTspice-compatible candidate netlist uses three 22 µF series coupling capacitors. A first-order RC screen was added to determine whether these capacitors materially affect the 10 Hz lower response limit. This calculation is analytical and does not replace the complete loaded AC model.

### 11.1 Input coupling capacitor

The 22 µF input capacitor drives the 1 MΩ grid-return resistor through the 90 Ω source resistance:

\\[
f_{c,in}=\\frac{1}{2\\pi C(R_s+R_g)}
\\]

With C = 22 µF, Rs = 90 Ω and Rg = 1 MΩ:

- Equivalent resistance: 1.00009 MΩ
- First-order pole: **0.007234 Hz**

### 11.2 Interstage coupling capacitor

The 22 µF capacitor between the gain-stage plate and the cathode-follower grid sees the gain-stage output resistance in series with the 1 MΩ follower-grid return. The gain-stage output resistance must include cathode degeneration:

\\[
R_{out}=47\\;k\\Omega \\parallel [r_p+(\\mu+1)R_k]
\\]

Using the model-derived local values gives approximately 40.34 kΩ, so:

\\[
R_{eq}=1\\;M\\Omega+40.34\\;k\\Omega=1.04034\\;M\\Omega
\\]

- First-order pole: **0.006954 Hz**

This corrects the earlier 27.70 kΩ / 0.007040 Hz simplification, which omitted the cathode-degeneration contribution to output resistance.

This excludes frequency dependence of the tube stage and any parasitic capacitance.

### 11.3 Output coupling capacitor

The 22 µF output capacitor sees the estimated 500 Ω cathode-follower output resistance in series with the external resistive load:

\\[
f_{c,out}=\\frac{1}{2\\pi C(R_{out}+R_L)}
\\]

| Resistive load | Equivalent resistance | First-order pole |
|---:|---:|---:|
| 50 kΩ | 50.5 kΩ | 0.1433 Hz |
| 100 kΩ | 100.5 kΩ | 0.0720 Hz |
| 1 MΩ | 1.0005 MΩ | 0.007231 Hz |

The 500 Ω output resistance is the existing preliminary estimate, not a measured value. The actual output-stage input impedance and protection/relay resistance must replace this simplified load model when known.

### 11.4 Combined lower-band attenuation

For the conservative 50 kΩ load, treating the three coupling sections as independent first-order high-pass sections gives:

\\[
|H(f)|=\\prod_{i=1}^{3}\\frac{1}{\\sqrt{1+(f_{c,i}/f)^2}}
\\]

- Combined attenuation at 10 Hz: **−0.000896 dB**
- Combined attenuation at 20 Hz: **−0.000224 dB**

Thus, in this simplified model, the 22 µF coupling capacitors do not materially limit the 10 Hz–20 Hz response. The tone network, tube-stage parasitics, output-stage coupling and actual loads remain the dominant unresolved response dependencies. The calculation does not establish PERF-001 compliance.

### 11.5 Limitations and verification

- Assumes linear resistive source/load equivalents and ideal 22 µF capacitors.
- Excludes capacitor tolerance, ESR, leakage, dielectric absorption and voltage dependence.
- Excludes tube-model frequency dependence, grid current, Miller capacitance outside the separately identified 35.9 pF input estimate, and all wiring/relay parasitics.
- Verify the full assembled AC response with actual component tolerances and the final output-stage load; confirm the lower corner with measurement on a safely constructed prototype.

**Evidence classification:** first-order analytical RC calculation only. No SPICE run, physical measurement, topology approval or gate closure is claimed.


## 12. Quasi-static nonlinear headroom and harmonic screen — 2026-11-30T09:05:56+02:00

### 12.1 Objective and method

A reproducible numerical quasi-static calculation is available at `analysis/line_stage/ecc83_line_stage_quasistatic.py`. It evaluates the curated JJ ECC83S Koren DC current law at 1 kHz sine-wave phase points, includes the model's grid-current diode and 2 kΩ grid-current resistor, solves the common-cathode stage and loaded cathode follower, and extracts harmonics 2–10 by Fourier projection. It is **not** an LTspice run or a full transient circuit simulation.

The gain-stage output resistance includes cathode degeneration:

\\[
R_{out}=R_P\\parallel[r_p+(\\mu+1)R_K]=40.34\\;k\\Omega
\\]

This corrected value is used as the interstage Thevenin source resistance. The 22 µF coupling capacitors are treated as ideal shorts at 1 kHz; the output load is 50 kΩ AC-coupled to the cathode follower. The follower's 1 MΩ grid return is referenced to 80 V. The first ECC83S grid input is prescribed; the tone network and volume control are not included.

### 12.2 DC model cross-check

| Quantity | Numerical Koren result | Existing candidate |
|---|---:|---:|
| Gain-stage current | 0.8230 mA | 0.829 mA |
| Gain-stage plate | 211.320 V | 211.05 V |
| Gain-stage cathode | 1.860 V | 1.873 V |
| Gain-stage output resistance | 40.340 kΩ | 40.34 kΩ |
| Follower current | 2.0091 mA | 2.009 mA |
| Follower cathode | 80.765 V | 80.765 V |
| Follower grid-to-cathode | −0.765 V | −0.765 V |

This verifies that the numerical solver reproduces the candidate's stated DC point; it does not independently validate the model against all JJ curves or validate distortion accuracy.

### 12.3 Results at two signal levels

All results are one-channel, 1 kHz, with a 50 kΩ resistive AC load at the follower output.

| First ECC83S grid input | Follower fundamental | THD, H2–H10 | Maximum Vgk | Minimum Vgk | Peak grid current |
|---:|---:|---:|---:|---:|---:|
| 0.080 V RMS | 1.006 V RMS | 0.0967% | −0.719 V | −0.811 V | 0 mA |
| 1.050 V RMS | 13.121 V RMS | 1.4175% | −0.199 V | −1.425 V | 0 mA |

At the 1.050 V RMS internal-grid stress case, the calculated minimum negative-bias margin is approximately **199 mV** before the grid reaches 0 V relative to the cathode. This is close in scale to the earlier 155 mV first-order estimate and confirms that the maximum-boost case has limited grid-bias margin. The model predicts no positive-grid conduction at this exact input amplitude.

At approximately 1.006 V RMS follower output, the model predicts 0.0967% H2–H10 distortion. This is a material warning relative to the system's 0.01% 1 kHz requirement, but it is **not a compliance result**: model distortion accuracy is not validated, this is an internal line-stage node rather than the final output connector, and the complete output-stage/feedback architecture is not included. If distortion generated here is not enclosed by system-level feedback, a downstream local feedback loop cannot remove it.

### 12.4 Interpretation and next verification

- The operating point is internally consistent with the curated Koren model.
- The 1.05 V RMS maximum-boost case leaves only about 0.20 V negative Vgk margin under the 50 kΩ load assumption. Tone-network loading, component tolerance and tube spread could reduce this margin.
- The model predicts appreciable even-order distortion at modest internal output level. Before changing the circuit, validate the Koren model against JJ ECC83S plate curves over the actual signal trajectory and run an independent SPICE transient/FFT analysis with the complete coupling network.
- Evaluate lower preceding gain, redistributed gain, a more linear line-stage topology, or feedback enclosing the source of distortion. These are proposals only; no topology/value is approved.
- Repeat at 100 kΩ and 1 MΩ, with actual tone-control boost extremes, source impedance, coupling capacitors, Miller capacitance, tube parameter variation and component tolerances.

**Evidence classification:** numerical quasi-static evaluation of the existing Koren equation. No LTspice/SPICE transient, physical measurement, THD acceptance test, design approval or G1 closure is claimed.


## 13. Manufacturer-curve review and expanded signal/load sweep — 2026-11-30T09:11:42+02:00

The manufacturer ECC83S datasheet has now been retrieved and its typical point and published transfer/plate-curve domains identified. The model's 250 V / −2 V typical-point current is approximately 1.261 mA versus the datasheet's 1.2 mA (+5.1%). This is only a single-point check; numerical digitization and point-by-point curve residual analysis have not yet been performed.

An expanded quasi-static input-level/load sweep is documented in `docs/G1_ECC83S_MODEL_CURVE_AND_LEVEL_SWEEP_REV0_1.md`. Across 50 kΩ, 100 kΩ and 1 MΩ follower loads, the model predicts approximately 0.097–0.100% H2–H10 at 0.080 V RMS gain-grid input, increasing to approximately 1.42–1.47% at 1.050 V RMS. This trend is a model warning only, not a valid THD prediction or acceptance result. The first triode's 1.050 V RMS signal trajectory is approximately 188–230 V plate-to-cathode and −2.42 to −1.36 V grid-to-cathode.

Before topology selection, digitize the JJ curves, calculate model residuals in this actual operating region, and independently run a complete SPICE transient/FFT with preserved simulator evidence. No numerical datasheet-curve digitization, SPICE run, physical measurement or design approval is claimed.
