# ECC99 Independent-Cathode Resistor Short — Single-Fault Protection Screen

**Revision:** 0.1  
**Date:** 2026-12-01  
**Status:** Failure-mode analysis; per-section overcurrent protection unresolved  
**Affected requirements:** SAFE-002, SAFE-004, PERF-002, PERF-005; G4 output-stage fault containment  
**Calculation:** `analysis/rca/ecc99_cathode_resistor_short_fault_screen.py`

## 1. Fault under review

Each independent ECC99 section uses a single 5.6 kΩ cathode resistor to establish self-bias. If that resistor fails short, the cathode approaches ground while the grid remains connected to the approximately +96.41 V reference. The grid therefore becomes strongly positive relative to the cathode. The fault is independent of the output-coupling capacitor and may not produce an RCA DC fault if the coupling capacitor remains intact.

The normal per-section current is approximately 17.9 mA. The regulated-reference deterministic corner screen gives 17.57–18.27 mA under the provisional B+, VREF and resistor tolerances.

## 2. Model-domain check

The third-party ECC99 Koren model used for nominal Q-point calculations does not model grid current. A cathode-resistor short drives the valve far outside its normal negative-grid operating region. To demonstrate the model-domain boundary, the script evaluates partial-short sensitivity points at B+=250 V and VREF=96.41 V:

| Rk sensitivity point | Model Ia | Vgk | Model plate dissipation | Interpretation |
|---:|---:|---:|---:|---|
| 5.6 kΩ nominal | 17.91 mA | −3.91 V | 2.68 W | Normal model region |
| 1.0 kΩ | 95.06 mA | +1.35 V | 14.73 W | Positive-grid; model invalid for current sizing |
| 100 Ω | 723.90 mA | +24.02 V | 128.57 W | Deep positive-grid; physically unusable model result |

The 1 kΩ and 100 Ω cases are not predictions for a hard short. They show that the model enters positive-grid operation almost immediately as cathode resistance falls. Because grid current is omitted, the computed current and dissipation are not valid upper or lower bounds for the real fault. The model must not be used to select a fuse or current limiter for this failure.

## 3. Single-fault implication

The cathode resistor is not a fail-safe bias element if its failure mode is short circuit. A shorted resistor can cause excessive grid current and anode current, with the current then limited by the actual valve, wiring, fuse, transformer/rectifier and PSU source impedance. Those limits are not yet modeled.

The output-coupling capacitor and RCA DC monitor do not necessarily detect this fault: the output capacitor can remain intact and block DC while the valve and cathode circuit overheat.

A protective element independent of the cathode resistor is therefore required for further design investigation:
- per-section overcurrent interruption in the plate/B+ feed, or a separately justified electronic current limiter;
- DC voltage and interrupt rating based on the completed PSU maximum B+ and reservoir energy;
- time-current behavior that tolerates normal 18.27 mA maximum operating current, warm-up and startup but clears a shorted-cathode-resistor fault before tube/resistor damage;
- failure containment such that one section can be isolated without removing the other section;
- verification of fuse/limiter resistance and its effect on normal Q point, dissipation and channel symmetry.

No fuse rating can be derived yet: maximum B+, source impedance, reservoir energy, tube grid-current behavior, thermal transient limits and selected fuse time-current/I²t data are missing.

## 4. Engineering disposition

1. Add short-circuit failure of each cathode resistor to the G4 single-fault register.
2. Do not rely on the cathode resistor alone or the output DC monitor to protect against this fault.
3. Carry per-section B+ overcurrent interruption as a required protection-design task.
4. Do not select fuse current, voltage, interrupt rating or clearing time until PSU and thermal inputs are available.
5. Keep the 5.6 kΩ cathode resistor value as a candidate; this analysis does not change it or approve the independent-branch topology.

## 5. Reproduction and limitations

Run:

`python3 analysis/rca/ecc99_cathode_resistor_short_fault_screen.py`

This calculation uses a third-party Koren model only to identify when the operating point becomes positive-grid. It omits grid current and is explicitly invalid for fault-current prediction in that region. No SPICE simulation, physical measurement, fuse coordination or safety review is performed.

Sources:
- `simulation/models/JJ_Triodes_Koren.lib`, third-party ECC99 model.
- `docs/G4_ECC99_BIAS_REFERENCE_TOLERANCE_AND_FAULT_SCREEN_REV0_1.md`, normal Q-point and tolerance screen.
- `docs/G6_SAFETY_ARCHITECTURE_AND_HAZARD_REGISTER.md`, single-fault protection framework.

No component selection, requirement change or G4 safety gate closure is claimed.
