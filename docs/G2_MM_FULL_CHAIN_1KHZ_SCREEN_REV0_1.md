# G2 — Integrated MM Phono Chain 1 kHz Nonlinear Screen

**Revision:** 0.1  
**Status:** Preliminary quasi-static Koren-model calculation; proposal only  
**Recorded:** 2026-11-30T22:33:00+02:00 (Europe/Vilnius; Git commit timestamp)  
**Gate:** G2 PHONO MM/MC

## 1. Objective

Extend the corrected 1 kHz MM signal-path calculation through all four tube sections and the passive N1 RIAA network. The calculation screens the representative 2M Red reference, a 10× groove-velocity stress case, and the LL1941-loaded MC reference signals. It does not establish full-band overload or compliance with a phono THD requirement.

## 2. Circuit and model representation

Per channel, the modeled chain is:

1. E88CC common-cathode input gain stage: 250 V, 100 kΩ plate resistor, 1.5 kΩ unbypassed cathode resistor, AC-coupled 1 MΩ follower-grid load.
2. E88CC cathode follower: 180 V plate, +80 V grid reference, 6.8 kΩ cathode resistor, driving the passive N1 network.
3. Passive N1 network: R1 10.2 kΩ, R2 806 Ω, C1 293 nF, C2 100 nF, 22 µF input coupling, 2.2 µF output coupling, 1 MΩ || 170 pF ECC83S grid load.
4. ECC83S post-RIAA common-cathode gain stage: 250 V, 180 kΩ plate resistor, 1.5 kΩ cathode resistor and 470 µF bypass; AC-coupled 1 MΩ final-follower grid load.
5. ECC83S final cathode follower: 250 V plate, +80 V grid reference, 40.2 kΩ cathode resistor, 100 kΩ output load.

The E88CC and ECC83S stages use the third-party Koren parameter sets in simulation/models/JJ_Triodes_Koren.lib. The model is not manufacturer-supplied or validated across the operating trajectories.

The E88CC follower is loaded by the magnitude of the N1 input impedance at 1 kHz, 10.876 kΩ, approximated as a resistor at all harmonics. The exact complex N1 transfer from the actual loaded follower-output node to the ECC83S grid is applied separately to H1–H10. This reference-plane choice avoids double-counting the follower's approximately 90 Ω output impedance: the follower stage calculation already includes loading by the N1 input impedance, so the RIAA transfer excludes a second 90 Ω Thevenin source. The standalone N1 network analysis with a 90 Ω Thevenin source remains valid for its own reference plane.

At 1 kHz, the loaded-node-to-grid RIAA transfer is 0.099081 (−20.080 dB). The separate 90 Ω Thevenin-source transfer is 0.098270 (−20.152 dB).

The ECC83S 470 µF cathode bypass is treated as an AC short at 1–10 kHz; its reactance is approximately 0.338 Ω at 1 kHz. Coupling capacitors are treated through the linear RIAA transfer or as negligible at 1 kHz in the nonlinear stages.

## 3. Candidate quiescent operating points

| Stage | Ia | Plate voltage | Cathode voltage | Vgk | Plate dissipation |
|---|---:|---:|---:|---:|---:|
| E88CC input gain | 1.631 mA | 86.872 V | 2.447 V | −2.447 V | 0.138 W |
| E88CC RIAA follower | 12.007 mA | 180 V | 81.647 V | −1.647 V | 1.181 W |
| ECC83S post-RIAA gain | 0.700 mA | 124.062 V | 1.049 V | −1.049 V | 0.0861 W |
| ECC83S final follower | 2.009 mA | 250 V | 80.765 V | −0.765 V | 0.340 W |

These are analytical Koren-model Q-points, not measured tube points. The E88CC model has a previously documented material mismatch against JJ typical data.

## 4. 1 kHz signal and distortion results

H2–H10 THD is calculated from the final output waveform. The script also reports the distortion at intermediate stages.

| Input case | Phono output | Post-RIAA gain-stage THD | Final phono-output THD |
|---|---:|---:|---:|
| Ortofon 2M Red, 5 cm/s, 5.500 mV RMS | 0.6471 V RMS | 0.03018% | 0.02801% |
| Ortofon 2M Red, 50 cm/s (10×), 55.000 mV RMS | 6.4683 V RMS | 0.30285% | 0.28099% |
| Denon DL-103 via LL1941 1:16, 3.899 mV RMS | 0.4587 V RMS | 0.02140% | 0.01986% |
| Ortofon Quintet Red via LL1941 1:16, 7.610 mV RMS | 0.8953 V RMS | 0.04176% | 0.03876% |
| Ortofon Quintet Red via LL1941 1:32, 13.726 mV RMS | 1.6149 V RMS | 0.07534% | 0.06992% |

The 2M Red 5 cm/s reference gain is 41.412 dB, consistent with the corrected small-signal gain budget. The 50 cm/s result is a 10× input-level stress case, not a defined PHONO acceptance test.

The H2–H10 results agree between 4,096 and 8,192 phase samples to the displayed precision. The script prints the two values for each case.

## 5. Dynamic operating envelope at 2M Red 50 cm/s

At 55 mV RMS cartridge input at 1 kHz, the model predicts:

**E88CC input gain stage**
- Plate voltage: 85.385–88.355 V.
- Maximum Vgk: −2.394 V; grid remains negative.
- Plate dissipation remains approximately 0.137 W.

**E88CC RIAA follower**
- Cathode voltage: 80.230–83.059 V.
- Vgk: −1.718 to −1.576 V.
- Current: 11.668–12.344 mA.
- Plate dissipation: 1.164–1.197 W; nominal JJ per-triode limit is 1.5 W, leaving 0.303 W modelled margin at the worst point.
- Cathode-resistor dissipation: up to 1.015 W.

**ECC83S post-RIAA gain stage**
- Plate voltage: 114.602–133.401 V.
- Vgk: −1.190 to −0.909 V.
- Current: 0.638–0.762 mA.
- Plate dissipation: 0.0845–0.0865 W.

**ECC83S final cathode follower**
- Cathode voltage: 71.564–89.857 V.
- Vgk: −1.024 to −0.517 V; grid remains negative.
- Current: 1.688–2.326 mA.
- Plate dissipation: 0.301–0.373 W.
- Cathode-resistor dissipation: up to 0.201 W.

No positive-grid operation or plate-voltage clipping occurs in this modelled 1 kHz case. This is not proof of adequate full-band overload margin or safe operating conditions.

## 6. Engineering interpretation

- The corrected small-signal gain is +41.412 dB, not the former +41.34 dB; the difference came from counting the E88CC follower output resistance twice in the gain budget.
- At the representative 5.5 mV RMS / 1 kHz MM level, the Koren cascade predicts approximately 0.028% H2–H10 THD at the phono output. There is no approved PHONO THD limit, and this result is not suitable for pass/fail.
- At the 10× velocity 1 kHz stress case, the predicted output is approximately 6.47 V RMS and H2–H10 THD approximately 0.281%. This is a model-based screening result only.
- The E88CC follower is the thermally closest candidate section in this 1 kHz screen: 1.197 W peak modelled plate dissipation against the JJ 1.5 W per-triode limit. Tube spread, high B+, resistor tolerance, ageing and thermal environment reduce confidence in the nominal margin.
- The cathode follower and final output stage remain in their modelled active regions for the cited 1 kHz cases. Frequency-dependent loading, RIAA boost, record warp, subsonic content and high-frequency groove velocity remain open.

## 7. Limitations and required follow-on

- The Koren models are third-party DC fits. The E88CC model has a material mismatch against the JJ typical point; neither model validates distortion accuracy over these signal trajectories.
- The model omits grid current (all calculated Vgk values remain negative), microphonics, noise, heater effects, supply impedance/ripple, parasitic coupling and tube-to-tube variation.
- The E88CC follower is loaded with a fixed 10.876 kΩ resistance rather than the frequency-dependent complex N1 input impedance. The full N1 transfer is applied to harmonics after that simplified loading.
- The ECC83S bypass capacitor is idealized as an AC short; its ESR/ESL, leakage and failure modes are omitted.
- Only a 1 kHz periodic stimulus is evaluated. No low-frequency RIAA-boost/warp or high-frequency transient overload sweep is included.
- No LTspice/SPICE simulation, nonlinear transient simulation, physical measurement or qualified safety review was performed.
- No phono THD/overload requirement or circuit value is approved by this screen.

Next: replace the simplified follower load with a coupled complex-network model, sweep frequency and groove velocity through the full chain, then validate the tube models against multiple JJ curves before relying on THD or dissipation predictions.
