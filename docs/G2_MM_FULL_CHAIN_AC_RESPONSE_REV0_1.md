# G2 — Integrated MM Phono Small-Signal AC Response Screen

**Revision:** 0.1  
**Status:** Analytical small-signal model; proposal only  
**Recorded:** 2026-11-30T22:35:59+02:00 (Europe/Vilnius; Git commit timestamp)  
**Gate:** G2 PHONO MM/MC

## 1. Objective

Calculate the frequency response of the complete candidate MM phono chain from the E88CC input grid to the phono output, including the loaded E88CC RIAA follower, passive N1 network, ECC83S gain stage and final follower. Separately include the Ortofon 2M Red R-L source, input loading, input coupling capacitor and cable capacitance to assess the cartridge-to-output response.

## 2. Model and assumptions

The small-signal tube parameters are derived by finite differences of the existing third-party Koren equations at the candidate Q-points:

| Stage | gm | rp |
|---|---:|---:|
| E88CC input triode | 4.378 mS | 6.960 kΩ |
| E88CC RIAA follower | 11.143 mS | 3.131 kΩ |
| ECC83S post-RIAA triode | 1.417 mS | 68.703 kΩ |
| ECC83S final follower | 1.999 mS | 49.023 kΩ |

The small-signal chain includes:
- E88CC input common-cathode stage with 100 kΩ plate resistor, 1.5 kΩ unbypassed cathode resistor and 1 MΩ next-grid load.
- E88CC cathode follower loaded by the full complex N1 input impedance.
- N1 network R1 10.2 kΩ, R2 806 Ω, C1 293 nF, C2 100 nF, 22 µF input coupling, 2.2 µF output coupling and 1 MΩ || 170 pF post-RIAA grid load.
- ECC83S post-RIAA common-cathode stage with 180 kΩ plate resistor, 1.5 kΩ cathode resistor, 470 µF bypass and 1 MΩ following-grid load.
- ECC83S final cathode follower with 40.2 kΩ cathode resistor, 22 µF output coupling and either 100 kΩ analytical load or 50 kΩ proposed T-pad input termination. The 50 kΩ volume-control interface is not approved.

The RIAA transfer starts at the actual loaded E88CC follower output node. The follower gain already includes loading by the complex RIAA input impedance, so the RIAA transfer does not include a second 90 Ω Thevenin source. This avoids the double-count identified and corrected in the integrated 1 kHz gain budget.

The cartridge model is a 1.3 kΩ series resistance and 700 mH inductance. The connector load is 49.3 kΩ in parallel with 50 pF fixed internal capacitance plus external cable capacitance. The input coupling is 2.2 µF into 1 MΩ in parallel with a first-order Miller capacitance estimate:
- JJ typical Cgk=3.1 pF, Cga=1.4 pF.
- Koren Cgk=3.7 pF, Cga=2.3 pF.

Miller capacitance is estimated from the 1 kHz E88CC gain and held constant with frequency. The external cable capacitance is selected so that the sum of fixed internal, Miller and cable capacitance equals 150–300 pF.

The 2M Red's 5.5 mV output rating is not used to recalculate absolute gain because its exact measurement termination is not reinterpreted here. All cartridge response results are normalized to 1 kHz.

## 3. Complete phono-stage RIAA response

The corrected small-signal gain from the E88CC input grid to the phono output is **+41.412 dB at 1 kHz into 100 kΩ**. With the proposed 50 kΩ volume-control termination, the calculated gain is **+41.370 dB**, a −0.0422 dB change.

The calculated normalized response error against the ideal 3180/318/75 µs RIAA playback characteristic from 10 Hz to 50 kHz is:

- **100 kΩ load:** approximately 0.000 to +0.032 dB.
- **50 kΩ load:** approximately 0.000 to +0.03182 dB.

The 50 kΩ load changes the normalized RIAA error by less than 0.0007 dB over 10 Hz–50 kHz in this nominal linear model.

Selected points:

| Frequency | Candidate chain, 100 kΩ | Ideal RIAA | Error, 100 kΩ | Error, 50 kΩ |
|---:|---:|---:|---:|---:|
| 10 Hz | +19.773 dB | +19.743 dB | +0.030 dB | +0.029 dB |
| 20 Hz | +19.306 dB | +19.274 dB | +0.032 dB | +0.032 dB |
| 50 Hz | +16.973 dB | +16.946 dB | +0.027 dB | +0.027 dB |
| 100 Hz | +13.111 dB | +13.088 dB | +0.022 dB | +0.022 dB |
| 1 kHz | 0.000 dB | 0.000 dB | 0.000 dB | 0.000 dB |
| 10 kHz | −13.712 dB | −13.734 dB | +0.022 dB | +0.022 dB |
| 20 kHz | −19.597 dB | −19.620 dB | +0.023 dB | +0.023 dB |
| 50 kHz | −27.517 dB | −27.541 dB | +0.024 dB | +0.024 dB |

This is a nominal linear calculation, not a tolerance result or measurement. It indicates that the candidate's nominal RIAA response is close to ideal with the stated source/load assumptions.

## 4. Cartridge loading and cable-capacitance response

The cable capacitance needed to obtain the representative cartridge's 150–300 pF total load is:

| Total cartridge capacitance | External cable, JJ-typical Miller | External cable, Koren Miller |
|---:|---:|---:|
| 150 pF | 68.77 pF | 50.08 pF |
| 200 pF | 118.77 pF | 100.08 pF |
| 250 pF | 168.77 pF | 150.08 pF |
| 300 pF | 218.77 pF | 200.08 pF |

At 20 kHz, the normalized cartridge source-to-grid response is approximately:

| Total capacitance | Cartridge response at 20 kHz vs 1 kHz |
|---:|---:|
| 150 pF | −5.776 dB |
| 200 pF | −6.787 dB |
| 250 pF | −8.027 dB |
| 300 pF | −9.303 dB |

At 10 kHz, the corresponding cartridge-source response is −0.817, −0.314, +0.095 and +0.372 dB respectively. The cartridge's inductance and capacitive loading create a damped upper-audio-band feature; this is distinct from the phono stage's RIAA error.

Combining the cartridge loading and phono-stage response, the normalized cartridge-source-to-phono-output response is approximately:

| Total capacitance | 10 kHz vs 1 kHz | 20 kHz vs 1 kHz |
|---:|---:|---:|
| 150 pF | −14.529 dB | −25.373 dB |
| 200 pF | −14.026 dB | −26.384 dB |
| 250 pF | −13.617 dB | −27.624 dB |
| 300 pF | −13.340 dB | −28.900 dB |

The cartridge-source response is not a flat electrical source; these combined values must not be interpreted as the preamplifier's RIAA error. The RIAA stage itself is assessed separately in Section 3. Repeating the normalized cartridge-to-output calculation with the 50 kΩ output load changes the 10 Hz–50 kHz response by less than 0.001 dB relative to the 100 kΩ case; the load change mainly alters the flat 1 kHz gain.

## 5. Limitations

- The Koren models are third-party DC fits. The E88CC model has a material mismatch against JJ typical data.
- Tube interelectrode capacitances are not explicitly included in each stage's MNA. The first-stage Miller capacitance is a constant first-order estimate; the post-RIAA 170 pF is a fixed network load.
- Heater, supply impedance, B+ ripple, tube spread, microphonics, noise, layout parasitics and temperature are omitted.
- The RIAA component values are nominal; no component-tolerance Monte Carlo is performed here. The separate 5,000-trial network study remains a different source-referenced tolerance analysis.
- Cartridge source impedance is a nominal series R-L proxy. Actual cartridge winding loss and electromechanical response are not modeled.
- The cartridge output rating's exact termination condition is not used to alter absolute gain.
- No SPICE simulation, physical measurement or prototype test was performed.

## 6. Required follow-on

1. Validate E88CC and ECC83S models against multiple JJ plate/transfer curve points.
2. Integrate the actual proposed 50 kΩ volume-control termination and source impedance into the complete source-selector/T-pad model; the 50 kΩ load here is only a first-order termination assumption.
3. Replace the first-stage Miller approximation with explicit interelectrode capacitances in a full small-signal nodal model.
4. Sweep component tolerances and tube gm/rp variation in the integrated chain, not only the isolated RIAA network.
5. Include actual cable/arm capacitance and the intended MM cartridge population.
6. Follow with nonlinear overload and noise calculations; linear AC response does not establish headroom or S/N.

No input load, capacitance, tube, circuit value or RIAA acceptance limit is approved by this screen. G2 remains open.
