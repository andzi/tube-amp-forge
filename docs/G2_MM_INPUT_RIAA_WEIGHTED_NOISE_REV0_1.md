# G2 — RIAA-Weighted MM Input Passive-Network Noise Screen

**Revision:** 0.1  
**Status:** Analytical noise-source calculation; proposal only  
**Recorded:** 2026-11-30T22:38:27+02:00 (Europe/Vilnius; Git commit timestamp)  
**Gate:** G2 PHONO MM/MC

## 1. Objective

Calculate the contribution of the MM cartridge and input passive-network resistors to phono-output noise after the candidate's frequency-dependent RIAA response. This improves on the earlier flat-band input-node noise estimate by applying the integrated small-signal transfer from the E88CC input grid to the phono output.

## 2. Included sources and assumptions

| Parameter | Value |
|---|---:|
| Temperature | 293.15 K |
| Cartridge source | 1.300 kΩ series resistance + 0.700 H |
| Connector load resistor | 49.3 kΩ |
| Connector fixed capacitance | 50 pF |
| External cable capacitance | Set for 150–300 pF total |
| Input coupling capacitor | 2.2 µF |
| E88CC grid return | 1.00 MΩ |
| E88CC Miller capacitance | 31.233 pF JJ-typical estimate or 49.918 pF Koren estimate |
| Integration bandwidth | 20 Hz–20 kHz |
| Frequency points | 300,001 logarithmically spaced |

The model includes only the cartridge winding resistance, 49.3 kΩ load resistor and 1 MΩ grid resistor as noise sources. The connector/cable capacitance and Miller capacitance are ideal and noiseless. The full-chain small-signal transfer is imported from analysis/phono/mm_full_chain_ac_response.py, which uses the corrected loaded-node RIAA reference plane and a nominal Koren-derived gm/rp set.

## 3. Calculation method

The connector node and E88CC grid node are solved as a two-node admittance network. The three uncorrelated resistor noise sources are represented as Norton current sources and transferred to the grid node through the inverse 2×2 nodal admittance matrix.

The grid-node noise spectrum is then multiplied by the squared magnitude of the complete small-signal transfer from the E88CC grid to the phono output and integrated from 20 Hz to 20 kHz. The resulting output noise is also referred to the E88CC grid using the 1 kHz small-signal gain of 41.412 dB.

Independent cross-check: with all voltage sources shorted, the passive network's Thevenin impedance at the grid is calculated and the fluctuation-dissipation relation is applied:

\[
S_v(f)=4kT\,\Re\{Z_{th}(f)\}
\]

The superposition result and equilibrium result agree to numerical precision.

## 4. Results

All noise figures are RMS, output-referred over 20 Hz–20 kHz.

| Total cartridge capacitance | Cartridge winding | 49.3 kΩ load | 1 MΩ grid leak | Total phono-output noise | Equivalent input noise referred to G1 at 1 kHz |
|---:|---:|---:|---:|---:|---:|
| 150 pF | 48.56 µV | 67.14 µV | 14.97 µV | 84.20 µV | 0.716 µV |
| 200 pF | 48.76 µV | 68.61 µV | 15.30 µV | 85.55 µV | 0.727 µV |
| 250 pF | 48.95 µV | 69.44 µV | 15.48 µV | 86.36 µV | 0.734 µV |
| 300 pF | 49.13 µV | 69.85 µV | 15.57 µV | 86.81 µV | 0.738 µV |

The 49.3 kΩ loading resistor is the largest of the three included contributions. The total output noise rises by approximately 3.1% between 150 pF and 300 pF total cartridge capacitance in this model.

The two Miller-capacitance estimates produce essentially identical noise results when the external cable capacitance is adjusted to maintain the same total cartridge capacitance. The maximum relative difference between the resistor-superposition and equilibrium checks is below numerical integration precision.

## 5. Interpretation

- This is the RIAA-weighted noise contribution from the cartridge and the three specified input resistors only.
- It is not a complete MM-stage noise prediction. E88CC tube noise, cathode/plate resistors, RIAA network resistor noise, ECC83S noise, final follower noise, line-stage noise, heater hum, B+ ripple, microphonics and grounding pickup are omitted.
- The result is not an S/N acceptance result. The cartridge's 5.5 mV output-rating termination is not reinterpreted, and no PHONO noise or S/N requirement has been approved.
- The 49.3 kΩ load resistor is an unavoidable noise contributor if the representative 47 kΩ cartridge loading is retained. Changing it changes cartridge loading and must be treated as a separate design trade-off.
- The result depends on the nominal Koren-derived stage transfer and the constant first-order Miller approximation. Tube model validation and tolerance analysis remain open.

## 6. Next required work

1. Add thermal noise from the N1 RIAA resistors using the same full-chain transfer.
2. Establish a defensible E88CC and ECC83S tube-noise model or source measurements; the DC Koren model does not provide noise.
3. Add supply hum/ripple and physical coupling only when a defined supply/layout model or measured evidence exists.
4. Integrate the complete output-noise spectrum and compare with a user-approved PHONO S/N test condition.

No tube, loading value, circuit value or noise target is approved by this screen. G2 remains open.
