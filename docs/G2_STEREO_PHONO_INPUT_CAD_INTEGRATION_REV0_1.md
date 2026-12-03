# G2 — Stereo LL1941 / MM Input CAD Capture and RIAA Interface

**Revision:** 0.1  
**Recorded:** 2026-12-03  
**Status:** CAD source generator and CI checks staged; native KiCad export/ERC result pending  
**Requirements:** SYS-001, IN-002, IN-003, IN-006, PH-001–PH-005, EMC-001  
**Gate:** G2 OPEN

## 1. Scope and architecture

This sheet integrates the stereo input boundary with the existing shared tube MM/RIAA chain. It does not redraw the downstream E88CC/ECC83S RIAA stages; it terminates at the PHONO_RIAA_IN_L and PHONO_RIAA_IN_R interfaces for those existing channels.

Each channel contains one unbalanced MC RCA connector and one LL1941 transformer in the manufacturer's 1:16 series/series connection; one MM RCA input; a break-before-make MM/MC source-selection contact abstraction; the common input termination and selectable secondary-load branches; the 2.2 µF coupling capacitor and 1 MΩ grid-return branch to the existing E88CC MM/RIAA input; and a two-pin output interface to the existing RIAA stage.

Left and right signal paths are separately named. Their input-ground returns use the common local IGND_IN node as specified by the current input-ground schedule. The input-ground trunk and chassis/PE remain distinct domains.

## 1A. Existing MM/RIAA electrical interface cross-check

The available RIAA implementation evidence is currently a **single-channel** LTspice-compatible candidate, `simulation/phono/mm_phono_candidate.cir`; the repository does not yet contain a stereo RIAA KiCad sheet or a two-channel RIAA schematic. The input CAD therefore defines matched left/right connector interfaces to the per-channel RIAA input, rather than claiming that a complete stereo RIAA CAD sheet already exists.

The connector-level crosswalk to the existing per-channel candidate is:

| Input CAD reference/net | Existing MM candidate node/component | Function |
|---|---|---|
| J_MM_L/R pin 1 → K_SRC_L/R pin 3 | VMM / Rcar → IN | MM cartridge source; cartridge impedance remains external to the preamplifier |
| R49_L/R and K49_L/R | Rload IN 0 49.3 kΩ | 49.3 kΩ MM input termination when K49 is closed |
| C_SH_L/R | Cinput IN 0 50 pF | Internal input-capacitance allowance |
| C_IN_L/R pin 2 / PHONO_RIAA_IN_L/R | Cinput_couple IN G1 2.2 µF; node G1 | Coupled E88CC first-grid input |
| R_GRID_L/R | Rgrid1 G1 0 1 MΩ | E88CC input-grid return |
| J_RIAA_L/R pin 2 | Local 0 reference in the single-channel model | Local input/RIAA return, represented by IGND_IN in the CAD |

For MM operation the intended load-bank state is K49 closed and K12/K59/K147 open, reproducing the candidate's 49.3 kΩ shunt. The 40 Ω, 100 Ω and 500 Ω states apply to the LL1941 SUT path and use the states in Section 3. Relay-control truth table, coil circuit, power-loss state and switching timing are not yet designed; the schematic shows contact abstractions only.

**47 kΩ requirement reconciliation:** PH-002 specifies a 47 kΩ MM load. The physical 49.3 kΩ resistor in the CAD is intentional, not an accidental substitution: with the 1 MΩ grid-return branch behind the 2.2 µF coupling capacitor, the 50 pF fixed shunt and the 31.24 pF JJ-typical E88CC Miller estimate (81.24 pF total input capacitance), the calculated termination at 1 kHz is 46.957 kΩ real (magnitude 46.970 kΩ). This compensation is already carried in the LL1941 complete-interface and MM loading analyses. Do not replace R49 with 47 kΩ or add another 47 kΩ shunt; either change would invalidate the existing load-network calculations. The 100 pF capacitance figure remains a proposal, not an approved PH-002 requirement; the 50 pF C_SH value is a model allowance and the actual total input capacitance remains dependent on tube and wiring capacitances.

This cross-check establishes the input-side component/value/node correspondence only. It does not establish a stereo RIAA schematic, tube-symbol pin mapping, complete power wiring, or end-to-end netlist continuity through the E88CC/ECC83S stages. Those require the actual stereo RIAA CAD capture and a generated top-level netlist. No SPICE run is claimed for the existing .cir candidate.

## 2. LL1941 pin assignment

The schematic's custom 10-pin symbol preserves the manufacturer component-side numbering:
- Pin 1 linked to pin 4 (T1_PRI_CT_L/R); this primary series midpoint is not grounded.
- Pin 2 to MC coax shell and IGND_IN.
- Pin 5 to MC RCA centre.
- Pin 6 to the MC source-selection contact.
- Pins 10 and 7 linked as the secondary series connection.
- Pins 9 and 8 (secondary cold and can/core) to IGND_IN.
- Pin 3 explicitly marked no-connect in the current manufacturer connection schedule.

The custom symbol is a terminal-map symbol, not a mechanical footprint. No LL1941 footprint is assigned because mounting pitch, body orientation and actual PCB land pattern have not yet been checked against the selected transformer hardware and its component-side drawing.

**Primary source:** Lundahl LL1941 datasheet R101123, pin layout and 1:16 serial/serial drawing: https://www.lundahltransformers.com/wp-content/uploads/datasheets/1941.pdf

## 3. Source selection and loading

The sheet uses functional relay-contact abstractions; it does not select a relay manufacturer/part or claim that coil drive, timing, contact ratings or fail-safe state are complete.

- K_SRC_L/R selects either MM RCA hot or LL1941 secondary pin 6 to the common INPUT_NODE.
- The source selector is required to be break-before-make.
- The 49.3 kΩ connector termination is in series with normally-closed K49.
- 12.1 kΩ, 59.0 kΩ and 147 kΩ branches are each in series with normally-open K12, K59 and K147.
- Only one selectable load branch may be active at a time.

| Load label | K49 | K12 | K59 | K147 |
|---|---|---|---|---|
| 40 Ω | Closed | Closed | Open | Open |
| 100 Ω | Closed | Open | Closed | Open |
| 500 Ω | Open | Open | Open | Closed |

The labels are cartridge-referred nominal targets for 1:16 and are not exact component values. The corrected complete-interface calculated values are 40.005 − j0.185 Ω, 104.571 − j1.364 Ω and 500.915 − j32.616 Ω at 1 kHz. These are model results, not measured loads or an approved PH-003 range.

C_SH=50 pF is retained only as a model allowance, not a final physical capacitor. C_IN=2.2 µF and R_GRID=1 MΩ connect the shared MM/RIAA input interface. Cable, connector, relay, PCB and tube input capacitances still require final reconciliation.

## 4. Explicit isolated ground boundary

The schematic names the local input return IGND_IN. It is not connected on this sheet to PHONO_SIG_GND_TRUNK, chassis or protective earth (PE).

J_GND_BOUNDARY exposes IGND_IN and PHONO_SIG_GND_TRUNK as two separate terminals. It intentionally does not short them. This preserves the unresolved system-level single-point signal-ground connection decision rather than guessing it in the phono input sheet. No local RCA-shell-to-chassis, transformer-can-to-chassis or IGND_IN-to-PE connection is added.

This is an explicit interface boundary, not a claim that the complete product's signal-ground return is already closed. G1/G6 must define the signal-ground trunk connection and chassis bond before PCB release. PE remains directly bonded to chassis under the project safety architecture; this input sheet must not alter that requirement.

## 5. Signal-ground interface reconciliation with G1/G6

The current G1 architecture places the MM and MC front ends ahead of the common line-level source selector, but it does not approve a detailed phono signal-ground/chassis topology. G6 requires PE/chassis bonding to be independent of the audio signal-ground scheme and defers any intentional signal-ground-to-chassis connection or engineered network until the complete current-loop analysis.

Accordingly, this sheet defines, but does not close, the system ground interface:

- IGND_IN is the local low-level input return shared by the left/right input connectors, LL1941 secondary cold and can/core returns, selectable load branches, coupling-capacitor shunt allowance, 1 MΩ grid returns and the existing stereo RIAA input-return pins.
- J_GND_BOUNDARY pin 1 exposes IGND_IN; pin 2 exposes PHONO_SIG_GND_TRUNK. They are separate nets on this sheet. This connector is an interface boundary, not a local net tie.
- The top-level stereo architecture must carry PHONO_SIG_GND_TRUNK to the system signal-ground trunk and explicitly document the eventual return path. The point and implementation of any signal-ground-to-chassis connection remain open under G6 pending current-loop/EMC analysis.
- Protective earth remains a separate safety conductor bonded directly to chassis under the project safety architecture. This phono sheet creates no PE or chassis connection and must not be used to lift or interrupt PE.

This preserves the requested isolated IGND_IN boundary without inventing an unapproved G1/G6 grounding decision. The system-level signal-ground return and chassis bond are not yet closed; PCB release remains blocked on that integration and qualified G6 review.

## 6. CAD artifacts and checks

The reproducible generator is scripts/cad/generate_stereo_phono_input.py. It emits:
- hardware/phono_input/stereo_phono_input.sch — KiCad legacy schematic source, readable/importable by KiCad and convertible to the current native S-expression format;
- hardware/phono_input/TAF.lib — project-local symbols;
- hardware/phono_input/sym-lib-table — local legacy symbol-library mapping.

scripts/cad/check_stereo_phono_netlist.py checks the exported KiCad XML netlist for the LL1941 pin map, both source paths, common load node, MM/RIAA output interface and isolated ground boundary. .github/workflows/phono-input-cad.yml installs KiCad CLI, generates the schematic, exports the netlist, runs these assertions and KiCad ERC, then commits the generated CAD and reports.

**Release controls:** all footprints are intentionally blank; relay contacts are abstractions; no PCB is included. Native CAD generation, netlist export and ERC must be evidenced by the workflow report before any of those checks are called passed. No physical LL1941 measurement, SPICE simulation, relay timing test, hum test or safety validation is claimed.