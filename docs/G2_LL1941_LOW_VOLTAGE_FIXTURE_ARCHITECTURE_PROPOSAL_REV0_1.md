# G2 — LL1941 low-voltage characterization fixture architecture

**Revision:** 0.1  
**Recorded:** 2026-12-02  
**Status:** Instrument-agnostic fixture proposal; no hardware built or tested  
**Gate:** G2 PHONO MM/MC — OPEN  
**Related records:** docs/G2_LL1941_BENCH_CHARACTERIZATION_PROTOCOL_PROPOSAL_REV0_1.md, docs/G2_LL1941_BENCH_DATA_SHEET_TEMPLATE_REV0_1.md, docs/G2_LL1941_CRITICAL_BENCH_EVIDENCE_REVIEW_REV0_1.md

## 1. Objective and boundary

Define a reproducible low-voltage fixture architecture capable of measuring the actual LL1941 in the prescribed 1:16 and 1:32 connections, with the corrected E96 secondary networks and 7 Ω / 40 Ω resistive source proxies.

This is a measurement-fixture design proposal only. It is not a preamplifier circuit, does not involve mains or B+ and does not authorize live servicing. No physical fixture, instrument or transformer has been inspected or tested.

## 2. Required measurement functions

The fixture shall support:

1. Individual winding continuity, polarity/phase and DCR checks before connection.
2. Low-level turns-ratio measurement for each prescribed connection.
3. Primary-referred open-secondary complex impedance and Lm characterization over the instrument's valid range.
4. Leakage-inductance measurement with an explicitly defined shorted winding.
5. Secondary loading using the corrected 1:16 and 1:32 E96 networks.
6. Simultaneous primary and secondary complex-voltage measurement for loaded transfer magnitude and phase.
7. Low-level frequency sweeps and controlled V/f level sweeps.
8. Raw-data export and fixture open/short/load correction.

## 3. Functional architecture

    Isolated low-distortion generator
                  |
         low-output-Z driver
                  |
       selectable measured Rs (7 / 40 Ω)
                  |
          primary voltage sense
                  |
        LL1941 primary connection
             (1:16 or 1:32)
                  |
           LL1941 secondary
                  |
       selectable measured E96 load
       + complete MM interface network
                  |
          secondary voltage sense
                  |
           high-Z analyzer input

    Separate low-voltage metrology:
    4-wire DMM -> winding DCR
    LCR / impedance analyzer -> complex Z, Lm, leakage, capacitance
    2-channel FRA / lock-in -> complex Vsecondary / Vprimary, phase, THD

The transformer connections should initially be made with documented hardwired jumpers or a keyed fixture harness, not an unverified rotary switch. A connection change must be made only with the source disabled and the fixture at zero signal. The wiring drawing must be checked against the exact manufacturer terminal diagram before the first energization.

## 4. Source-impedance emulation

The model uses a resistive source proxy of 7 Ω for Quintet Red and 40 Ω for DL-103, in addition to the LL1941 primary winding DCR. The fixture therefore needs a driver whose measured output impedance is low and stable enough that a series resistor can set the desired external source resistance.

Rseries = Rtarget − Rout,measured

Measure Rout at the transformer primary reference plane over the relevant frequency range. Select and measure the series resistor using a four-terminal method where practical. Do not assume a generator's nominal 50 Ω output can directly emulate either 7 Ω or 40 Ω. The source resistor and the primary winding DCR are distinct terms and must not be double-counted.

Record both generator open-circuit voltage and actual voltage across the primary terminals. The latter is the V/f reference for core-flux control.

## 5. Primary connection and winding verification

- 1:16: primary windings in series; secondary windings in series.
- 1:32: primary windings in parallel; secondary windings in series.

Before any parallel-primary connection:
- measure each primary winding's DCR separately;
- verify polarity/phase using the manufacturer drawing and a low-level continuity/phase test;
- record mismatch and investigate unexpected asymmetry;
- confirm no unintended short or cross-connection;
- only then connect the parallel configuration and measure combined DCR.

Never infer polarity from lead colour. Record terminal mapping and fixture wiring revision for each configuration.

## 6. Secondary load module

Implement measured resistor networks, with short low-capacitance wiring and a documented reference plane:

| Ratio | Nominal cartridge load | External network |
|---|---:|---|
| 1:16 | 40 Ω | 12.1 kΩ ∥ 47 kΩ |
| 1:16 | 100 Ω | 59 kΩ ∥ 47 kΩ |
| 1:16 | 500 Ω | 147 kΩ; 47 kΩ removed |
| 1:32 | 40 Ω | 402 kΩ ∥ 47 kΩ |
| 1:32 | 100 Ω | 116 kΩ; 47 kΩ removed |
| 1:32 | 500 Ω | 1.24 MΩ; 47 kΩ removed |

The complete MM interface must also include the 1 MΩ grid-return branch behind 2.2 µF, the 50 pF fixed shunt and the 31.24 pF estimated E88CC input capacitance used by the current model. Replace estimates with measured or defensibly bounded values when the actual input stage and fixture are available. Record the instrument input resistance and capacitance because the measurement instrument is part of the secondary load.

The DL-103 40 Ω case is optional characterization only and must not be reported as a compliant operating load. DL-103 operating comparisons use at least 100 Ω. Quintet Red may be evaluated at 40/100/500 Ω under the cited cartridge loading recommendation.

## 7. Metrology and measurement reference planes

### 7.1 DCR and winding checks

Use a four-wire/Kelvin DMM or equivalent low-current method. Record each individual winding, series/parallel combination, ambient/winding temperature, measurement current and uncertainty. Avoid test current that appreciably heats the winding.

### 7.2 Complex impedance and inductance

Use an LCR meter or impedance analyzer that can report raw complex impedance and phase at the selected frequencies. Record series/parallel equivalent mode, test frequency, test voltage, fixture correction, open/short compensation and instrument uncertainty. Do not accept a displayed L value without its underlying impedance and conditions.

### 7.3 Transfer function

Use a two-channel simultaneous analyzer or calibrated frequency-response system with adequate magnitude and phase accuracy over 10 Hz–100 kHz. Both channels must have documented input resistance and capacitance. Use high-impedance, low-capacitance sensing; account for probe loading in the secondary network. Preserve:
- complex primary-terminal voltage;
- complex secondary-terminal voltage;
- absolute transfer magnitude and phase;
- transfer normalized to 1 kHz;
- THD and noise floor where valid;
- generator open-circuit voltage and source impedance.

For the nominally open-secondary comparison, the analyzer input still loads the winding. Record its input R/C and demonstrate that this loading is negligible for the comparison or correct for it.

### 7.4 Fixture correction

Provide accessible reference points for open, short and known-load calibration at the transformer connection plane. Record cable identity/length and fixture revision. De-embed only using a documented, repeatable calibration method; retain raw and corrected data. Do not smooth resonances or replace raw phase data with magnitude-only plots.

## 8. Level control and core-flux discipline

For sinusoidal excitation in the linear region, core flux is proportional to primary winding voltage divided by frequency. A constant primary voltage at 20 Hz creates approximately 50 times the flux of the same voltage at 1 kHz; at 10 Hz the ratio is approximately 100.

The fixture/controller shall:
- monitor actual primary-terminal RMS voltage;
- calculate and log V/f for every point;
- start at a conservative low V/f;
- increase level only in controlled steps;
- stop on gain compression, waveform distortion, abnormal current or instability;
- avoid reusing 1 kHz voltage settings at low frequency.

No universal safe voltage or saturation limit is specified without the actual transformer data and test conditions. The competent test engineer must set the initial conservative envelope.

## 9. Minimum test matrix

For each ratio, measure both source proxies at the 100 Ω and 500 Ω networks. Additionally measure the Quintet Red 7 Ω source proxy at 40 Ω. This gives ten principal ratio/source/load combinations across both ratios:

| Ratio | Source proxy | Loads |
|---|---:|---|
| 1:16 | 7 Ω | 40 / 100 / 500 Ω |
| 1:16 | 40 Ω | 100 / 500 Ω |
| 1:32 | 7 Ω | 40 / 100 / 500 Ω |
| 1:32 | 40 Ω | 100 / 500 Ω |

The DL-103 40 Ω network may be measured as a separate characterization-only point if useful, but it is excluded from operating-candidate comparisons. Also measure each ratio's open-secondary response with the lowest practical instrument loading.

## 10. Data and acceptance boundary

Store raw complex data in machine-readable CSV or the analyzer's native format, with instrument setup files, calibration data, processing scripts, plots and hashes. The data sheet must identify the transformer specimen and fixture revision.

The 1.00 dB/20 Hz Lm table remains a first-order analytical comparison threshold for incremental shunt-Lm loss. It is not an approved PHONO response requirement. The 0.5 dB sensitivity study is not an acceptance limit. The actual loaded complex response, level dependence, uncertainty and cartridge loading are the primary engineering evidence. One specimen does not establish production spread.

## 11. Unresolved fixture inputs

The following cannot be responsibly frozen from repository information alone:
- the Lundahl R101123 datasheet provides a component-side pin-layout and separate 1:16 / 1:32 connection drawings. Its application grounding instructions differ by ratio: 1:16 uses the primary centre tap; 1:32 uses the primary cold side. For an unbalanced phono input the datasheet specifies pins 9 and 8 to input ground; it also gives a separate coax-cartridge grounding note for the 1:16 connection. Transcribe the actual terminal wiring from the drawing and independently check it before energization; do not infer pin functions from lead colours;
- available generator, driver, analyzer and LCR/DMM models and calibration status;
- actual fixture and cable capacitance;
- actual final MM input capacitance and grounding arrangement;
- required measurement uncertainty and instrument noise floor;
- physical LL1941 specimen identity and condition.

No exact part numbers or component ratings are selected in this proposal. Once instrument models are known, the source-driver stability, noise, output impedance, isolation, common-mode range, input loading and calibration method can be checked against the required measurement envelope.

## 12. Safety and status

This is a low-voltage passive transformer fixture only. Use a competent test engineer, isolated source, appropriately rated instrumentation and an independently reviewed grounding arrangement. Never defeat protective earth. Do not connect this fixture to mains or a powered preamplifier. No hipot or insulation test is authorized by this document.

**Status:** architecture proposed; no fixture built, simulated or measured. The next design step is to map the actual instrument inventory to these functional requirements and complete the terminal-specific wiring drawing after checking the manufacturer datasheet. G2 remains OPEN.


## 13. Manufacturer drawing and grounding reference

The primary source is the Lundahl LL1941 datasheet, document R101123, one page, manufacturer PDF: https://www.lundahltransformers.com/wp-content/uploads/datasheets/1941.pdf

The datasheet provides the pin layout viewed from the component side, the two winding connection drawings, per-winding static resistances and the published 1:16 response condition. It states that the cartridge is grounded through the primary centre tap in the serial-serial 1:16 connection and through the primary “cold” in the parallel-serial 1:32 connection. It also specifies the unbalanced phono-input grounding connection and a distinct coax-cartridge grounding note for 1:16.

These are connection-specific manufacturer instructions. Do not transplant the grounding arrangement from one ratio to the other. The terminal-specific fixture drawing must reproduce the relevant manufacturer diagram and receive an independent continuity/phase/grounding check before any signal is applied. This document intentionally does not substitute a guessed pin-by-pin wiring list for the manufacturer's drawing.
