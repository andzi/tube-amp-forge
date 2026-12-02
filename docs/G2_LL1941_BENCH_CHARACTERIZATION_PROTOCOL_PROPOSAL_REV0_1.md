# G2 — LL1941 MC Transformer Bench Characterization Protocol

**Revision:** 0.1  
**Recorded:** 2026-12-01  
**Status:** Proposed engineering test protocol; not an approved product requirement  
**Gate:** G2 PHONO MM/MC — OPEN  
**Purpose:** Obtain the physical evidence missing from the LL1941 ratio/loading analysis

## 1. Objective

Characterize the actual LL1941 transformer in its 1:16 and 1:32 connections under representative cartridge source impedances and secondary loads. The primary objective is to replace inferred magnetizing-inductance scenarios and ideal/resistive SUT assumptions with measured complex transfer data.

This protocol is a proposal. It does not select a transformer, ratio, cartridge load, component or acceptance requirement. It does not authorize mains or high-voltage work. The transformer test fixture is a low-voltage, isolated bench setup.

## 2. Existing evidence and unresolved inputs

The project records the Lundahl LL1941 R101123 datasheet as specifying:
- two 0.8 Ω primary windings and two 105 Ω secondary windings;
- 1:16 series-primary / series-secondary and 1:32 parallel-primary / series-secondary connections;
- 10 Hz–100 kHz ±1 dB for the 1:16 connection with a 10 Ω source and open secondaries;
- no equivalent published low-frequency response condition for 1:32.

Source: Lundahl LL1941 datasheet R101123, https://www.lundahltransformers.com/wp-content/uploads/datasheets/1941.pdf

The 1:16 0.363 H value in the existing project analysis is an inference from the published open-secondary response condition. It is not a measured transformer inductance and is not a loaded-response guarantee.

Representative source models used in G2:
- Denon DL-103: 40 Ω resistive proxy at 1 kHz; manufacturer recommended load ≥100 Ω.
- Ortofon MC Quintet Red: 7 Ω DC resistance proxy; manufacturer recommended load >20 Ω.

The 7 Ω and 40 Ω source models are screening approximations. The actual cartridge complex impedance versus frequency is not established by this protocol.

## 3. Test configurations

### 3.1 Winding connections

Test both manufacturer-prescribed connections:
1. 1:16: primary windings in series; secondary windings in series.
2. 1:32: primary windings in parallel; secondary windings in series.

Record the exact terminal-to-terminal wiring, polarity, grounding and measured turns ratio before each test. Do not infer winding polarity from wire colour. Confirm against the manufacturer drawing and continuity/phase checks.

### 3.2 Secondary loads

Use the project’s calculated E96 load arrangements, with the 47 kΩ MM input load present where applicable:

| Cartridge-referred target | 1:16 external resistor arrangement | Calculated 1:16 Zcart at 1 kHz | 1:32 external resistor arrangement | Calculated 1:32 Zcart at 1 kHz |
|---:|---|---:|---|---:|
| 40 Ω | 12.1 kΩ ∥ 47 kΩ | 39.650 − j0.181 Ω | 402 kΩ ∥ 47 kΩ | 40.023 − j0.813 Ω |
| 100 Ω | 59 kΩ ∥ 47 kΩ | 101.987 − j1.296 Ω | 116 kΩ (47 kΩ removed) | 101.827 − j5.371 Ω |
| 500 Ω | 147 kΩ (47 kΩ removed) | 500.915 − j32.616 Ω | 1.24 MΩ (47 kΩ removed) | 501.226 − j141.481 Ω |

The calculated impedances include the current MM-interface assumptions: 1 MΩ grid return behind 2.2 µF coupling, 50 pF fixed secondary shunt and 31.24 pF E88CC input capacitance. They are nominal 1 kHz complex values, not approved component selections. Measure actual resistor values and record tolerances. Replace the assumed interface capacitances with the final measured/estimated layout values when the fixture is defined.

**Cartridge constraint:** The 40 Ω load is not an acceptable DL-103 operating setting because it is below the manufacturer's ≥100 Ω recommendation. It may be tested as a characterization point, but must not be used to claim DL-103 compliance. For DL-103, report at least 100 Ω and 500 Ω. For Quintet Red, the 40/100/500 Ω points are above the stated >20 Ω minimum.

## 4. Low-voltage electrical characterization

Perform only with the transformer disconnected from all mains and high-voltage circuitry.

Record:
- primary and secondary winding DCR at a stated ambient temperature, using a method that does not materially heat the winding;
- turns ratio and polarity for each connection;
- primary-referred magnetizing inductance with the secondary open, including instrument model, test frequency, test amplitude, equivalent-circuit mode (series/parallel), winding connection and temperature;
- leakage inductance with the appropriate winding shorted, stating exactly which winding and connection is used;
- interwinding and winding-to-shield capacitance where the instrument and fixture permit reliable measurement.

Measure magnetizing inductance at more than one frequency and test level. Report the raw complex impedance as well as the instrument's derived L value. Do not report a single Lm number without test conditions.

## 5. Loaded complex frequency response

For each ratio, source model and permitted secondary load:

1. Drive the primary from a low-distortion, isolated signal source through the specified source resistance (7 Ω and 40 Ω). Record the generator's actual source impedance and fixture resistance.
2. Measure complex primary voltage and complex secondary voltage simultaneously, or use a calibrated transfer measurement that preserves phase.
3. Sweep at least 10 Hz–100 kHz where the fixture and instrumentation permit. Use a denser frequency grid around any peak, dip or phase transition.
4. Normalize magnitude to the measured 1 kHz transfer for each configuration. Retain absolute gain separately.
5. Record magnitude, phase, group-delay anomalies, noise floor, harmonic distortion and source/secondary levels.
6. Repeat at multiple signal levels to identify level-dependent low-frequency loss, core nonlinearity and distortion. State primary volts RMS and frequency for every level point.
7. Repeat after reconnecting the fixture to quantify setup repeatability.

The test level must be low enough to avoid unintended core saturation during the small-signal sweep. Establish and document it experimentally; do not assume that a voltage selected for 1 kHz is safe at 10 Hz because core flux is frequency-dependent. Level sweeps must be controlled and monitored.

## 6. Calculated screening thresholds for comparison

The existing first-order shunt-Lm model gives the following corrected primary-referred Lm required for no more than 1.00 dB additional attenuation at 20 Hz, using the complete MM interface and corrected E96 networks. These supersede the earlier resistive-only values. They are comparison thresholds only; measured complex response is the controlling characterization result.

| Cartridge source proxy | Ratio | Load | Corrected external network | Required primary Lm |
|---|---:|---:|---:|
| DL-103, 40 Ω | 1:16 | 40 Ω* | 12.1 kΩ ∥ 47 kΩ | 0.310750 H |
| DL-103, 40 Ω | 1:16 | 100 Ω | 59 kΩ ∥ 47 kΩ | 0.459896 H |
| DL-103, 40 Ω | 1:16 | 500 Ω | 147 kΩ; 47 kΩ removed | 0.600576 H |
| DL-103, 40 Ω | 1:32 | 40 Ω* | 402 kΩ ∥ 47 kΩ | 0.312730 H |
| DL-103, 40 Ω | 1:32 | 100 Ω | 116 kΩ; 47 kΩ removed | 0.451833 H |
| DL-103, 40 Ω | 1:32 | 500 Ω | 1.24 MΩ; 47 kΩ removed | 0.587276 H |
| Quintet Red, 7 Ω | 1:16 | 40 Ω | 12.1 kΩ ∥ 47 kΩ | 0.109695 H |
| Quintet Red, 7 Ω | 1:16 | 100 Ω | 59 kΩ ∥ 47 kΩ | 0.123876 H |
| Quintet Red, 7 Ω | 1:16 | 500 Ω | 147 kΩ; 47 kΩ removed | 0.132218 H |
| Quintet Red, 7 Ω | 1:32 | 40 Ω | 402 kΩ ∥ 47 kΩ | 0.097505 H |
| Quintet Red, 7 Ω | 1:32 | 100 Ω | 116 kΩ; 47 kΩ removed | 0.107858 H |
| Quintet Red, 7 Ω | 1:32 | 500 Ω | 1.24 MΩ; 47 kΩ removed | 0.114142 H |

*40 Ω is a characterization point only for DL-103 and is below its manufacturer-recommended minimum load.

The loaded response must be reported directly. Do not infer a pass from Lm alone: leakage inductance, winding capacitance, core loss, DCR, fixture capacitance and frequency-dependent source impedance can materially alter the response.

## 7. Data integrity and uncertainty

For every data set, preserve:
- transformer manufacturer, exact part number, serial/lot marking and physical condition;
- connection diagram and terminal mapping;
- source/load circuit diagram and measured component values;
- instrument manufacturer/model, calibration status, settings and measurement uncertainty;
- ambient temperature;
- raw complex data, sweep settings, source level, distortion/noise readings and instrument exports;
- processing script, software version, calculation output and plots.

Do not smooth away resonances or discard raw data. Report repeatability and uncertainty. Separate measured values from calculated values and inferred parameters.

## 8. Proposed engineering evaluation criteria

The following are proposed comparison criteria, not approved requirements:
- compare loaded magnitude and phase against the intended phono input source/load envelope;
- use ≤1 dB attenuation at 20 Hz as the existing project analytical screening threshold, not as an approved PHONO requirement;
- identify any ratio/load combination that violates the cartridge manufacturer's minimum loading recommendation;
- reject any configuration showing unacceptable level-dependent response, core saturation, distortion, resonance or instability for the intended signal envelope;
- require margin beyond a nominal threshold before any component or topology recommendation.

A final pass/fail limit requires a defined PHONO response requirement and an approved cartridge/source/load envelope.

## 9. Safety and limitations

This protocol is restricted to an isolated low-voltage transformer bench test. It is not a procedure for probing a powered preamplifier or a mains/high-voltage supply. Use appropriately rated isolated instruments and a competent technician. Never connect an earth-referenced generator or oscilloscope in a way that creates an unintended ground path through the transformer or fixture.

The test does not establish full phono-stage performance, RIAA accuracy, noise, hum in the final chassis, overload with real records, EMC, insulation safety or long-term reliability. Those require separate analyses and, where applicable, physical tests.

## 10. Required next evidence

1. Obtain the actual LL1941 unit and confirm its identity and winding condition.
2. Build and independently inspect a low-voltage fixture with the two prescribed winding configurations and switchable measured secondary loads.
3. Execute the open-circuit and loaded tests above; preserve raw data.
4. Fit any equivalent circuit only after comparing it against the measured complex response at multiple loads and levels.
5. Recalculate the SUT-versus-active MC comparison using measured transformer data and a common RIAA-weighted noise bandwidth.
6. Revisit the MC ratio/load recommendation only after the measurements and cartridge-loading constraints are reconciled.

No transformer was measured, no SPICE simulation was run, and no MC ratio/load or PHONO requirement is approved by this protocol.


## 11. Critical-review execution clarifications — 2026-12-02

These clarifications refine measurement execution and data interpretation; they do not create or approve new product requirements or acceptance limits.

1. **Primary voltage reference:** Record generator open-circuit voltage, measured source resistance, fixture series resistance, and the actual voltage directly across the transformer primary terminals. Use the primary-terminal voltage for V/f and core-flux comparisons.
2. **Absolute and normalized transfer:** Retain absolute complex secondary-to-primary transfer (including absolute 1 kHz gain) as well as each configuration's response normalized to 1 kHz. The normalized curve is for response shape; absolute gain is needed to update the SUT gain, noise and overload budgets.
3. **Low-frequency flux control:** For sinusoidal excitation in the linear region, core flux is proportional to primary winding voltage divided by frequency. Do not reuse the same primary voltage at 1 kHz and 20 Hz. At equal voltage, 20 Hz produces approximately 50 times the flux of 1 kHz, and 10 Hz approximately 100 times. Start at a conservative V/f, increase in controlled steps, and record primary-terminal voltage, frequency, secondary voltage, distortion and any gain compression. Stop if abnormal current, waveform distortion or compression appears. The test engineer must establish a conservative level envelope before the sweep; no universal safe voltage is specified here.
4. **Parallel-primary verification:** Before connecting the 1:32 parallel-primary configuration, measure each primary winding's DCR separately, confirm winding polarity/phase against the manufacturer terminal drawing, and record the DCR mismatch. Only then make the prescribed parallel connection and measure combined DCR. Do not infer winding identity or polarity from lead colour.
5. **Uncertainty budget:** Quantify analyzer magnitude/phase accuracy, source and fixture resistance, load-resistor tolerance, capacitance uncertainty, calibration, repeatability and temperature. State standard and expanded uncertainty, coverage factor, and how uncertainty affects comparison with the analytical threshold. A borderline nominal result is not a robust pass.
6. **Single-specimen scope:** State clearly that one measured transformer characterizes that specimen only. Production spread requires manufacturer tolerance data or measurements of multiple specimens.
7. **Interpretation boundary:** The 1.00 dB/20 Hz Lm table is a first-order analytical comparison threshold for incremental shunt-Lm loss, not an approved PHONO response requirement. The optional 0.5 dB calculations in `docs/G2_LL1941_CRITICAL_BENCH_EVIDENCE_REVIEW_REV0_1.md` are sensitivity only. Neither substitutes for the measured complete loaded response.

The low-voltage isolation and grounding restrictions in Section 9 remain in force. These clarifications do not authorize mains/HV work, live preamplifier probing, or unapproved insulation/hipot testing.

## Corrected physical MC load networks — 2026-12-02

The earlier load table in this protocol used a 47 kΩ external shunt resistor while also including the 1 MΩ grid-return branch through 2.2 µF. The actual MM input candidate uses a 49.3 kΩ connector resistor, which compensates for that grid branch to give approximately 47 kΩ effective resistive termination at 1 kHz. The actual loaded-response test must reproduce the 49.3 kΩ physical resistor and the 1 MΩ / 2.2 µF grid branch, not add a separate 47 kΩ resistor.

Corrected nominal E96 networks for the complete MM interface:
| Cartridge-referred target | 1:16 network | 1:16 calculated Zcart at 1 kHz | 1:32 network | 1:32 calculated Zcart at 1 kHz |
|---:|---|---:|---|---:|
| 40 Ω | 12.1 kΩ ∥ 49.3 kΩ | 40.005 − j0.185 Ω | 287 kΩ ∥ 49.3 kΩ | 40.016 − j0.812 Ω |
| 100 Ω | 59 kΩ ∥ 49.3 kΩ | 104.571 − j1.364 Ω | 116 kΩ; 49.3 kΩ removed | 101.827 − j5.371 Ω |
| 500 Ω | 147 kΩ; 49.3 kΩ removed | 500.915 − j32.616 Ω | 1.24 MΩ; 49.3 kΩ removed | 501.226 − j141.481 Ω |

The 40 Ω DL-103 row remains characterization only, not a permitted operating load. The 1:16 / 100 Ω label is a nominal ≥100 Ω load candidate at 1 kHz, not an exact 100 Ω load. The test data sheet must record the actual physical network, resistor values/tolerances, full secondary complex impedance and absolute transfer; do not identify a load only by its nominal label.

The existing fixture/test proposal must reproduce the real 2.2 µF coupling and 1 MΩ grid branch if it claims to characterize the complete preamplifier input. An external resistor-only fixture load is a separate test condition and must be labelled as such. No fixture build or physical measurement is claimed.
