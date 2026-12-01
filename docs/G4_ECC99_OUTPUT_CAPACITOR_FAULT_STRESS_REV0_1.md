# ECC99 Independent-Branch Output Coupling Capacitor — Single-Fault Voltage and Energy Screen

**Revision:** 0.1  
**Date:** 2026-12-01  
**Status:** First-order fault envelope; capacitor and resistor parts not selected  
**Affected design:** G4 independent-cathode ECC99 RCA output alternative  
**Requirements:** SAFE-002, SAFE-003, OUT-006, OUT-008; G4 output-stage single-fault protection  
**Calculation:** `analysis/rca/ecc99_output_capacitor_fault_stress.py`

## 1. Objective

Check the DC voltage and stored energy imposed on each proposed 470 µF ECC99 output-coupling capacitor during a single plate-to-cathode short in its associated section. Correct the earlier 250 V capacitor-rating proposal against the provisional B+ tolerance envelope.

## 2. Circuit and fault assumptions

The isolated-branch proposal has, per ECC99 section:
- B+ nominal 250 V;
- independent cathode resistor (R_K=5.6,k\Omega);
- 22 Ω series output isolation resistor;
- 470 µF output-coupling capacitor, positive terminal toward the cathode;
- two branches join at the RCA output bus, followed by the output load and fail-safe disconnect.

Fault case: a plate-to-cathode short ties that section's cathode node to its B+ plate supply. The 5.6 kΩ cathode resistor is assumed intact and is the only DC return. The 470 µF coupling capacitor is assumed intact and therefore blocks DC from the RCA connector. This is a one-fault screen; simultaneous tube short and coupling-capacitor short are not combined.

Provisional deterministic stress inputs are B+ = 262.5 V (+5% from 250 V) and (R_K=5.544,k\Omega) (−1% from 5.6 kΩ). These are candidate screening bounds, not approved PSU or component tolerances. The actual maximum B+ is not yet known because transformer regulation, high mains, rectifier behavior, reservoir capacitance and no-load/startup conditions remain open.

## 3. Fault current and resistor dissipation

With the plate-cathode short:

[
I_{fault}=\frac{V_{B+}}{R_K},\qquad
P_{R_K}=\frac{V_{B+}^2}{R_K}
]

| Case | B+ | Rk | Fault current | Rk dissipation |
|---|---:|---:|---:|---:|
| Nominal | 250.0 V | 5.600 kΩ | 44.64 mA | 11.16 W |
| Provisional stress | 262.5 V | 5.544 kΩ | **47.35 mA** | **12.43 W** |

The resistor must tolerate the fault duration and pulse/continuous power until independent protection removes B+. No fuse, current limiter or resistor power rating is selected. Thermal mass, mounting, chassis temperature, flame behavior, PSU source impedance and fault-clearing time are required before rating this resistor.

## 4. Coupling-capacitor voltage and stored energy

The intact output capacitor is charged toward the faulted cathode voltage, which approaches B+ in this simplified short-circuit model:

[
V_{C,fault}\approx V_{B+}
]

[
E_C=\frac12 C V_C^2
]

| Case | Capacitor | DC voltage | Stored energy |
|---|---:|---:|---:|
| Normal Q point, 100.323 V | 470 µF | 100.323 V | 2.36 J |
| Nominal plate-cathode short | 470 µF | 250.0 V | 14.69 J |
| Provisional stress short | 470 µF | **262.5 V** | **16.19 J** |

**Correction:** the previously suggested 250 V capacitor rating class is not adequate even for the provisional +5% B+ stress case. It is also not adequate for any higher no-load/high-mains/startup B+ condition. The capacitor's working-voltage rating must exceed the actual maximum fault voltage with appropriate manufacturer-specified derating and transient margin. The final rating cannot be selected until the PSU maximum B+ envelope is established.

The stored-energy value is significant and must be included in the output-stage discharge and service-safety design. A bleeder alone is not proof of discharge; voltage must be verified before access.

## 5. Output protection implications

- With the coupling capacitor intact, this single plate-cathode fault charges the capacitor but does not directly apply B+ to the RCA bus at steady state.
- A separate output-coupling-capacitor short remains a distinct single fault: it can place approximately the normal cathode DC voltage on the RCA bus. The normally-open fail-safe output disconnect and DC detector remain required.
- The output disconnect does not reduce the voltage stress across the internal coupling capacitor; capacitor voltage rating and output DC protection solve different hazards.
- The 22 Ω series resistor is not a substitute for DC fault protection and does not materially limit the B+-to-cathode-resistor fault current.

## 6. Engineering disposition

1. Withdraw 250 V as a candidate capacitor rating for the 470 µF output coupling parts.
2. Carry 262.5 V only as the current provisional minimum fault-voltage calculation point, not the final maximum.
3. Determine actual high-line/no-load/startup B+ and any overshoot from the completed PSU design before selecting capacitor voltage rating.
4. Rate the 5.6 kΩ cathode resistor and per-section B+ protection for the calculated fault current, power and clearing time; do not select a fuse without the PSU source impedance, reservoir energy and fuse time-current/I²t data.
5. Preserve normally-open fail-safe RCA output disconnection and DC monitoring for a coupling-capacitor short.

No component, fuse, clamp, PSU architecture or safety decision is selected. No requirements or approved decisions are changed. G4/G5/G6 remain open.

## 7. Reproduction and limitations

Run:

`python3 analysis/rca/ecc99_output_capacitor_fault_stress.py`

This is first-order arithmetic, not SPICE or physical validation. It excludes PSU source impedance, rectifier/transformer regulation, capacitor ESR/ESL/leakage, dielectric failure physics, thermal transients, relay timing, tube grid current and all multiple-fault combinations. No safety review or hardware measurement is claimed.

## 8. Sources

1. `docs/G4_ECC99_SINGLE_FAULT_AND_ISOLATED_BRANCH_PROPOSAL_REV0_1.md`, independent 5.6 kΩ cathode branches and 470 µF output coupling topology.
2. `docs/G5_B_PLUS_RECTIFIER_COMPARISON.md`, current unresolved B+ supply envelope.
3. `docs/G6_SAFETY_ARCHITECTURE_AND_HAZARD_REGISTER.md`, stored-energy and output DC protection requirements.

No component selection, requirement verification, design approval or G4/G5/G6 gate closure is claimed.
