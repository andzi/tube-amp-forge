# G2 — E88CC Q2 RIAA-Follower Cathode-Resistor Sensitivity

**Revision:** 0.1  
**Recorded:** 2026-11-30T23:59:58+02:00 (Europe/Vilnius)  
**Status:** Koren / Blencowe model sensitivity only; no value selected  
**Gate:** G2 PHONO MM/MC — OPEN

## 1. Objective

Revisit the Q2 E88CC RIAA follower because it is the limiting triode for positive-grid margin in the provisional 5× Quintet Red / LL1941 1:16 overload screen. Determine whether increasing its cathode resistor can improve headroom without materially degrading noise, gain or output impedance.

## 2. Method and fixed conditions

- B+ = 180 V; grid reference = +80 V.
- The 1 kHz Q2 grid signal in the 5× Quintet Red / LL1941 1:16 case is 0.72655 V RMS, or 1.0276 V peak.
- The current RIAA network load is retained.
- DC points are solved with the existing third-party JJ-E88CC Koren model.
- Q2 tube noise uses the Blencowe empirical constants for ECC88: sigma=0.6, K=6.2×10⁻¹⁴, 293.15 K, 200 Hz–20 kHz. Noise is propagated through the RIAA network and remaining stages.
- No tube-current, gm or noise result below is validated for JJ production tubes at the proposed low-current operating region.

## 3. Cathode-resistor sweep

| Rk | Ia | Vgk,Q | gm | Output resistance | Q2 tube-noise contribution | Corrected maximum instantaneous Vgk at 5× |
|---:|---:|---:|---:|---:|---:|---:|
| 6.8 kΩ | 12.007 mA | −1.647 V | 11.143 mS | 86 Ω | 3.851 µV RMS | −1.611 V |
| 10 kΩ | 8.199 mA | −1.995 V | 10.011 mS | 96 Ω | 3.002 µV RMS | −1.961 V |
| 15 kΩ | 5.485 mA | −2.278 V | 8.532 mS | 113 Ω | 2.456 µV RMS | −2.243 V |
| 22 kΩ | 3.750 mA | −2.494 V | 7.001 mS | 138 Ω | 2.167 µV RMS | −2.458 V |
| 33 kΩ | 2.506 mA | −2.687 V | 5.431 mS | 177 Ω | 2.031 µV RMS | −2.649 V |
| 39 kΩ | 2.122 mA | −2.760 V | 4.835 mS | 199 Ω | 2.015 µV RMS | −2.720 V |
| 47 kΩ | 1.762 mA | −2.837 V | 4.216 mS | 228 Ω | 2.019 µV RMS | −2.795 V |

The corrected phase-by-phase follower calculation includes cathode tracking and shows that increasing Rk from 6.8 kΩ to approximately 33–39 kΩ:
- changes the maximum instantaneous Vgk from −1.611 V to −2.649/−2.720 V at the 5× case;
- reduces Q2's output-referred empirical tube-noise contribution from 3.85 µV to about 2.02 µV RMS;
- increases output resistance from 86 Ω to 177–199 Ω;
- reduces Q2 stereo B+ current from 24.014 mA to approximately 5.011 mA (33 kΩ) or 4.244 mA (39 kΩ).

The earlier peak-Vgk values (−0.619 V through −1.809 V) added the full grid signal while holding the cathode fixed; they are invalid for this cathode-follower stage and are superseded.

The RIAA network input impedance is approximately 29.85 kΩ at 20 Hz, 10.88 kΩ at 1 kHz and 10.21 kΩ at 20 kHz. The modelled 177–199 Ω output resistance is small relative to this load, but the complete complex loaded response must be recalculated before adopting a higher Rk.

## 4. Engineering interpretation

The model suggests a 33–39 kΩ cathode resistor may improve Q2 headroom and reduce its empirical noise contribution while retaining a reasonably low source impedance for the RIAA network. This is a useful candidate range for further analysis.

However, the current JJ E88CC Koren model already shows material mismatch against the manufacturer's typical point. The proposed low-current points (2.1–2.5 mA, Vgk around −2.7 V) are outside the region validated by that single-point comparison. The apparent noise improvement and operating points may therefore be wrong.

**Do not change Q2 from 6.8 kΩ on this evidence alone.** First digitize JJ E88CC plate and transfer curves around Vpk≈95–100 V and Vgk≈−2.5 to −3.0 V, validate the model there, and repeat the integrated gain/noise/headroom calculation. The G1 E88CC digitization protocol already defines the evidence requirements, but the source PDF acquisition/curve digitization has not been completed.

## 5. Next calculations after model validation

1. Refit/validate the E88CC model at the actual Q2 operating region.
2. Recalculate full complex Q2-to-RIAA loaded response for 6.8, 10, 15, 22, 33 and 39 kΩ.
3. Include resistor tolerance, tube spread, startup and B+ variation.
4. Recalculate Q2 empirical tube noise, grid-return resistor noise and full MM/SUT noise budgets.
5. Re-run the 5× overload screen and full-band nonlinear transient analysis.
6. Reconcile the 180 V rail current and B+ filter ripple after the final Q2 point is chosen.

No circuit value is selected or approved. No SPICE simulation, physical measurement or gate closure is claimed.


## Cathode-tracking correction — 2026-12-01

The earlier Q2 peak-Vgk estimates treated the cathode as fixed and added the full 0.72655 V RMS grid signal. The Q2 cathode follower's instantaneous Vgk must instead be calculated as grid voltage minus the moving cathode voltage. The corrected 8192-phase Koren calculation re-evaluated the Q1 common-cathode stage and Q2 follower for each cathode-resistor option. The corrected maxima are shown in the table in Section 3.

For the existing 6.8 kΩ candidate at the 5× Quintet Red / LL1941 1:16 case, Q2 maximum Vgk is −1.611 V, not −0.619 V. At 33 kΩ and 39 kΩ it is −2.649 V and −2.720 V respectively. These are model-based results, not manufacturer-validated tube predictions or a grid-current model. The relative headroom benefit of larger Rk remains, but the previous absolute margins are withdrawn. No resistor value is selected or approved.
