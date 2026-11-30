# G2 — Passive N1 RIAA Network Resistor-Noise Screen

**Revision:** 0.1  
**Status:** Analytical noise-source calculation; proposal only  
**Recorded:** 2026-11-30T22:40:34+02:00 (Europe/Vilnius; Git commit timestamp)  
**Gate:** G2 PHONO MM/MC

## 1. Objective and scope

Calculate the thermal-noise contribution of the passive N1 RIAA network resistors and the 1 MΩ ECC83S grid-return resistor, referred to the phono output after the ECC83S post-RIAA gain stage and final cathode follower.

The modeled resistor sources are:
- R1 = 10.2 kΩ series resistor.
- R2 = 806 Ω shunt resistor in parallel with C2.
- Rgrid = 1 MΩ ECC83S post-RIAA grid-return resistor.

The 90 Ω E88CC follower output resistance is included as a noiseless source termination to establish loading. Its tube noise is excluded. Capacitors are ideal.

## 2. Nodal model

Four nodes are used:
- A: after the 22 µF RIAA input coupling capacitor and before R1.
- B: junction of R1, C1 branch and 2.2 µF output coupling capacitor.
- D: junction of C1 and the R2 || C2 branch.
- C: ECC83S grid node, loaded by 1 MΩ || 170 pF.

The network values are R1=10.2 kΩ, R2=806 Ω, C1=293 nF, C2=100 nF, input coupling=22 µF, output coupling=2.2 µF, and grid load=1 MΩ || 170 pF.

Each resistor is represented by its uncorrelated Norton current-noise source, with PSD 4kT/R. A complex 4×4 nodal solve transfers each source to the ECC83S grid. The output is then propagated through the ECC83S post-RIAA gain stage and final follower using the small-signal transfer from the full-chain AC model.

The calculation integrates 20 Hz–20 kHz at 293.15 K.

## 3. Results

All values are RMS phono-output noise over 20 Hz–20 kHz.

| Noise source | Phono-output noise |
|---|---:|
| R1 = 10.2 kΩ | 7.678 µV |
| R2 = 806 Ω | 12.030 µV |
| ECC83S grid return = 1 MΩ | 0.868 µV |
| **RSS total** | **14.298 µV** |

Referred to the E88CC input grid using the full-chain 1 kHz gain of 41.412 dB, the N1 resistor contribution is approximately **0.122 µV RMS**.

Independent cross-check: the driving-point Thevenin impedance at the ECC83S grid is calculated with all network resistors and the 90 Ω source termination. Applying 4kT Re{Zth} and subtracting the 90 Ω termination's own thermal-noise contribution reproduces the R1/R2/Rgrid superposition result. The output-noise integration agrees to numerical precision.

## 4. Combined known passive input and RIAA noise

Combining this N1 resistor noise with the previously calculated cartridge/input resistor noise gives:

| Total cartridge capacitance | Input passive-network noise | N1 resistor noise | Combined known passive noise |
|---:|---:|---:|---:|
| 150 pF | 84.197 µV | 14.298 µV | 85.403 µV |
| 200 pF | 85.547 µV | 14.298 µV | 86.733 µV |
| 250 pF | 86.355 µV | 14.298 µV | 87.531 µV |
| 300 pF | 86.807 µV | 14.298 µV | 87.977 µV |

These combined values include only the cartridge winding, 49.3 kΩ input load, 1 MΩ E88CC grid resistor, R1, R2 and the 1 MΩ ECC83S grid-return resistor. They are not complete phono-stage noise figures.

## 5. Limitations and required follow-on

- E88CC/ECC83S tube noise is omitted. The DC Koren models do not provide tube-noise spectra.
- Noise from the 90 Ω E88CC follower output impedance is omitted; it is not treated as a physical thermal resistor.
- Other resistor noise, including the first-stage plate/cathode resistors, follower cathode resistor, ECC83S plate/cathode resistors and line-stage resistors, is omitted.
- Heater hum, B+ ripple, grounding pickup, microphonics and layout coupling are omitted.
- No S/N requirement or measurement bandwidth/weighting has been approved.
- No SPICE simulation or physical measurement was performed.

Next: establish a defensible tube-noise model, add remaining stage resistor noise, and integrate the complete output-noise spectrum before assessing PHONO S/N. No circuit value or noise target is approved; G2 remains open.
