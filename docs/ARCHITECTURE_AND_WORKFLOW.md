# Architecture and Development Workflow

## Functional block view

```text
LINE INPUTS -----------------------------+
                                         |
PHONO MM -> MM LOW-NOISE/RIAA ------------+--> INPUT SELECTOR
                                         |          |
PHONO MC -> MC GAIN (SUT or active) ------+          v
                                               VOLUME CONTROL
BLUETOOTH / DIGITAL RECEIVER ---------------------->|
                                                    v
                                           TONE CONTROL / DIRECT
                                                    |
                                      +-------------+-------------+
                                      |                           |
                               RCA TUBE OUTPUT              XLR TRUE-BALANCED
                                      |                     TUBE/TRANSFORMER
                                      |                           |
                                 RCA L/R                      XLR L/R
```

This is a functional placeholder, not a circuit schematic. Signal routing, gain distribution, muting location and grounding are unresolved.

## Power domains (to be designed)

- Mains input, fuse, switch and safety earth.
- Isolated high-voltage transformer secondary and tube rectifier B+.
- Separate filtered B+ branches for sensitive PHONO and other stages.
- Heater supply (AC/DC decision pending).
- Low-voltage control/relay supply.
- Bluetooth/digital module supply, with noise isolation and physical segregation.

## Architecture comparisons

| Subsystem | Candidate A | Candidate B | Required comparison |
|---|---|---|---|
| Volume | Motorized precision potentiometer | Relay-switched resistor attenuator | Tracking, noise, distortion, remote behavior, switching transients, reliability |
| MC | Step-up transformer | Active low-noise tube stage | Cartridge match, noise, gain, overload, bandwidth, hum, cost |
| XLR | Active differential tube output | Balanced output transformer | Symmetry, CMRR, output impedance, headroom, bandwidth, cost |
| RCA/XLR | Separate output stages (preferred first) | Shared output buffer | Interaction, complexity, performance, power |
| Heater | AC | DC | Hum, H-K voltage, heat, supply complexity |
| PHONO B+ | Shared rectifier + dedicated filter branch | Dedicated rectifier/supply | Ripple, coupling, cost, transformer loading |

No candidate is selected by this table. Selection requires calculations, simulations and a decision record.

## Review gates

| Gate | Scope | Exit evidence |
|---|---|---|
| G0 | Requirements closure | Approved requirements matrix and measurement definitions |
| G1 | System architecture | Block diagram, interface/gain budget, power budget, approved decisions |
| G2 | PHONO MM/MC | Loading, gain/noise/headroom calculations, RIAA response and tolerance analysis |
| G3 | Line/control/tone | Gain structure, volume comparison, tone curves and DIRECT bypass verification |
| G4 | Outputs | RCA and true-balanced XLR topology, impedance/headroom/CMRR analysis |
| G5 | Power | Transformer/rectifier/filter/heater calculations, ripple and startup analysis |
| G6 | Safety/EMC/mechanics | Qualified safety review, grounding/current-loop plan, thermal and layout review |
| G7 | Integration | Complete schematic, BOM, model provenance and interface review |
| G8 | Simulation verification | Reproducible test plan, logs, plots, raw data, tolerance/worst-case evidence |
| G9 | Design release | Reviewed design package and explicit approval |
| G10 | Prototype and commissioning | Actual build records, safe commissioning procedure and instrumented measurements |
| G11 | Final validation | Measured performance against approved conditions; deviations and sign-off |

A gate may be reopened if new evidence invalidates an earlier decision. Drafting a document is not sufficient to pass a gate.
