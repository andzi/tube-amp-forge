# G2 — ECC99 Phono Final-Follower Power-Budget Impact

**Revision:** 0.2  
**Recorded:** 2026-11-30T23:59:58+02:00 (Europe/Vilnius)  
**Status:** Conditional nominal load calculation for exploratory −7.5 V candidate  
**Supersedes:** Revision 0.1, which used the initial −7.0 V model point  
**Gate:** G2 PHONO / G5 PSU — OPEN

## 1. Objective

Reconcile the provisional −7.5 V ECC99 parallel Q4 candidate with the existing PHONO and system B+/heater budgets. The exact point remains model-dependent and is not approved pending JJ curve validation.

## 2. PHONO B+ branch currents

Existing candidate stage currents:
- E88CC Q1 input gain: 1.6313 mA/channel, 250 V domain.
- E88CC Q2 RIAA follower: 12.0068 mA/channel, 180 V domain.
- ECC83S Q3 post-RIAA gain: 0.6997 mA/channel, 250 V domain.

Provisional ECC99 Q4 at Vgk=−7.5 V:
- Koren-model current: 1.25124 mA per section.
- Two parallel sections: 2.50248 mA/channel.
- Stereo Q4 current: 5.00496 mA.

Updated PHONO current:
| Rail | Included stages | Stereo current | Nominal DC power |
|---|---|---:|---:|
| 250 V | Q1 E88CC + Q3 ECC83S + Q4 ECC99 pair | 9.66683 mA | 2.41671 W |
| 180 V | Q2 E88CC followers | 24.01368 mA | 4.32246 W |
| **Total** | — | **33.68051 mA** (mixed rails) | **6.73917 W** |

The 250 V current increases by 0.98682 mA stereo compared with the former ECC83S Q4 point. Do not multiply the mixed-rail current by one voltage; power is summed by rail.

## 3. Heater impact

The candidate phono complement:
- 2 × E88CC: 0.60 A at 6.3 V.
- 2 × ECC83S: 0.60 A at 6.3 V.
- 2 × ECC99 (one per channel): 1.60 A at 6.3 V.

Total PHONO heater load = 2.80 A × 6.3 V = **17.64 VA**, versus the former 7.56 VA. Increment = **10.08 VA**. The ECC99 sections are electrically paralleled but share one heater per envelope.

## 4. System B+ envelope update

The previous G5 system candidate was 203.404–222.904 mA DC, split:
- 250 V rail: 96.590–96.690 mA.
- 180 V rail: 106.814–126.214 mA.

Replacing the former stereo ECC83S Q4 current (4.01815 mA) with the ECC99 pair current (5.00496 mA) adds 0.98682 mA to the 250 V rail:

| Candidate rail | Updated current | Updated nominal DC power |
|---|---:|---:|
| 250 V | 97.577–97.677 mA | 24.394–24.419 W |
| 180 V | 106.814–126.214 mA | 19.227–22.719 W |
| **Total** | **204.391–223.891 mA** | **43.621–47.138 W** |

The upper DC current is 26.109 mA below the cited 250 mA GZ34S capacitor-input examples. This is not a design margin: rectifier RMS/peak current, transformer regulation, first-capacitor charging, high mains, startup, temperature and tube spread remain unresolved. The optional 0D3/VR150 case would rise to approximately 253.78 mA and remains excluded.

## 5. System heater envelope update

The previous audio/indicator heater subtotal was 40.32 VA. Adding two ECC99 phono followers gives:
- Updated audio/indicator subtotal: **50.40 VA**.
- With separate EZ81 6.3 V / 1.0 A rectifier heater: **56.70 VA**.
- With separate GZ34S 5 V / 1.9 A rectifier heater: **59.90 VA**.

These are nominal heater voltage × current sums, not transformer ratings. Winding partition, RMS current, heater voltage under load, regulation, temperature rise, startup and margin are not established.

## 6. Engineering disposition

Carry 33.6805 mA mixed-rail PHONO current, 6.7392 W nominal PHONO DC power and 17.64 VA PHONO heater load as the conditional −7.5 V ECC99 candidate budget. Carry 204.391–223.891 mA system B+ DC and 50.40 VA audio/indicator heater load, excluding rectifier heater.

Do not size or select a transformer, rectifier, winding, reservoir capacitor or filter from these DC sums. The ECC99 Q4 point is not validated against manufacturer curves and may change materially.

## 7. Sources and limitations

- ECC99 −7.5 V candidate: docs/G2_ECC99_PARALLEL_PHONO_FOLLOWER_BIAS_SWEEP_REV0_1.md.
- Existing PHONO currents: docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md.
- Existing system B+ and heater envelopes: docs/G5_B_PLUS_RECTIFIER_COMPARISON.md and docs/G5_HEATER_SUPPLY_ANALYSIS.md.
- JJ ECC99 datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc99.pdf.

No transformer RMS-current calculation, rectifier simulation, SPICE simulation, physical measurement or safety review is claimed.
