# G1 Active ECC88 XLR — Heater-reference single-fault voltage envelope

**Created:** 2026-11-30T10:17:33+02:00  
**Revision:** 0.1  
**Status:** Analytical fault-boundary screen; no reference circuit selected  
**Gate:** G1 OPEN  
**Requirements:** PSU-002, SAFE-002, SAFE-003, OUT-002  
**Parent:** `docs/G1_ACTIVE_ECC88_XLR_HEATER_REFERENCE_STARTUP_SCREEN_REV0_1.md`

## 1. Objective

Extend the preceding startup-inclusive heater-to-cathode (H-K) calculation to examine loss of heater elevation and two illustrative out-of-range reference faults. The purpose is to calculate allowable reference-voltage boundaries for the stated candidate cathode envelope, not to claim that an unspecified reference circuit has been designed or fault-tested.

## 2. Inputs and evidence class

JJ Electronic's E88CC datasheet states asymmetric H-K limits:
- Cathode positive relative to heater: 120 V.
- Heater positive relative to cathode: 60 V.

The manufacturer's two-page datasheet does not state whether these are DC, RMS AC or peak AC ratings. As in the parent screen, this calculation conservatively compares instantaneous peaks with the stated magnitudes; manufacturer interpretation remains unresolved.

Candidate assumptions inherited from the parent calculation (not approved):
- Balanced heater: 6.3 V RMS across the winding.
- Each heater end is 3.15 V RMS from the midpoint.
- Heater-end peak relative to midpoint:
  `Vh,pk = (6.3 / 2) × √2 = 4.45477 V`.
- Maximum follower cathode under the 5 V RMS differential-output candidate: 103.6979 V.
- Startup boundary: cathode at 0 V while heater may be fully energized.
- Nominal maximin heater-reference candidate: +21.84895 V DC.

No actual heater-reference divider, regulator, clamp, winding or fault circuit is specified. The +60 V and −15 V cases below are illustrative fault voltages selected to demonstrate the boundaries; they are not derived from component failure modes.

## 3. Equations and allowable reference interval

Let (V_H) be the DC heater midpoint reference and (V_{h,pk}=4.45477;V).

Worst cathode-positive stress occurs at maximum cathode voltage and the negative heater peak:

[
V_{K-H,max}=V_{K,max}-(V_H-V_{h,pk})
]

Requiring (V_{K-H,max}le120;V):

[
V_Hge V_{K,max}+V_{h,pk}-120
= -11.84733;V
]

Worst heater-positive stress occurs at startup, with cathode at 0 V and the positive heater peak:

[
V_{H-K,max}=V_H+V_{h,pk}-0
]

Requiring (V_{H-K,max}le60;V):

[
V_Hle60-V_{h,pk}=55.54523;V
]

Thus the same nominal envelope as the parent calculation is obtained:

[
oxed{-11.847;Vle V_Hle55.545;V}
]

This is a voltage boundary for the stated assumptions, not a component tolerance or certified safe operating region.

## 4. Calculated fault cases

| Case | (V_H) | Worst cathode-positive H-K at signal | Margin to 120 V | Worst heater-positive H-K at startup | Margin to 60 V |
|---|---:|---:|---:|---:|---:|
| Nominal maximin candidate | +21.849 V | 86.304 V | +33.696 V | 26.304 V | +33.696 V |
| Elevation lost / reference grounded | 0 V | 108.153 V | +11.847 V | 4.455 V | +55.545 V |
| Illustrative stuck-high fault | +60 V | 48.153 V | +71.847 V | 64.455 V | **−4.455 V** |
| Illustrative stuck-low fault | −15 V | 123.153 V | **−3.153 V** | −10.545 V | +70.545 V |

Positive margin means below the corresponding stated limit; negative margin means the illustrative limit is exceeded.

### Interpretation

1. **Loss of elevation / short to 0 V:** remains inside the calculated envelope for the stated cathode and startup bounds. The limiting margin is approximately 11.85 V at maximum cathode voltage. This is not proof that every physical failure which removes elevation produces a clean 0 V reference.
2. **Reference stuck high at +60 V:** exceeds the heater-positive limit by approximately 4.45 V at startup. Any real circuit must prevent or tolerate reference excursions above +55.55 V under the stated assumptions.
3. **Reference stuck low at −15 V:** exceeds the cathode-positive limit by approximately 3.15 V at maximum signal cathode voltage. Any real circuit must prevent or tolerate excursions below −11.85 V.
4. The nominal +21.85 V candidate is the maximin point only for the two idealized voltage boundaries. It does not account for ripple, reference tolerance, winding imbalance, cathode overshoot, tube variation or rating interpretation.

The numerical calculation is reproducible with `analysis/xlr/ecc88_heater_reference_fault_envelope.py`.

## 5. Design implications — proposals only

- A reference circuit should be bounded so its complete startup, steady-state, shutdown and credible single-fault trajectory remains inside the calculated interval with additional allowance for all omitted tolerances and transients.
- A simple divider from B+ is not automatically fail-safe: open/short resistor faults, loss of its return, B+ sequencing and reference-node capacitance must be traced in the actual circuit.
- A grounded-reference fallback is less severe than either illustrative out-of-range fault for this candidate envelope, but still leaves only 11.85 V nominal H-K margin at maximum cathode excursion before other tolerances.
- A clamp or crowbar proposal cannot be selected without a complete schematic, normal operating current, fault energy, device ratings, failure mode and interaction with the heater winding insulation.
- Heater winding-to-core and winding-to-other-secondary insulation must be assessed for the elevated common-mode voltage under the applicable product-safety standard and actual construction. This calculation does not establish insulation suitability.

## 6. Limitations and unresolved items

- JJ's AC/DC interpretation of the H-K ratings remains unconfirmed.
- The E88CC Koren model has not been validated against digitized JJ plate and transfer curves; the 103.6979 V cathode maximum is therefore a candidate-model result, not a guaranteed circuit bound.
- The heater waveform is assumed balanced and sinusoidal; winding regulation, mains range, imbalance, harmonic content and artificial midpoint movement are omitted.
- No reference circuit exists in the controlled design, so actual open/short/high/low component faults, failure probabilities, fault energy and recovery behavior cannot yet be calculated.
- No B+ ramp, heater ramp, shutdown or cathode transient simulation has been run.
- No SPICE/LTspice simulation, Monte Carlo, physical measurement or qualified safety review is claimed.

## 7. Verification plan

1. Freeze a proposed heater winding and reference schematic only after the remaining architecture dependencies are resolved.
2. Enumerate each resistor, semiconductor, connector and winding open/short fault and trace the resulting reference voltage.
3. Calculate startup/shutdown trajectories and worst H-K voltage with heater voltage, mains, component tolerances and tube cathode extremes.
4. Simulate the actual reference and heater network with preserved model provenance, directives, logs and raw data.
5. Review insulation and single-fault behavior against the applicable standard with a qualified product-safety engineer.
6. Verify prototype H-K waveforms only under competent supervision with suitable rated equipment and procedures.

**Disposition:** the 0 V reference-loss case passes this limited voltage-boundary screen; the illustrative +60 V and −15 V faults do not. This does not select a reference circuit or pass a safety review. G1 remains OPEN.

## 8. Sources

- JJ Electronic, *E88CC R.F. double triode*, page 1, official datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf
- Parent calculation: `docs/G1_ACTIVE_ECC88_XLR_HEATER_REFERENCE_STARTUP_SCREEN_REV0_1.md`
- Candidate cathode envelope: `docs/G1_ACTIVE_ECC88_DIFFERENTIAL_PROPOSED_OPERATING_POINT_REV0_1.md`
