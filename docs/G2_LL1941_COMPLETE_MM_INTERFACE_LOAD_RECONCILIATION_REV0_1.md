# G2 — LL1941 Complete MM-Interface Load Reconciliation

**Revision:** 0.1  
**Recorded:** 2026-12-01  
**Status:** Analytical 1 kHz load-network reconciliation; resistor values are candidates only  
**Gate:** G2 PHONO MM/MC — OPEN

## 1. Objective

Reconcile the LL1941 secondary load calculations with the complete MM input interface actually used in the integrated SUT signal/noise model. The earlier resistive-only reflected-load equation omitted the 1 MΩ grid-return branch and its coupling capacitor, plus the 50 pF fixed shunt and 31.24 pF E88CC input capacitance. That omission caused the published cartridge-referred load labels and some E96 load arrangements to differ from the actual integrated network.

This report calculates the complex cartridge-referred load at 1 kHz. It does not establish transformer loaded frequency response, magnetizing inductance, noise, overload or final resistor selection.

## 2. Inputs and evidence

**LL1941 manufacturer winding data:**
- 1:16 series/series: primary DCR 1.6 Ω, secondary DCR 210 Ω.
- 1:32 parallel/series: primary DCR 0.4 Ω, secondary DCR 210 Ω.
- Ideal turns ratios 16 and 32.

Source: Lundahl LL1941 manufacturer datasheet, R101123, https://www.lundahltransformers.com/wp-content/uploads/datasheets/1941.pdf

**MM interface values from the current analytical candidate:**
- 47 kΩ secondary resistor in the MM baseline; switched out for high-load MC settings where stated.
- 50 pF fixed shunt capacitance at the transformer secondary.
- 2.2 µF series coupling capacitor from secondary to the MM input grid.
- 1 MΩ grid-return resistor.
- 31.24 pF E88CC input Miller-capacitance estimate.

These interface values are candidate assumptions, not approved requirements or measured parasitics. The 31.24 pF value is the JJ-typical first-order E88CC Miller estimate at the candidate input-stage gain; Koren model estimate is higher.

Cartridge source resistances are not part of the cartridge load impedance calculation. They affect the loaded voltage and noise, not the passive load presented to the cartridge.

## 3. Calculation

At frequency f, the load from the transformer secondary is the parallel combination of:
- the selected external secondary load resistor Rsec;
- the fixed shunt capacitance Cfixed;
- the series coupling capacitor Cc followed by the parallel combination of Rgrid and Cgrid.

`Zgrid = 1 / (1/Rgrid + j 2πf Cgrid)`

`Zbranch = 1/(j 2πf Cc) + Zgrid`

`Zsec = 1 / (1/Rsec + j 2πf Cfixed + 1/Zbranch)`

The cartridge-referred impedance, including transformer winding DCR, is:

`Zcart = Rp + (Rs + Zsec) / n²`

The values below are calculated at 1 kHz. Both the real and imaginary components are reported; this load is not purely resistive.

## 4. Fixed 47 kΩ baseline

| LL1941 connection | Cartridge-referred impedance at 1 kHz |
|---|---:|
| 1:16 | 177.681 − j4.016 Ω; magnitude 177.726 Ω |
| 1:32 | 44.420 − j1.004 Ω; magnitude 44.432 Ω |

The earlier resistive-only figures (186.0 Ω at 1:16 and 46.5 Ω at 1:32) omit the grid-return branch and capacitances. They are valid only for the simplified DCR + 47 kΩ resistor calculation, not for the complete MM interface.

The 1:16 fixed-load case remains above the DL-103 ≥100 Ω minimum and Quintet Red >20 Ω minimum. The 1:32 fixed-load case remains suitable for the Quintet Red minimum but is below the DL-103 minimum.

## 5. Corrected E96 secondary-load candidates

The ideal total resistive secondary loads for 40/100/500 Ω cartridge-referred targets remain useful synthesis references. The actual E96 arrangements below include the 1 MΩ grid return, 2.2 µF coupling capacitor, 50 pF fixed shunt and 31.24 pF grid capacitance.

| Target cartridge load | Ratio | External E96 arrangement | 47 kΩ MM resistor | Actual cartridge-referred impedance at 1 kHz | Real-part error |
|---:|---:|---|---|---:|---:|
| 40 Ω | 1:16 | 12.1 kΩ ∥ 47 kΩ | Present | 39.650 − j0.181 Ω; magnitude 39.650 Ω | −0.876% |
| 100 Ω | 1:16 | 59 kΩ ∥ 47 kΩ | Present | 101.987 − j1.296 Ω; magnitude 101.995 Ω | +1.987% |
| 500 Ω | 1:16 | 147 kΩ | Removed | 500.915 − j32.616 Ω; magnitude 501.976 Ω | +0.183% |
| 40 Ω | 1:32 | 402 kΩ ∥ 47 kΩ | Present | 40.023 − j0.813 Ω; magnitude 40.031 Ω | +0.057% |
| 100 Ω | 1:32 | 116 kΩ | Removed | 101.827 − j5.371 Ω; magnitude 101.969 Ω | +1.827% |
| 500 Ω | 1:32 | 1.24 MΩ | Removed | 501.226 − j141.481 Ω; magnitude 520.812 Ω | +0.245% |

The real-part error is calculated relative to the nominal cartridge-referred target. These are nominal 1 kHz calculations, not tolerance results.

**Cartridge constraints:**
- DL-103: 40 Ω settings are below its manufacturer-recommended ≥100 Ω load and are not acceptable DL-103 operating settings. The corrected 100 Ω settings are biased above 100 Ω nominally; the external-resistor-only ±1% corners remain above 100 Ω. Winding DCR, relay-contact and layout tolerances remain unassessed.
- Quintet Red: all listed settings are above its manufacturer-recommended >20 Ω minimum.
- The 1:32 / 500 Ω setting has a significant capacitive component at 1 kHz (−j141.5 Ω). It must not be described as a purely resistive 500 Ω load. Its full frequency-dependent impedance needs evaluation.

## 6. Independent cross-check

The load calculation was checked two ways:
1. Direct complex parallel/series impedance reduction.
2. A two-node nodal-admittance solution with the transformer secondary node driven at 1 V and the MM grid node solved through the 2.2 µF coupling capacitor and 1 MΩ ∥ 31.24 pF grid branch.

The two methods agree within 2.5 × 10⁻⁷ Ω for the listed cases (floating-point numerical difference). Primary/secondary DCR and turns-ratio reflection were then applied separately.

## 7. Engineering disposition

- Use the corrected resistor candidates only as starting values for further analytical and physical verification.
- Do not use the former 53.6 kΩ / 102 kΩ / 511 kΩ arrangements as if they achieved 100/500 Ω with the complete MM input interface.
- Retain the 47 kΩ resistor for the 40 Ω and 100 Ω settings where it is part of the calculated parallel network; switch it out for the 500 Ω settings.
- Do not approve the 40 Ω DL-103 setting.
- Do not approve any ratio or load from this calculation alone.

## 8. Required follow-on work

1. Re-run the integrated SUT partial-noise calculation using the corrected E96 load networks. The fixed 47 kΩ baseline noise result is unchanged; selectable-load noise values must be recalculated.
2. Re-run the conditional low-frequency overload analysis for the corrected selectable loads. The earlier overload table used resistive-only E96 loads and is not valid for the corrected networks.
3. Re-run the loaded-Lm sensitivity at 20 Hz using the frequency-dependent secondary load network; the earlier Lm tables remain ideal resistive target-load requirements, not results for these corrected E96 arrangements.
4. Extend the completed external-resistor tolerance analysis to winding DCR, relay contact resistance and layout parasitics when supported.
5. Include actual MM input capacitance and cable/source impedance variation in the LL1941 bench-characterization fixture.

No SPICE simulation, transformer measurement, hardware noise/overload test, component selection, requirement change or G2 gate closure is claimed.

## 9. Correction — actual 49.3 kΩ connector resistor and compensated 47 kΩ MM load (2026-12-02)

**Supersession:** The Section 5 1:16 and 1:32 low-load E96 networks and their associated cartridge-referred values are superseded by this section. The earlier calculation used a 47 kΩ external shunt resistor while also including the 1 MΩ grid-return branch behind 2.2 µF. That did not match the actual MM candidate netlist.

The actual MM candidate (simulation/phono/mm_phono_candidate.cir) and its noise/loading models use a 49.3 kΩ resistor at the common phono input node. This is intentional compensation: with the 1 MΩ grid return behind 2.2 µF, the 50 pF fixed shunt and the 31.24 pF E88CC Miller estimate (81.24 pF total input capacitance), the termination at 1 kHz is 46.957 kΩ real (magnitude 46.970 kΩ), i.e. approximately the PH-002 47 kΩ load. The 49.3 kΩ resistor must not be replaced by 47 kΩ or paralleled with an additional 47 kΩ resistor.

The corrected E96 arrangements for the complete MM interface are:

| Target label | Ratio | External resistor arrangement at common input node | 49.3 kΩ resistor | Calculated Zcart at 1 kHz |
|---:|---:|---|---|---:|
| 40 Ω | 1:16 | 12.1 kΩ ∥ 49.3 kΩ | Present | 40.005 − j0.185 Ω |
| 100 Ω | 1:16 | 59.0 kΩ ∥ 49.3 kΩ | Present | 104.571 − j1.364 Ω |
| 500 Ω | 1:16 | 147 kΩ | Removed | 500.915 − j32.616 Ω |
| 40 Ω | 1:32 | 287 kΩ ∥ 49.3 kΩ | Present | 40.016 − j0.812 Ω |
| 100 Ω | 1:32 | 116 kΩ | Removed | 101.827 − j5.371 Ω |
| 500 Ω | 1:32 | 1.24 MΩ | Removed | 501.226 − j141.481 Ω |

The 1:16 / 100 Ω state is a nominal ≥100 Ω loading candidate, not an exact 100 Ω setting: its calculated real part is 104.571 Ω at 1 kHz. This gives margin over the DL-103's ≥100 Ω recommendation under the current resistor/DCR assumptions. The 1:32 / 40 Ω added resistor changes from 402 kΩ to 287 kΩ because the actual 49.3 kΩ connector termination is retained in parallel.

Corrected frequency endpoints for the two 1:16 operating candidates:

| State | 20 Hz | 1 kHz | 20 kHz |
|---|---:|---:|---:|
| 1:16 / 100 Ω label | 100.222 − j0.034 Ω | 104.571 − j1.364 Ω | 97.790 − j25.465 Ω |
| 1:16 / 500 Ω label | 503.048 − j0.887 Ω | 500.915 − j32.616 Ω | 187.028 − j241.536 Ω |

The 100 Ω label is a nominal 1 kHz loading designation; the complex load becomes capacitive at high frequency. The 500 Ω label is also not a broadband resistive impedance.

**Affected calculations:** analysis/phono/ll1941_complete_interface_load_tolerance.py, analysis/phono/ll1941_frequency_dependent_load_sweep.py, analysis/phono/ll1941_loaded_lm_requirement.py, analysis/phono/sut_integrated_partial_noise.py, analysis/phono/e88cc_mm_selectable_load_headroom.py, and analysis/phono/mm_full_chain_selectable_load_1khz.py have been corrected to use the 49.3 kΩ physical resistor and the matching E96 branches.

**No physical measurement, SPICE simulation, or G2 gate closure is implied.**
