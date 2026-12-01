# G2 — MM / SUT Final Cathode-Follower Headroom Reassessment

**Revision:** 0.2  
**Recorded:** 2026-12-01  
**Status:** Corrected 1 kHz Koren-model reassessment; no topology approved  
**Gate:** G2 PHONO MM/MC — OPEN

## 1. Objective

Reassess the original ECC83S final cathode follower (Q4) after finding that the earlier headroom-failure screen treated its cathode as fixed. A cathode follower's grid-to-cathode signal is not the full grid signal. The instantaneous quantity is:

\[
v_{gk}(t)=V_{gk,Q}+v_g(t)-v_k(t)
\]

The existing full-chain calculation script, analysis/phono/mm_full_chain_1khz_screen.py, already solves the Q4 cathode voltage phase by phase and evaluates Vgk from the instantaneous grid and cathode voltages. This report uses the same ECC83S Koren equation and candidate Q-point.

## 2. Candidate operating point and method

- B+ = 250 V.
- Grid reference = +80 V.
- Cathode resistor = 40.2 kΩ.
- Existing analytical load = 100 kΩ, AC-coupled through 22 µF.
- Architecture candidate load = 50 kΩ, representing the proposed 50 kΩ matched T-pad input termination; this volume-control interface is not approved.
- Koren-model quiescent current = 2.00907 mA.
- Cathode voltage = 80.76476 V.
- Quiescent Vgk = −0.76476 V.
- Q4 grid-return resistor = 1 MΩ in the original candidate; JJ specifies 2.2 MΩ maximum grid resistance for ECC83S, so the nominal value is within the datasheet limit.
- Loaded 1 kHz small-signal grid-to-output gain = 0.97310 V/V into 100 kΩ and 0.96838 V/V into 50 kΩ.
- Small-signal output resistance estimate = 489 Ω.

The phase calculation solves the nonlinear triode current and cathode node for each point of the input sine. It calculates Vgk as grid voltage minus the solved cathode voltage. This is a quasi-static model; no grid-current law is present.

## 3. Corrected Q4 results

The previous report divided the quiescent Vgk by √2 to obtain a 0.5408 V RMS grid-input limit. That is invalid because the cathode follows the grid. The corrected Q4 results for the existing 1 MΩ grid-return/full-chain gain basis are:

| Source case | Q4 grid drive at reference | Q4 grid drive at 5× | Q4 Vgk range at reference | Q4 Vgk range at 5× |
|---|---:|---:|---:|---:|
| Ortofon 2M Red MM | 0.665 V RMS | 3.325 V RMS | −0.790 to −0.739 V | −0.892 to −0.639 V |
| Denon DL-103, LL1941 1:16 | 0.472 V RMS | 2.360 V RMS | −0.783 to −0.747 V | −0.855 to −0.675 V |
| Ortofon Quintet Red, LL1941 1:16 | 0.920 V RMS | 4.601 V RMS | −0.800 to −0.730 V | −0.942 to −0.592 V |
| Ortofon Quintet Red, LL1941 1:32 | 1.659 V RMS | 8.298 V RMS | −0.828 to −0.702 V | −1.087 to −0.455 V |

At 5×, all four cases remain below Vgk=0 in this 1 kHz Koren calculation. The 1:32 Quintet case has the smallest Q4 negative-grid margin, approximately 0.455 V, but it does not cross the approximate boundary in this model. This is not a production margin and does not include tube spread, grid current, frequency-dependent loading or transient behavior.

For the proposed 50 kΩ matched T-pad input termination, the same phase solver gives the following 5× results:

| Source case | Q4 output at 50 kΩ | H2–H10 THD | Vgk range | Ia max | Vpk range | Pd max | Rk power max |
|---|---:|---:|---:|---:|---:|---:|---:|
| Ortofon 2M Red MM | 3.220 V RMS | 0.01794% | −0.915 to −0.618 V | 2.213 mA | 164.68–173.79 V | 0.365 W | 0.181 W |
| Denon DL-103, LL1941 1:16 | 2.285 V RMS | 0.01271% | −0.871 to −0.660 V | 2.154 mA | 166.00–172.47 V | 0.358 W | 0.176 W |
| Ortofon Quintet Red, LL1941 1:16 | 4.455 V RMS | 0.02492% | −0.974 to −0.562 V | 2.292 mA | 162.93–175.53 V | 0.373 W | 0.189 W |
| Ortofon Quintet Red, LL1941 1:32 | 8.035 V RMS | 0.04577% | −1.148 to −0.403 V | 2.519 mA | 157.86–180.59 V | 0.398 W | 0.211 W |

The 50 kΩ load reduces the 1 kHz small-signal gain from 0.97310 to 0.96838 V/V (approximately 0.042 dB) and increases modelled stage distortion modestly, but all four 5× cases remain below Vgk=0. The output impedance is approximately 489 Ω, small relative to 50 kΩ; actual T-pad termination and switching parasitics still require an integrated load model.

At the most demanding listed 1:32 / 5× case, the Koren calculation gives maximum cathode current 2.519 mA, plate-to-cathode voltage 180.59 V, plate dissipation 0.398 W and cathode-resistor dissipation 0.211 W. JJ's ECC83S datasheet lists limiting values of 300 V anode voltage, 1 W anode dissipation and 8 mA cathode current; the nominal model point is below these limits. This is not a tolerance, tube-spread, thermal or startup margin assessment.

For an additional cross-check, the existing integrated MM calculation reports the 2M Red 10× case with final-follower Vgk from approximately −1.024 to −0.517 V at the 100 kΩ load. This is consistent with the phase-resolved follower calculation: even at this 1 kHz stress point the model remains negative, although the margin is reduced.

## 4. Corrected engineering interpretation

The earlier conclusion that the ECC83S Q4 is overloaded at nominal 2M Red / Quintet Red levels is withdrawn. The former positive-grid values (+0.175 V, +0.536 V and +1.581 V) resulted from adding the full grid signal to the quiescent Vgk while holding the cathode fixed.

The ECC83S Q4 is not rejected on the basis of the positive-grid boundary. The corrected model indicates that its cathode follows the grid sufficiently to keep Vgk negative at the stated reference and 5× 1 kHz cases. The former 0.541 V RMS Q4 grid-input limit and the resulting ECC99 redesign requirement are invalid.

This does not prove that the ECC83S stage is the final choice. The stage must still be checked for:
- actual output impedance and loading by the source selector/volume control;
- maximum cathode current and plate dissipation over the complete signal envelope;
- low-frequency RIAA boost and subsonic/warp overload;
- high-frequency signal and parasitic stability;
- tube variation, ageing and resistor/B+ tolerances;
- noise and hum;
- startup, shutdown and grid-reference fault behavior.

## 5. ECC99 alternative status

The ECC99 parallel Q4 work remains a useful exploratory alternative, but its original justification as a necessary headroom replacement is withdrawn. At the proposed 50 kΩ T-pad load, the ECC99 Koren model predicts approximately 303 Ω output resistance and 0.9360 V/V loaded gain, versus approximately 489 Ω and 0.9684 V/V for the ECC83S candidate. The output-resistance difference produces only about 0.03 dB difference in the source-impedance divider into 50 kΩ; it is not, by itself, a compelling reason to add the ECC99. The ECC99 point is unvalidated in its low-current region and requires substantially more heater power. At the 5× Quintet 1:16 case, stage-alone modelled THD is approximately 0.0584% for ECC99 versus 0.0249% for ECC83S at the 50 kΩ load. At 1:32 it is approximately 0.1065% versus 0.0458%. These comparisons are model-only and are not a validated performance ranking.

Do not adopt the ECC99 solely to solve the previously reported positive-grid problem. Compare both candidates against the actual source-selector/volume-control load, full noise budget, output impedance requirement and validated tube data before selecting a topology.

## 6. Evidence and limitations

- Existing full-chain nonlinear calculation: analysis/phono/mm_full_chain_1khz_screen.py.
- Candidate operating point and source levels: docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md and docs/G2_LL1941_LOADED_MC_SUT_SCREEN_REV0_2.md.
- ECC83S Koren parameters are third-party fits, not JJ-supplied models.
- Grid current, grid conduction and clipping recovery are not modeled.
- The calculation is quasi-static at 1 kHz; no full-band nonlinear transient simulation, LTspice run, physical measurement or qualified safety review was performed.

## 7. Engineering disposition

**Withdraw the previous rejection of the ECC83S Q4.** Retain it as the reference candidate while completing the required loading, full-band overload, noise and tolerance analysis. Keep the parallel ECC99 as an optional exploratory alternative only. No tube, operating point, resistor, supply or topology is approved by this reassessment. G2 remains OPEN.

## 8. Sources

- JJ Electronic ECC83S datasheet: 300 V limiting anode voltage, 1 W anode dissipation, 8 mA cathode current and 2.2 MΩ maximum grid resistance: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc83s.pdf
- JJ Electronic ECC99 datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc99.pdf
- Project full-chain calculation: analysis/phono/mm_full_chain_1khz_screen.py.
- Project operating-point record: docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md.
