# G2 — MM / SUT Final Cathode-Follower Headroom Failure Screen

**Revision:** 0.1  
**Recorded:** 2026-11-30T23:58:00+02:00 (Europe/Vilnius)  
**Status:** First-order overload boundary calculation; current Q4 candidate rejected for further design  
**Gate:** G2 PHONO MM/MC — OPEN

## 1. Objective

Check whether the existing ECC83S final cathode follower (Q4) can reproduce the calculated nominal phono output levels without driving its grid positive relative to its cathode. The Q4 grid reference is +80 V, cathode resistor 40.2 kΩ, nominal current 2.009 mA and nominal \(V_{gk}=-0.7648\) V.

## 2. Small-signal boundary

The loaded 1 kHz Q4 grid-to-output transfer is 0.97310 V/V (−0.2369 dB). The approximate positive-grid boundary is \(V_{gk}=0\). Therefore the maximum sinusoidal RMS signal at the Q4 grid before its positive peak reaches this boundary is:

\[
V_{g,Q4,max}=\frac{0.7648}{\sqrt{2}}=0.5408\ \mathrm{V RMS}
\]

The corresponding phono-output boundary is approximately 0.526 V RMS.

This is a screening boundary, not a measured clipping point. Grid current begins progressively and depends on the actual tube. The existing Koren triode model does not model grid current.

## 3. Calculated Q4 grid levels

The levels below use the existing full-chain 1 kHz small-signal gain and loaded LL1941 signals. The output is divided by the Q4 grid-to-output transfer to recover Q4 grid drive.

| Source case | Phono output at reference signal | Q4 grid RMS | Q4 peak \(V_{gk}\) |
|---|---:|---:|---:|
| Ortofon 2M Red MM, 5.5 mV | 0.647 V | 0.665 V | **+0.175 V** |
| Denon DL-103, LL1941 1:16 | 0.459 V | 0.472 V | −0.098 V |
| Ortofon Quintet Red, LL1941 1:16 | 0.895 V | 0.920 V | **+0.536 V** |
| Ortofon Quintet Red, LL1941 1:32 | 1.615 V | 1.659 V | **+1.581 V** |

The 2M Red reference case and Quintet Red 1:16 already exceed the approximate positive-grid boundary at their stated cartridge reference output. The DL-103 1:16 case is only about 0.10 V below the boundary and has negligible margin for groove-velocity peaks or tube variation.

At the assumed 5× cartridge-output stress case, every listed configuration exceeds the Q4 positive-grid boundary substantially.

## 4. Engineering consequence

The present ECC83S Q4 operating point is not a credible final phono-output follower. It cannot be retained as the baseline even for the nominal 2M Red MM reference case. The failure occurs after the RIAA gain stage; changing the MC SUT ratio alone cannot fix it.

Do not attempt to cure this only by reducing the Q4 grid-return resistor or changing the +80 V reference. The required signal swing is several volts peak, whereas the present quiescent grid bias is only −0.765 V. A valid redesign needs a substantially larger symmetrical grid-swing envelope, adequate cathode current and a verified tube operating region.

## 5. Redesign direction

Carry a dedicated higher-current tube cathode follower as the leading redesign direction. JJ ECC99 is a candidate for investigation because the manufacturer describes it for preamplifier, driver and output-stage service, with a 3.5 W per-triode dissipation limit and 60 mA cathode-current limit. Its published characteristic curves cover grid voltages through −20 V and anode voltages through 400 V.

A preliminary architecture to investigate is one ECC99 per channel with both triode sections paralleled and individual cathode ballast resistors. This is a proposal only. The ECC99 model must first be validated against JJ's actual transfer and plate-characteristic curves around the proposed low-current/high-negative-grid-bias operating region. The existing Koren model's predicted current at Vgk around −7 V is not sufficient evidence for selecting a cathode resistor or operating point.

The redesign must demonstrate:
- sufficient positive-grid and cutoff margin at the approved cartridge/groove-velocity envelope;
- acceptable THD over the actual signal swing, not just a \(V_{gk}=0\) boundary;
- plate dissipation, cathode current and heater load within JJ limits with tolerance and thermal margin;
- adequate output impedance into the volume-control/input load;
- acceptable output noise, including the ECC99's actual noise at the selected current;
- heater-to-cathode stress with the +40 V heater-elevation candidate;
- startup, shutdown, grid-reference fault, B+ fault and single-fault behavior.

## 6. Evidence and limitations

- Q4 nominal operating point and loaded transfer are from docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md and analysis/phono/mm_full_chain_ac_response.py.
- Cartridge/SUT output levels are from docs/G2_LL1941_LOADED_MC_SUT_SCREEN_REV0_2.md and analysis/phono/ll1941_loaded_screen.py.
- The positive-grid boundary uses the engineering approximation \(V_{gk}=0\); it is not a grid-current model.
- The current model omits grid current and does not establish clipping, distortion or recovery.
- No nonlinear transient simulation, SPICE run, physical measurement or safety review was performed.

## 7. Engineering disposition

**Reject the existing ECC83S Q4 operating point as the phono final-follower baseline.** Retain it only as a historical comparison. Develop a higher-headroom follower and re-run the integrated MM and SUT noise, gain, overload, power and heater budgets.

No replacement tube, Q-point, resistor, supply or circuit is approved. G2 remains OPEN.

## 8. Sources

- JJ Electronic ECC99 official datasheet, including transfer and plate-characteristic curves: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc99.pdf
- Existing MM candidate and Q-points: docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md.
- Existing loaded MC SUT results: docs/G2_LL1941_LOADED_MC_SUT_SCREEN_REV0_2.md.
