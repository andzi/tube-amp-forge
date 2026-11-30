# G1 — 2.1 V RMS LINE-Source Headroom Screen

**Revision:** 0.1  
**Created:** 2026-11-30T18:54:58+02:00  
**Status:** Cross-stage quasi-static model screen; supports the 10 dB gain recommendation conditionally  
**Gate:** G1 gain/headroom evidence; D-026 line stage and D-025 RCA output candidate  
**Evidence class:** Separate nonlinear Koren-model calculations and arithmetic reconciliation; not a system simulation

## 1. Objective

Check whether the recommended approximately 10 dB connector-to-connector line gain has adequate modelled headroom and distortion margin for the representative 2.1 V RMS LINE source level cited in the G1 architecture evidence. The check carries the D-026 ECC83S global-feedback line-stage candidate into the D-025 ECC99 parallel-section RCA output candidate.

This is a deterministic high-level source scenario, not a guaranteed maximum source level or a complete system simulation.

## 2. Inputs and gain arithmetic

- Representative source: 2.10 V RMS, based on the cited Audiolab 3000CD 0 dBFS RCA specification. This is an example, not a universal source limit.
- 50 kΩ T-pad maximum-setting insertion loss: 6.02 dB (provisional).
- Tone-flat / matched DIRECT reference loss: 6.00 dB (provisional).
- D-026 ideal-source quasi-static gain: +22.644 dB.
- D-025 RCA output transfer: −0.612 dB.
- Conditional net RCA gain: (22.644-6.02-6.00-0.612=+10.012) dB.

The corresponding connector output is 6.65 V RMS, approximately 2.48 dB above the 5.00 V minimum-output requirement:

`Vout = 2.10 × 10^(10.012/20) = 6.64996 V RMS`

The required D-026 output-stage drive is:

`VD026 = 6.64996 / 10^(-0.612/20) = 7.13542 V RMS`

The D-026 MNA with explicit source/grid-stopper cases gives slightly lower connector gain: +9.954 dB nominal and +9.885 dB stress. The ideal-source +10.012 dB case is therefore the higher-output screening case.

## 3. D-026 ECC83S line-stage nonlinear result

The companion quasi-static Koren-model calculation was run at 7.1354 V RMS internal output, 100 kΩ load, 30 kΩ global-feedback resistor and the D-026 250 V operating-point candidate. The 22 pF stage-2 grid-to-plate compensation capacitor from the MNA screen is not included in the nonlinear waveform equations; at 1 kHz its reactance is approximately 7.23 MΩ and its effect on the 1 kHz result is negligible relative to the 30 kΩ feedback resistor.

| Quantity | Result |
|---|---:|
| Required D-026 input | 0.526306 V RMS |
| Internal output | 7.1354 V RMS |
| H2–H10 THD | **0.016238%** |
| H2 | 1.137 mV RMS |
| Stage-1 grid-to-cathode range | −1.769 to −1.730 V |
| Stage-2 grid-to-cathode range | −1.980 to −1.530 V |
| Follower grid-to-cathode range | −1.222 to −0.345 V |
| Stage-1 plate current | 0.7657–0.7826 mA |
| Stage-2 plate current | 0.6196–0.9292 mA |
| Follower plate current | 1.3447–2.6730 mA |
| Maximum stage-1 plate dissipation | 0.1521 W |
| Maximum stage-2 plate dissipation | 0.1717 W |
| Maximum follower plate dissipation | 0.4254 W |

No positive grid-to-cathode excursion occurs in the model. The ECC83S per-section plate-dissipation limit is not approached at this operating point. The model omits grid current, tube spread, ageing, parasitics and dynamic effects.

## 4. D-025 ECC99 parallel-section RCA output-stage result

The D-025 calculation uses two identical ECC99 triode sections in parallel per channel, each with a 22 Ω cathode ballast resistor, a 2.8 kΩ common cathode return, 250 V B+, +96.4099 V grid reference, 220 µF output coupling and 10 kΩ load.

At 6.65 V RMS connector output:

| Quantity | Result |
|---|---:|
| Required grid drive | 7.13595 V RMS |
| Output | 6.65000 V RMS |
| H2–H10 THD | **0.041585%** |
| H2 | 2.763 mV RMS |
| Grid-to-cathode range | −4.567 to −3.287 V |
| Cathode/output-node range | 90.886–109.789 V |
| Current per triode section | 15.698–19.997 mA |
| Maximum plate dissipation per section | **2.80383 W** |
| ECC99 plate-dissipation limit | 3.5 W/section |
| Average common 2.8 kΩ resistor dissipation | 3.583 W |
| Maximum instantaneous common-resistor dissipation | 4.270 W |
| Maximum 22 Ω ballast-resistor dissipation | 8.80 mW |

No positive grid-to-cathode excursion occurs in the model. The maximum plate dissipation is 0.696 W below the 3.5 W per-section limit. A 10 W common cathode resistor remains a starting rating class only; ambient derating, enclosure temperature, ventilation and fault behavior require review.

## 5. Conservative cross-stage distortion budget

The two separate model results are combined by arithmetic magnitude addition, without credit for harmonic phase cancellation:

`THDsum = 0.016238% + 0.041585% = 0.057823%`

This is below the approved 0.1% maximum-output THD limit by 0.042177 percentage points. At the specified 5.00 V RMS connector test level, the previously calculated conservative sum is 0.043253%.

The sum is a conservative budget estimate from two separate nonlinear models, not a complete cascade simulation. It does not account for interstage loading changes, actual tone-network impedance, tube-section mismatch, model error or parasitic effects.

## 6. Low-level source compatibility

At +10.012 dB net gain, a 0.50 V RMS LINE source produces approximately 1.58 V RMS at the connector. This may not drive a power amplifier requiring 2.5 V RMS sensitivity to rated output. The approved 6–12 dB gain range does not guarantee full drive for every source/amplifier pairing; volume control and source level determine operating range. This limitation must remain visible in the compatibility statement.

## 7. Disposition and remaining verification

The representative 2.1 V RMS source case supports carrying approximately 10 dB net connector gain as the G1 engineering recommendation. The candidate models predict more than 5 V RMS output and less than 0.1% conservative summed THD at the 6.65 V RMS screening point, with the ECC99 plate dissipation below its published limit.

Still required:
- Exact passive tone/DIRECT network synthesis and loaded response.
- Complete two-channel LTspice simulation with the exact D-026, D-025 and D-022 circuits, coupling capacitors, actual source/load impedances, parasitics and power-supply impedances.
- Tube-section mismatch and component/tube-corner analysis.
- Thermal design and resistor derating/fault review.
- Physical prototype measurements using the approved analyzer method.
- Qualified safety review.

**No SPICE simulation, physical measurement or safety validation is claimed. G1 remains OPEN.**
