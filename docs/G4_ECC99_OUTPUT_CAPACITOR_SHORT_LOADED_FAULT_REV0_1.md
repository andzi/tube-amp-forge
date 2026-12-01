# ECC99 Output-Coupling Capacitor Short — Loaded DC Fault Screen

**Revision:** 0.1  
**Date:** 2026-12-01  
**Status:** Quasi-static single-fault analysis; DC detector and relay remain proposals  
**Affected requirements:** OUT-007, OUT-008, SAFE-004, PERF-002, PERF-005  
**Calculation:** `analysis/rca/ecc99_output_capacitor_short_loaded_fault.py`

## 1. Objective

Quantify the consequence of a shorted 470 µF output-coupling capacitor in one independent ECC99 branch, including the 10 kΩ acceptance load. Determine whether the fault is only an output DC hazard or also changes tube operating dissipation.

## 2. Fault model

For the affected branch, a shorted output capacitor connects the ECC99 cathode through its 22 Ω series resistor to the RCA bus. The 10 kΩ output load is then a DC path to signal ground. The healthy branch's 470 µF capacitor remains open at DC and does not provide a DC return.

The affected section's effective DC cathode load is:

[
R_{K,eff}=R_K\parallel(R_{LOAD}+R_{ISO})
]

The Koren operating point is re-solved using this effective resistance. The RCA bus voltage is:

[
V_{RCA}=V_K\frac{R_{LOAD}}{R_{LOAD}+R_{ISO}}
]

Inputs:
- third-party JJ ECC99 Koren model;
- B+ 237.5–262.5 V;
- VREF 95.9099–96.9099 V;
- Rk 5.544–5.656 kΩ;
- Riso=22 Ω;
- Rload=10 kΩ.

The corners are deterministic screening bounds, not approved tolerances or a statistical worst-case.

## 3. Calculated fault envelope

Across all eight combinations:

| Quantity | Minimum | Maximum |
|---|---:|---:|
| Affected section current | 27.237 mA | 28.129 mA |
| Affected section average plate dissipation | 3.787 W | **4.560 W** |
| RCA DC voltage | 98.233 V | **100.215 V** |
| RCA load current | 9.823 mA | 10.021 mA |
| RCA load power | 0.965 W | 1.004 W |
| Cathode-resistor dissipation | 1.715 W | 1.818 W |

At the worst plate-dissipation corner (B+=262.5 V, VREF=96.9099 V, Rk=5.544 kΩ):
- normal operation: 18.186 mA, 2.940 W plate dissipation;
- capacitor-short fault: 28.129 mA, 4.560 W plate dissipation;
- RCA connector bus: approximately 100.2 V DC into 10 kΩ.

The shorted-capacitor fault therefore has two consequences:
1. approximately 100 V DC appears at the RCA bus if the output disconnect remains closed;
2. the affected ECC99 section exceeds the conservative 3.5 W/section continuous working limit in the stated Koren model.

This is not merely an external equipment-protection issue. The 10 kΩ load also increases the affected section's DC current and plate dissipation.

## 4. Protection implication

A normally-open, de-energize-to-mute output relay placed between the internal RCA bus and the connector removes the 10 kΩ DC load when the monitor trips. With the connector load disconnected, the shorted capacitor no longer provides a DC load path through the output bus and the affected section returns toward its normal cathode-resistor operating point.

The DC monitor must sense the internal output bus **before** the series relay, otherwise an open relay would isolate the detector from the fault. The relay's default state must be open on loss of auxiliary power or detector supply.

A single relay contact welded closed would defeat this protection path. A redundant disconnect or independently justified current-limiting/fault-shutdown method must be assessed. No relay topology is selected here.

The DC detector threshold and response time remain open because the requirements do not yet define:
- maximum normal output DC offset and warm-up drift;
- permissible DC at connected power-amplifier inputs;
- detector filtering and immunity to 10 Hz full-level audio;
- allowable fault duration before ECC99 plate dissipation becomes thermally unacceptable.

A threshold cannot be finalized from the approximately 100 V fault level alone; it must also avoid nuisance trips during normal startup and signal conditions.

## 5. Engineering disposition

1. Treat output-coupling-capacitor short as a single fault that can over-dissipate the affected ECC99 section under the 10 kΩ load.
2. Retain the SAFE-004 normally-open fail-safe output disconnect and DC detector as mandatory engineering work.
3. Sense the internal RCA bus upstream of the output relay; make relay power-loss behavior de-energize-to-mute.
4. Evaluate single welded-contact failure and whether two independent series disconnect elements are required.
5. Establish the normal DC offset/warm-up envelope and downstream amplifier DC tolerance before selecting detector threshold and time response.
6. Verify the tube's short-duration plate overload and cathode resistor thermal response using manufacturer data; the steady-state model alone cannot set a safe trip-time limit.

No detector, threshold, timing, relay, fuse or component is selected. No requirements or approved decisions are changed. SAFE-004 and G4 remain open.

## 6. Reproduction and limitations

Run:

`python3 analysis/rca/ecc99_output_capacitor_short_loaded_fault.py`

The calculation is quasi-static and uses a third-party Koren model. It excludes grid current, tube/section spread, ageing, cathode thermal transients, PSU impedance, relay timing, capacitor leakage and failure physics. No SPICE simulation, physical measurement or safety review is claimed.

## 7. Source

- `simulation/models/JJ_Triodes_Koren.lib`, ECC99 subcircuit parameters.
- `docs/G4_ECC99_SINGLE_FAULT_AND_ISOLATED_BRANCH_PROPOSAL_REV0_1.md`, independent-cathode output topology.
- `docs/REQUIREMENTS.md`, OUT-007/OUT-008 and SAFE-004.
