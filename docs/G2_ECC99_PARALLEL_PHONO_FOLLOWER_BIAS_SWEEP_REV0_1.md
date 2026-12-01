# G2 — ECC99 Parallel Final-Follower Bias Sweep

**Revision:** 0.1  
**Recorded:** 2026-11-30T23:59:58+02:00 (Europe/Vilnius)  
**Status:** Exploratory Koren-model sweep; provisional −7.5 V target recommended  
**Gate:** G2 PHONO / G5 PSU — OPEN

## 1. Objective

Select a better provisional Q4 bias target for the exploratory ECC99 parallel follower. The comparison uses the 5× Quintet Red / LL1941 1:16 case, corresponding to 4.6006 V RMS at the Q4 grid. The objective is to retain positive-grid margin while keeping output impedance, current and distortion reasonable.

## 2. Compared operating points

All cases use:
- B+ = 250 V.
- Grid reference = +80 V.
- Two ECC99 sections paralleled per channel.
- 22 Ω cathode ballast per section.
- 100 kΩ AC output load and 22 µF coupling capacitor.
- JJ ECC99 third-party Koren model; grid current is not represented.

| Parameter | Vgk = −7.0 V | Vgk = −7.5 V | Vgk = −8.0 V |
|---|---:|---:|---:|
| Vpk | 163.0 V | 162.5 V | 162.0 V |
| Ia per section | 2.3743 mA | 1.2512 mA | 0.6145 mA |
| gm per section | 2.7195 mS | 1.6116 mS | 0.8636 mS |
| rp per section | 7.295 kΩ | 11.770 kΩ | 20.926 kΩ |
| Common cathode resistor | 18.310 kΩ | 34.954 kΩ | 71.587 kΩ |
| Output resistance | 184.2 Ω | 303.1 Ω | 555.3 Ω |
| Per-section plate dissipation | 0.387 W | 0.203 W | 0.100 W |
| Maximum instantaneous Vgk at 4.6006 V RMS drive | −6.623 V | −7.110 V | −7.586 V |

## 3. Quasi-static nonlinear results

Each case was evaluated over 4096 equally spaced phases at 4.6006 V RMS input. The output load was included in the common cathode-node equation.

| Result | −7.0 V | −7.5 V | −8.0 V |
|---|---:|---:|---:|
| Output RMS | 4.3277 V | 4.3191 V | 4.3015 V |
| H2–H10 THD | 0.03742% | 0.04424% | 0.06116% |
| Per-section current range | 2.1767–2.5722 mA | 1.1334–1.3693 mA | 0.5417–0.6875 mA |
| Instantaneous Vgk range | −7.386 to −6.623 V | −7.901 to −7.110 V | −8.429 to −7.586 V |

The earlier Vgk estimates treated the cathode as fixed and are withdrawn. The corrected solver evaluates instantaneous Vgk from the grid voltage minus the section cathode voltage, including its 22 Ω ballast drop. All three bias candidates remain well below Vgk=0 at the 4.6006 V RMS drive. The −7.0 V case gives the lowest modelled THD and output impedance; the −8.0 V case has higher output resistance and lower current; −7.5 V remains an intermediate trade-off, but its selection is not based on a 0.994 V grid margin.

## 4. Provisional disposition

Carry **Vgk = −7.5 V** as the provisional ECC99 Q4 target for manufacturer-curve validation. At the 4.6006 V RMS drive, the corrected nonlinear Koren solution gives instantaneous Vgk from −7.901 to −7.110 V, modelled output resistance of 303 Ω into the 100 kΩ load and H2–H10 THD of 0.04424%.

This is not an approved operating point. The current model predicts only 1.251 mA per section at Vpk=162.5 V / Vgk=−7.5 V. The exact current, resistor and transconductance must be recalculated from calibrated JJ curves. Do not select the 34.954 kΩ cathode resistor from this model-only sweep.

## 5. Updated nominal power impact at −7.5 V

- ECC99 Q4 current: 2 × 1.25124 mA = 2.50248 mA/channel; 5.00496 mA stereo.
- PHONO 250 V rail current: 9.66683 mA stereo.
- PHONO 180 V rail current: 24.01368 mA stereo.
- PHONO total mixed-rail current: 33.68051 mA.
- PHONO nominal DC power: 6.73917 W.
- PHONO heater load remains 17.64 VA stereo.

Replacing the former 4.01815 mA stereo ECC83S Q4 load adds only 0.98682 mA to the 250 V system rail. The revised system B+ candidate is 204.391–223.891 mA DC, subject to all the same unclosed G5 conditions.

## 6. Limitations

- The ECC99 Koren model is not validated around this low-current region; the typical point at 150 V / −4 V / 18 mA is not sufficient validation.
- The model does not include grid current or realistic clipping recovery.
- THD is quasi-static H2–H10 only, not a frequency-domain or transient SPICE result.
- Tube variation, ageing, section mismatch, resistor tolerances, output-load variation, parasitic capacitance, ECC99 noise and physical measurements are not included.
- The 5× signal stress is an engineering assumption, not an approved groove-velocity requirement.

No model validation, SPICE simulation, physical measurement or safety review is claimed.


## Q3 loading clarification — 2026-12-01

The 4.6006 V RMS input used for this bias sweep is retained as a standalone Q4 capability stress point. It was originally associated with the full-chain 5× Quintet Red / LL1941 1:16 case using a 1 MΩ Q3 load. The proposed Q4 grid-return resistor loads Q3 through the 22 µF coupling capacitor, so the actual full-chain drive is lower for grid returns below 1 MΩ: approximately 3.868 V RMS at 200 kΩ and 4.367 V RMS at 470 kΩ. See docs/G2_ECC99_Q3_LOAD_AND_FULL_CHAIN_GAIN_CORRECTION_REV0_1.md. The −7.5 V bias sweep remains a standalone stress comparison; its reported 4.6006 V input is not the corrected full-chain signal for the 200 kΩ or 470 kΩ options.
