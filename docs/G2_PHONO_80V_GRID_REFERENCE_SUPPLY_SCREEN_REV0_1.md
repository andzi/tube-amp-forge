# G2 — +80 V PHONO Follower Grid-Reference Supply Sensitivity

**Revision:** 0.1  
**Recorded:** 2026-11-30T23:45:00+02:00 (Europe/Vilnius)  
**Status:** Analytical regulation/noise sensitivity; supply architecture proposal  
**Gate:** G2 PHONO / G5 auxiliary supply — OPEN

## 1. Objective

Determine how accurately and quietly the proposed +80 V grid-bias reference must behave for the E88CC RIAA follower (Q2) and ECC83S final follower (Q4). This reference is distinct from the +40 V heater elevation. The present LTspice-compatible phono netlist uses an ideal 80 V source and does not model its supply.

## 2. Koren-model DC sensitivity

The existing candidate operating points were re-solved with the same third-party Koren equations, changing only VREF. B+ and cathode resistors remain fixed at 180 V / 6.8 kΩ for Q2 and 250 V / 40.2 kΩ for Q4.

| VREF change | Q2 E88CC current | Q2 change | Q4 ECC83S current | Q4 change |
|---:|---:|---:|---:|---:|
| −5.0 V | 11.3012 mA | −5.88% | 1.8875 mA | −6.05% |
| −2.0 V | 11.7246 mA | −2.35% | 1.9604 mA | −2.42% |
| −1.0 V | 11.8657 mA | −1.18% | 1.9847 mA | −1.21% |
| −0.5 V | 11.9363 mA | −0.59% | 1.9969 mA | −0.61% |
| nominal | 12.0068 mA | — | 2.0091 mA | — |
| +0.5 V | 12.0774 mA | +0.59% | 2.0212 mA | +0.61% |
| +1.0 V | 12.1480 mA | +1.18% | 2.0334 mA | +1.21% |
| +2.0 V | 12.2892 mA | +2.35% | 2.0577 mA | +2.42% |
| +5.0 V | 12.7127 mA | +5.88% | 2.1307 mA | +6.05% |

Near nominal, the model sensitivities are approximately:
- Q2: 0.1412 mA/V, or 1.18%/V.
- Q4: 0.02433 mA/V, or 1.21%/V.

A raw divider from an unregulated 250 V B+ rail is therefore not a suitable reference. For example, a ±5% B+ change would produce approximately ±4 V at an 80 V divider output and approximately ±4.8% Q-point current movement before tube and resistor tolerances are included.

## 3. Reference-noise sensitivity

The follow-on grid-resistor noise calculation gives the complex output transfer from common VREF noise through both follower grids. For a flat 1 nV/√Hz VREF noise density, its calculated single-channel contribution is:
- 0.3748 µV RMS unweighted, 200 Hz–20 kHz.
- 0.3276 µV RMS A-weighted, 200 Hz–20 kHz.

A provisional design objective of no more than 5.2 µV RMS output-referred reference-noise contribution over this band (approximately 10% of the Q2/Q4 grid-return resistor RSS) corresponds to a flat reference-noise density of approximately:
- 13.9 nV/√Hz unweighted.
- 15.9 nV/√Hz A-weighted.

For design margin, carry **10 nV/√Hz maximum equivalent VREF noise from 200 Hz to 20 kHz** as a provisional supply-design target. This is not an approved PHONO noise requirement; it is a derived internal allocation. The actual source must be assessed by integrating its measured/specified PSD through the complex reference-to-output transfer, not by checking one spot-frequency number.

No target is established here for 22–200 Hz because the tube-noise model and current partial budget do not yet cover that band.

## 4. Recommended supply approach

**Engineering recommendation:** use a dedicated regulated +80 V auxiliary bias-reference rail, separate from the +40 V heater elevation and from audio B+ decoupling. A raw divider directly from B+ is rejected as the baseline because its output follows B+ variation and shifts both follower operating points.

The supply should:
1. Be derived from a defined auxiliary winding or a properly regulated B+ source, not an unregulated divider alone.
2. Use a low-noise regulator/reference stage with enough voltage rating and fault protection for the actual upstream rail.
3. Include a local low-pass filter and reservoir at the reference output.
4. Use separate left/right RC isolation branches after the common regulated source to reduce channel-to-channel coupling; keep the two bias grids within each channel on the same local reference unless later analysis shows a benefit to separation.
5. Include series fault-limiting resistance at each grid-reference feed and define behavior for open/shorted reference, regulator failure, B+ loss and startup/shutdown.
6. Keep the 80 V grid reference physically and electrically distinct from the 40 V heater elevation; never use the grid-reference node as a heater supply.

A zener-only or unregulated resistor-divider implementation is not selected. A discrete semiconductor regulator is permissible in this auxiliary function under SYS-002; the audio signal path remains tube-based. Exact regulator devices, topology, capacitor values, transformer winding and protection are not selected until the upstream B+ architecture and applicable device ratings are known.

## 5. Provisional design targets

| Parameter | Proposed target | Classification |
|---|---:|---|
| Nominal DC output | +80.0 V | Existing candidate value; not approved |
| DC regulation across specified mains/load/temperature envelope | ±0.5 V | Derived design proposal; holds modelled Q2/Q4 current shift to about ±0.6% |
| Equivalent output noise, 200 Hz–20 kHz | ≤10 nV/√Hz flat-equivalent; verify integrated PSD through actual transfer | Provisional internal allocation, not PHONO requirement |
| Channel coupling | Separate local RC branches; quantify residual coupling | Engineering recommendation |
| Startup/shutdown and single-fault response | No unsafe H-K or grid overvoltage; fail-safe state defined | Mandatory open safety/design work |

The ±0.5 V regulation target applies to the reference at the grid-return resistor source node, not to the heater reference. The noise target must be revisited after the final measurement bandwidth and noise model are established.

## 6. Cross-checks and limitations

- The Koren DC sensitivity calculation was evaluated independently by resolving each follower at VREF offsets from −5 V to +5 V.
- The VREF noise transfer includes both grid paths and their phase relationship; the common reference source is not treated as two independent noise sources.
- The grid-return resistor calculation uses first-order JJ typical capacitance loading, not guaranteed maximum capacitance.
- Koren E88CC mismatch, actual tube spread, grid current, reference source impedance, B+ ripple, layout parasitics and startup behavior are not included in the DC sensitivity table.
- No regulator circuit has been simulated, no component has been selected, and no physical supply has been measured.

## 7. Engineering disposition

Carry a regulated, low-noise +80 V auxiliary bias-reference rail with separate local channel filtering as the leading supply architecture. Do not use an unregulated B+ divider as the final reference. Carry ±0.5 V DC regulation and 10 nV/√Hz equivalent 200 Hz–20 kHz noise as provisional design targets for detailed supply design; do not promote them to approved requirements.

No B+ source, transformer winding, regulator device, capacitor, resistor or protection circuit is approved. G2 and G5 remain OPEN.

## 8. Sources

- JJ Electronic E88CC datasheet: typical Cgk/Cga and operating limits; project transcription at docs/datasheets/JJ_E88CC_6922_DATASHEET_TRANSCRIPTION.md.
- JJ Electronic ECC83S datasheet: typical Cgk/Cga and operating limits; manufacturer PDF link in docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md.
- Candidate operating points and Koren-model provenance: docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md and analysis/phono/mm_full_chain_ac_response.py.
- Common-reference noise transfer: analysis/phono/mm_grid_reference_noise.py.

No SPICE simulation, physical measurement, safety review or gate closure is claimed.
