# G2 — LL1941 Bench Characterization Data Sheet Template

**Revision:** 0.1  
**Status:** Unfilled template; no measurement performed  
**Related protocol:** `docs/G2_LL1941_BENCH_CHARACTERIZATION_PROTOCOL_PROPOSAL_REV0_1.md`  
**Gate:** G2 PHONO MM/MC — OPEN

> This template records low-voltage passive transformer measurements only. It is not authorization for mains/HV work, live probing or servicing. Use a competent test engineer, calibrated/rated instruments, an isolated low-voltage source and a documented grounding fixture. Never disconnect protective earth.

## A. Test identity and traceability

| Field | Record |
|---|---|
| Transformer manufacturer / model | Lundahl LL1941 |
| Transformer serial / lot / date code | |
| Test date / time / location | |
| Operator / reviewer | |
| Ambient temperature (°C) | |
| Winding temperature estimate / method (°C) | |
| Instrument IDs / calibration due dates | |
| Signal source model / output impedance | |
| Analyzer / DMM / LCR meter models | |
| Fixture revision / wiring drawing hash | |
| Datasheet revision / source | Lundahl LL1941 R101123 |
| Raw data directory / filenames / hashes | |

## B. Connection and grounding configuration

Record the manufacturer's pin-level connection for each test. The 1:16 serial/serial and 1:32 parallel/serial primary connections have different primary grounding instructions.

| Item | 1:16 series primary | 1:32 parallel primary |
|---|---|---|
| Primary winding connection | | |
| Primary signal / return pins | | |
| Manufacturer-prescribed cartridge ground | | |
| Secondary winding connection | | |
| Can/core pin and fixture treatment | | |
| Chassis / signal-ground / PE bonds in fixture | | |
| Instrument ground isolation method | | |
| Continuity / no-short check | | |

Do not connect grounded instruments in a way that unintentionally shorts a winding, bypasses the prescribed primary ground path, or bonds can/core to signal ground. Protective earth must remain intact.

## C. Winding DCR and turns ratio

Measure DCR four-wire/Kelvin where practical. Record winding temperature and measurement uncertainty. The nominal series/parallel DCR values below are calculated from the manufacturer's per-winding values, not verified on the test article.

| Measurement | 1:16 | 1:32 | Units / notes |
|---|---:|---:|---|
| Primary DCR, measured | | | Ω |
| Secondary DCR, measured | | | Ω |
| Primary DCR corrected to 20 °C | | | Ω |
| Secondary DCR corrected to 20 °C | | | Ω |
| Turns ratio, low-level test | | | V/V |
| Ratio uncertainty | | | % |
| Polarity / phase | | | |

Copper temperature correction may use `R(T)=R20[1+0.00393(T−20 °C)]` only as an explicit assumption until winding material/conductivity is confirmed. Record raw measured resistance as well as corrected value.

## D. Magnetizing and leakage inductance

Record instrument frequency, AC test voltage, winding configuration and measured phase/Q. Lm is level- and frequency-dependent for a real core; do not record one number without conditions.

| Configuration | Test frequency | Test voltage | Lm primary-referred | Q / phase | Uncertainty | Notes |
|---|---:|---:|---:|---:|---:|---|
| 1:16, secondary open | | | | | | |
| 1:16, secondary shorted (leakage) | | | | | | |
| 1:32, secondary open | | | | | | |
| 1:32, secondary shorted (leakage) | | | | | | |

Suggested characterization points: 20 Hz, 100 Hz, 1 kHz and 10 kHz, subject to LCR meter accuracy and fixture correction. Repeat at several low primary drive levels and report any level dependence. These are test suggestions, not approved acceptance criteria.

## E. Capacitance and insulation characterization

| Measurement | Test frequency / method | Result | Uncertainty | Notes |
|---|---|---:|---:|---|
| Primary winding self-capacitance | | | | |
| Secondary winding self-capacitance | | | | |
| Primary-to-secondary capacitance | | | | |
| Primary-to-can/core capacitance | | | | |
| Secondary-to-can/core capacitance | | | | |
| Insulation resistance / test voltage | | | | |
| Dielectric test, if authorized by manufacturer procedure | | | | |

Do not apply a hipot or insulation test voltage without the manufacturer's permitted test conditions and a qualified procedure. This sheet does not authorize destructive or high-voltage tests.

## F. Corrected complete-MM-interface secondary loads

The following E96 arrangements are the current analytical candidates. The 47 kΩ MM termination is removed where indicated. The interface also includes 1 MΩ grid return behind 2.2 µF coupling, 50 pF fixed shunt and 31.24 pF E88CC input-capacitance estimate.

| Ratio | Nominal cartridge load | External secondary network |
|---|---:|---|
| 1:16 | 40 Ω | 12.1 kΩ ∥ 47 kΩ |
| 1:16 | 100 Ω | 59 kΩ ∥ 47 kΩ |
| 1:16 | 500 Ω | 147 kΩ; 47 kΩ removed |
| 1:32 | 40 Ω | 402 kΩ ∥ 47 kΩ |
| 1:32 | 100 Ω | 116 kΩ; 47 kΩ removed |
| 1:32 | 500 Ω | 1.24 MΩ; 47 kΩ removed |

The DL-103 40 Ω settings are characterization-only; they violate the manufacturer's ≥100 Ω recommended load. The 100 Ω and 500 Ω labels are nominal 1 kHz targets, not broadband resistive impedance guarantees.

## G. Loaded frequency-response matrix

Use cartridge-source resistance proxies of 7 Ω (Quintet Red) and 40 Ω (DL-103), in series with the primary. Record actual generator/source resistance and fixture residuals.

Suggested frequency points: 10, 20, 30, 50, 100, 200, 500, 1 kHz, 2 kHz, 5 kHz, 10 kHz, 20 kHz, 50 kHz and 100 kHz. Record gain relative to 1 kHz, phase and THD at each point.

| Ratio | Source R | Load target | Source level | Frequency | Gain relative 1 kHz (dB) | Phase (°) | THD (%) | Notes |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| | | | | | | | | |
| | | | | | | | | |
| | | | | | | | | |

Repeat for all six load networks and both cartridge-source proxies. Include the 1:16 open-secondary condition to compare with the manufacturer's published 10 Hz–100 kHz ±1 dB test condition; do not treat it as equivalent to the loaded test.

## H. Level-dependence / core behavior

Use a documented low-voltage drive sequence. Suggested primary RMS levels: 0.3 mV, 1 mV, 3 mV and 10 mV at 1 kHz, then repeat selected low-frequency points (20 Hz, 30 Hz, 50 Hz) at levels that remain within the fixture/analyzer's linear range. Do not extrapolate from small-signal Lm to high-level core behavior without data.

| Ratio | Load | Source R | Frequency | Primary level (mV RMS) | Secondary level (mV RMS) | Gain change (dB) | THD (%) | Waveform / clipping notes |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| | | | | | | | | |
| | | | | | | | | |
| | | | | | | | | |

## I. Calculated comparison values (not acceptance limits)

The current first-order complete-interface model requires the following primary-referred Lm for no more than 1.00 dB additional loss at 20 Hz:

| Cartridge | Ratio | Load | Required Lm |
|---|---:|---:|---:|
| DL-103* | 1:16 | 40 Ω | 0.310750 H |
| DL-103 | 1:16 | 100 Ω | 0.459896 H |
| DL-103 | 1:16 | 500 Ω | 0.600576 H |
| DL-103* | 1:32 | 40 Ω | 0.312730 H |
| DL-103 | 1:32 | 100 Ω | 0.451833 H |
| DL-103 | 1:32 | 500 Ω | 0.587276 H |
| Quintet Red | 1:16 | 40 Ω | 0.109695 H |
| Quintet Red | 1:16 | 100 Ω | 0.123876 H |
| Quintet Red | 1:16 | 500 Ω | 0.132218 H |
| Quintet Red | 1:32 | 40 Ω | 0.097505 H |
| Quintet Red | 1:32 | 100 Ω | 0.107858 H |
| Quintet Red | 1:32 | 500 Ω | 0.114142 H |

*DL-103 40 Ω rows are characterization only, not acceptable operating settings. These are model-derived comparison thresholds, not transformer specifications or gate acceptance criteria.

## J. Review and disposition

| Review item | Result / reference |
|---|---|
| Raw data completeness and hashes checked | |
| Instrument calibration / fixture correction checked | |
| DCR temperature correction reviewed | |
| Turns ratio / polarity reviewed | |
| Lm / leakage measurement conditions reviewed | |
| Loaded response compared with model | |
| 20 Hz response margin reviewed for every load | |
| High-frequency resonance / capacitance reviewed | |
| Level dependence / distortion reviewed | |
| Grounding / shielding / magnetic placement reviewed | |
| Reviewer / date | |
| Open discrepancies | |
| Recommended follow-on | |

**Do not mark G2 passed from this sheet alone.** The gate requires the actual measured transformer response, the complete phono-chain calculations, safety review where applicable, and explicit user approval of the evidence package.


## K. Critical-review supplemental records — 2026-12-02

### Individual primary winding checks before 1:32 paralleling

| Measurement | Primary winding A | Primary winding B | Combined 1:32 |
|---|---:|---:|---:|
| DCR at measured temperature (Ω) | | | |
| DCR corrected to 20 °C (Ω) | | | |
| Measurement uncertainty (Ω) | | | |
| Terminal pair / pin mapping | | | |
| Phase/polarity verified against drawing | | | |

Record the manufacturer's terminal drawing reference and an independent continuity/phase check. Do not parallel the windings until polarity is confirmed. Record the measured DCR mismatch and investigate unexpected asymmetry before proceeding.

### Absolute transfer and primary-terminal voltage

| Ratio | Source proxy | Load | Frequency | Generator open-circuit voltage | Source + fixture resistance | Primary-terminal voltage | Secondary voltage | Absolute gain (dB) | Relative gain to 1 kHz (dB) | Phase (°) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| | | | | | | | | | | |
| | | | | | | | | | | |

Use primary-terminal voltage, not generator open-circuit voltage, for V/f and core-flux comparisons. Retain both absolute transfer and normalized response.

### Low-frequency level and V/f record

| Ratio | Load | Frequency (Hz) | Primary-terminal voltage (mV RMS) | V/f (mV/Hz) | Secondary voltage | THD (%) | Gain compression (dB) | Notes / stop condition |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| | | | | | | | | |
| | | | | | | | | |

Do not copy the same voltage level from 1 kHz to 20 Hz or 10 Hz. Establish a conservative V/f envelope before increasing low-frequency level. The suggested 1 kHz levels in Section H are not low-frequency voltage prescriptions.

### Measurement uncertainty budget

| Contributor | Distribution / basis | Standard uncertainty | Sensitivity coefficient | Contribution | Notes |
|---|---|---:|---:|---:|---|
| Analyzer magnitude / phase | | | | | |
| Generator/source resistance | | | | | |
| Fixture residuals | | | | | |
| Load resistors | | | | | |
| Fixture / input capacitance | | | | | |
| Temperature | | | | | |
| Repeatability / reconnection | | | | | |
| Other | | | | | |
| Combined standard uncertainty | | | | | |
| Expanded uncertainty and coverage factor | | | | | |

State the uncertainty of the measured 20 Hz relative response separately from the calculated Lm threshold. If using the 1 dB analytical screen for comparison, do not omit uncertainty or describe a borderline nominal result as a robust pass.

**Scope:** these additions are recordkeeping improvements only. They do not authorize mains/HV work or unapproved insulation testing and do not change any approved requirement or decision.
