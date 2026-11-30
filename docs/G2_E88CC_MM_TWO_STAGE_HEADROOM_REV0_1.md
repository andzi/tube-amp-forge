# G2 — Coupled E88CC MM Input and RIAA-Driver Headroom Screen

**Revision:** 0.1  
**Status:** Preliminary quasi-static Koren-model calculation; proposal only  
**Recorded:** 2026-11-30T22:26:14+02:00 (Europe/Vilnius; Git commit timestamp)  
**Gate:** G2 PHONO MM/MC

## 1. Objective

Extend the first-triode screen through the E88CC cathode-follower that drives the passive N1 RIAA network. Evaluate the same representative 1 kHz MM and LL1941-loaded MC levels. This is a two-triode quasi-static calculation, not a complete phono-stage overload analysis.

## 2. Model and operating points

Both triodes use the third-party Koren E88CC model already in the repository.

**Input gain triode**
- B+ 250 V; plate resistor 100 kΩ; unbypassed cathode resistor 1.5 kΩ.
- AC-coupled load 1 MΩ.
- Calculated Q-point: 1.6313 mA, plate 86.872 V, cathode 2.447 V.

**RIAA-driver cathode follower**
- Plate rail 180 V; grid reference +80 V; cathode resistor 6.8 kΩ.
- Calculated unloaded DC Q-point: 12.0068 mA, cathode 81.647 V, Vgk −1.6465 V, Vpk 98.353 V, plate dissipation 1.181 W.
- The buffered N1 network input impedance calculated from its project R/C values and 170 pF post-RIAA grid load at 1 kHz is 10.841 kΩ − j0.874 kΩ (magnitude 10.876 kΩ). For this quasi-static calculation only, the follower is loaded by a 10.876 kΩ resistor. The complex phase and frequency dependence are not modeled.
- The first-stage plate waveform is directly coupled into the follower's AC grid input; the 22 µF coupling capacitor is treated as an AC short at 1 kHz.

For each phase sample, the first triode is solved using the Koren current equation and its AC load line. Its plate waveform drives the follower. The follower current is then solved with its 6.8 kΩ cathode resistor and the 10.876 kΩ AC load. THD is calculated from H2–H10 at both the first plate and follower cathode. No grid-current model is present.

## 3. Results

| Input case | First-stage output | First-stage H2–H10 THD | Follower output | Follower H2–H10 THD |
|---|---:|---:|---:|---:|
| 2M Red, 5 cm/s, 5.500 mV RMS | 0.1050 V RMS | 0.007449% | 0.1000 V RMS | 0.006925% |
| 2M Red, 50 cm/s, 55.000 mV RMS | 1.0502 V RMS | 0.074494% | 1.0001 V RMS | 0.069253% |
| DL-103 via LL1941 1:16, 3.899 mV RMS | 0.07445 V RMS | 0.005281% | 0.07090 V RMS | 0.004909% |
| Quintet Red via LL1941 1:16, 7.610 mV RMS | 0.14531 V RMS | 0.010307% | 0.13838 V RMS | 0.009582% |
| Quintet Red via LL1941 1:32, 13.726 mV RMS | 0.26209 V RMS | 0.018590% | 0.24959 V RMS | 0.017283% |

The calculated combined 1 kHz gain is approximately 25.194 dB, consistent with the earlier small-signal allocation of +25.62 dB input-stage gain and approximately −0.42 dB follower transfer into the RIAA network.

At the 2M Red 50 cm/s case:
- First-stage plate: 85.385–88.355 V; maximum first-stage Vgk = −2.394 V.
- Follower cathode: 80.230–83.059 V.
- Follower Vgk: −1.718 to −1.576 V (remains negative).
- Follower current: 11.668–12.344 mA.
- Follower plate dissipation: 1.164–1.197 W, below the JJ 1.5 W per-triode limit by 0.303 W at the worst point in this model.
- Cathode-resistor dissipation: up to 1.015 W.

At the highest cited SUT level (Quintet Red 1:32), follower plate dissipation is approximately 1.177–1.185 W and cathode-resistor dissipation remains below 0.989 W.

The THD results agree between 4,096 and 8,192 phase samples to the displayed precision.

## 4. Interpretation

- For the cited 1 kHz signal levels, the two E88CC stages remain in their modelled active regions. Neither positive-grid operation nor plate-voltage clipping occurs in the calculated cases.
- The 50 cm/s MM case is a useful stress point but does not establish a full record-groove overload envelope. Frequency-dependent cartridge output, RIAA low-frequency boost, warp, and high-frequency groove velocity remain unmodeled.
- The follower's calculated worst-case plate dissipation in the 50 cm/s case is approximately 1.197 W, leaving about 0.303 W to the JJ 1.5 W per-triode limit. Tube spread, high B+, cathode-resistor tolerance, no-load/fault conditions and thermal derating can reduce this margin. This is not a safety or reliability clearance.
- The calculated maximum cathode-resistor dissipation is approximately 1.015 W. A nominal 3 W resistor candidate needs actual ambient/PCB/airflow derating and fault analysis.
- The Koren model has a material mismatch against the JJ typical E88CC point. The THD and dissipation waveforms are model screens, not validated predictions.
- No RIAA output response, ECC83S post-RIAA stage, overload recovery, grid current, SPICE simulation or physical measurement is included.

## 5. Required next work

1. Couple the full complex N1 network into a frequency-domain or transient model rather than a resistive 1 kHz load approximation.
2. Check the ECC83S post-RIAA gain stage at low-frequency RIAA boost and high groove velocity, including its 470 µF cathode bypass and following 40.2 kΩ / 100 kΩ-loaded cathode follower.
3. Sweep the full stage chain for low-frequency warp, 1 kHz reference and high-frequency transients; include cartridge and SUT frequency-dependent source models.
4. Validate the E88CC model against multiple JJ plate/transfer-curve points and quantify uncertainty before relying on THD or dissipation predictions.
5. Check tube spread, rail tolerance, resistor tolerance, warm-up, startup/shutdown and single-fault conditions.

No circuit value or architecture is approved by this screen. G2 remains open.
