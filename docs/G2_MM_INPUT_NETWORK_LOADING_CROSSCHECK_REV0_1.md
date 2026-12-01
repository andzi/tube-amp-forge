# G2 — Explicit MM Input-Network Loading Model Cross-Check

**Revision:** 0.1  
**Recorded:** 2026-12-01T16:03:15+02:00 (Europe/Vilnius)  
**Status:** Linear small-signal analytical cross-check  
**Gate:** G2 PHONO MM/MC — OPEN  
**Calculation:** analysis/phono/mm_input_network_loading_crosscheck.py

## 1. Objective

Check whether the existing Ortofon 2M Red loading calculation, which represents the preamplifier input as 47 kΩ in parallel with a single total capacitance, is sufficiently accurate for the actual candidate input topology.

The explicit network includes the input resistor, fixed shunt capacitance, grid coupling capacitor, grid-return resistor and estimated E88CC Miller capacitance. The calculation compares the cartridge-open-circuit-to-grid transfer against the existing single-shunt-capacitance approximation.

## 2. Inputs and evidence

| Input | Value | Classification |
|---|---:|---|
| Cartridge series resistance | 1.3 kΩ | Ortofon 2M Red nominal model input, as recorded in prior G2 analysis |
| Cartridge series inductance | 700 mH | Ortofon 2M Red nominal model input, as recorded in prior G2 analysis |
| Input resistor | 49.3 kΩ | Candidate netlist |
| Fixed input shunt capacitance | 50 pF | Candidate netlist assumption; not measured |
| Grid coupling capacitor | 2.2 µF | Candidate netlist |
| Grid return | 1 MΩ | Candidate netlist |
| JJ E88CC Cgk / Cga | 3.1 / 1.4 pF | JJ manufacturer typical values |
| Koren Cgk / Cga | 3.7 / 2.3 pF | Third-party model parameters; not validated JJ AC data |
| Input-stage gain magnitude | 19.1 V/V | Existing candidate small-signal gain estimate |
| Total cartridge capacitance cases | 150, 200, 250, 300 pF | Existing Ortofon loading study cases |

The Miller estimate is Cm = Cgk + Cga*(1 + |Av|), appropriate to the common-cathode input triode. This gives 31.24 pF using JJ typical capacitances and 49.93 pF using Koren parameters. Adding the candidate netlist's 50 pF fixed shunt gives 81.24 pF and 99.93 pF respectively.

External cable capacitance is set in each case so that fixed shunt + Miller estimate + external cable capacitance equals the selected total cartridge capacitance. This is a parametric comparison, not a claim about a particular tonearm cable.

## 3. Explicit network equations

At angular frequency w = 2*pi*f:

- Cartridge source: Zs = 1300 + j*w*0.700
- Grid node: Zg = 1 / (1/1e6 + j*w*Cm)
- Coupling capacitor: Zc = 1 / (j*w*2.2e-6)
- Input-node admittance: Yin = 1/49300 + j*w*(50pF + Cexternal) + 1/(Zc + Zg)
- Input impedance: Zin = 1/Yin
- Cartridge-to-grid transfer: Hexact = [Zin/(Zs + Zin)] * [Zg/(Zc + Zg)]

The simplified comparator is the existing model:

Hsimple = ZL/(Zs + ZL), where ZL = 47 kΩ || 1/(j*w*Ctotal).

Both responses are normalized to their own 1 kHz magnitude. This isolates response-shape differences from the small absolute transfer-level difference.

## 4. Results

| Capacitance basis | Total pF | External cable pF | Exact peak frequency | Exact peak vs 1 kHz | Exact 20 kHz vs 1 kHz | Max absolute shape difference |
|---|---:|---:|---:|---:|---:|---:|
| JJ typical | 150 | 68.76 | 58.4 Hz* | +0.0020 dB | −5.7761 dB | 0.00286 dB |
| JJ typical | 200 | 118.76 | 6.120 kHz | +0.1706 dB | −6.7866 dB | 0.00285 dB |
| JJ typical | 250 | 168.76 | 7.273 kHz | +0.5667 dB | −8.0267 dB | 0.00283 dB |
| JJ typical | 300 | 218.76 | 7.538 kHz | +0.9927 dB | −9.3027 dB | 0.00282 dB |
| Koren | 150 | 50.07 | 58.4 Hz* | +0.0020 dB | −5.7761 dB | 0.00285 dB |
| Koren | 200 | 100.07 | 6.119 kHz | +0.1706 dB | −6.7865 dB | 0.00284 dB |
| Koren | 250 | 150.07 | 7.274 kHz | +0.5667 dB | −8.0267 dB | 0.00283 dB |
| Koren | 300 | 200.07 | 7.538 kHz | +0.9927 dB | −9.3026 dB | 0.00281 dB |

*At 150 pF the response is monotonically decreasing over the 20 Hz–20 kHz interval; the reported 58.4 Hz point is the numerical maximum of a very shallow low-frequency plateau, not a resonance.

Across all eight cases, the maximum difference between the normalized explicit-network and simplified-model response is below 0.003 dB over 20 Hz–20 kHz. At 20 kHz the difference is approximately 0.001–0.003 dB.

## 5. Cross-check and interpretation

1. The input resistor and grid-return resistor combine to approximately 46.99 kΩ at low frequency when the coupling capacitor is effectively a short; this is consistent with the simplified 47 kΩ comparator.
2. The 2.2 µF coupling capacitor's reactance at 20 Hz is approximately 3.62 kΩ. The explicit divider includes its effect and the 1 MΩ grid return; the resulting normalized response-shape difference remains below 0.003 dB in the tested cases.
3. The explicit network therefore supports the use of the existing 47 kΩ / total-capacitance approximation for this 2M Red linear loading screen. The simpler model is not materially optimistic or pessimistic within the stated conditions.
4. The JJ-typical and Koren Miller estimates lead to nearly identical total-response results after the external cable capacitance is adjusted to the same total capacitance. This does not resolve which estimate represents a physical production tube.

## 6. Limitations

- Miller capacitance is a fixed small-signal estimate at |Av| = 19.1; tube capacitance variation with operating point, signal level and frequency is omitted.
- The JJ capacitances are typical values without specified production tolerances; Koren capacitances are third-party model values and are not validated JJ AC data.
- The 50 pF fixed parasitic allowance is not measured. Relay, PCB, connector, socket and wiring contributions are not separately extracted.
- Cartridge source is the same lumped 1.3 kΩ / 700 mH series model; mechanical/electromechanical behavior and frequency-dependent coil loss are omitted.
- This is an analytical linear network calculation, not LTspice, a full nonlinear tube simulation or physical measurement.

## 7. Engineering disposition

The existing simplified MM cartridge-loading model is adequate for the present response-shape screen under the stated candidate input network. The open design issue is not the 49.3 kΩ / 1 MΩ / 2.2 µF network approximation; it is the unmeasured actual preamplifier capacitance and the unknown external tonearm/interconnect capacitance. PH-002 remains unapproved.

**Classification:** candidate netlist values; JJ typical capacitance specification; unvalidated model capacitance; analytical complex-impedance calculation; engineering judgment. No input capacitance, component value or circuit is approved.
