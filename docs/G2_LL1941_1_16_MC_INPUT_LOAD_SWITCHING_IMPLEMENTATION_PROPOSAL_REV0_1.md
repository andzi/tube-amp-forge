# G2 — LL1941 1:16 MC Input and Secondary-Load Switching Proposal

**Revision:** 0.1  
**Recorded:** 2026-12-02  
**Status:** Engineering implementation proposal; no load-selector or grounding approval  
**Gate:** G2 PHONO — OPEN

## 1. Objective and boundary

Define the minimum practical input/load arrangement around the already-selected LL1941 transformer, using its 1:16 series-primary / series-secondary connection as the working MC candidate. This is an implementation proposal for the preamplifier—not a transformer-selection exercise, test-fixture design, or construction authorization.

The proposal retains the existing shared MM/RIAA chain. It does not change the approved requirements baseline, approve PH-003's proposed 40–500 Ω range, freeze a relay part, or close G2.

## 2. Manufacturer connection and grounding constraints

Source: Lundahl, LL1941 datasheet R101123, one-page manufacturer drawing:
https://www.lundahltransformers.com/wp-content/uploads/datasheets/1941.pdf

Use the manufacturer's **serial-primary / serial-secondary 1:16 drawing exactly**, viewed from the component side as labelled. Do not infer terminal orientation from a board-bottom view or lead colour.

The manufacturer states for the 1:16 arrangement:
- the cartridge is grounded through the primary centre tap;
- for an unbalanced phono input, pins 9 and 8 are connected to input ground;
- where the cartridge cable is unbalanced/coaxial, ground the cartridge through pin 2 and **not** through pins 1+4;
- pin 8 is identified as can + core.

These instructions are not permission to bond signal ground arbitrarily to chassis or protective earth. Pin 9 and pin 8 are connected to the designated low-level input-ground node as the datasheet specifies. The relationship between that node, chassis and PE must follow the preamplifier's single-point/controlled bonding plan. PE must remain protective and must never be lifted or used as an audio return.

The datasheet's 3 kV winding-to-winding and 1.5 kV winding-to-core isolation statements are component data, not a system insulation/safety certification.

## 3. MC load network at the common phono input node

Use the existing complete-MM-interface model:
- 49.3 kΩ connector termination resistor; in parallel with the 1 MΩ grid-return branch through 2.2 µF, the effective resistive load is approximately 47.0 kΩ at 1 kHz;
- 50 pF fixed shunt allowance at the common input node;
- 2.2 µF coupling capacitor to the MM grid;
- 1 MΩ grid return;
- 31.24 pF E88CC input Miller estimate;
- Current calculated capacitance baseline: 50 pF fixed + 31.24 pF estimated Miller = 81.24 pF, before cable/PCB/relay parasitics. PH-002's 100 pF input capacitance remains proposed, not approved; a separate 100 pF sensitivity sweep is recorded in docs/G2_LL1941_FREQUENCY_DEPENDENT_LOAD_SWEEP_REV0_1.md.
- LL1941 1:16 nominal winding DCR: 1.6 Ω primary and 210 Ω secondary.

The source selector routes either the MM cartridge input or the LL1941 secondary (MC mode) to one common low-level input node. The termination/load bank and 50 pF shunt are connected across that common node, ahead of the 2.2 µF series coupling capacitor. Thus the same 49.3 kΩ resistor supplies the MM termination in MM mode and the baseline secondary termination in MC mode; it is not duplicated as a second 47 kΩ resistor. Keep the physical resistor loop short and away from heater, rectifier, mains and digital/RF wiring. Do not add front-panel wiring to the high-impedance secondary node.

### Candidate states

| Mode | 49.3 kΩ branch | Additional branch | Calculated cartridge-referred load at 1 kHz |
|---|---:|---:|---:|
| MM input | connected | none | 49.3 kΩ connector resistor plus coupled 1 MΩ grid return (approximately 47.0 kΩ effective at 1 kHz); MM cartridge selected |
| MC, 40 Ω | connected | 12.1 kΩ | 40.005 − j0.185 Ω |
| MC, 100 Ω | connected | 59.0 kΩ | 104.571 − j1.364 Ω |
| MC, 500 Ω | disconnected | 147 kΩ | 500.915 − j32.616 Ω |

The 40 Ω state is **not suitable for the Denon DL-103**, whose cited manufacturer recommendation is at least 100 Ω. It is only a possible setting for cartridges whose specified minimum load permits it. The 500 Ω value is a nominal 1 kHz target, not a broadband resistive impedance.

At 20 Hz and 20 kHz, the current model gives:
- 100 Ω state: 104.590 − j0.037 Ω at 20 Hz; 97.790 − j25.465 Ω at 20 kHz.
- 500 Ω state: 503.048 − j0.887 Ω at 20 Hz; 187.028 − j241.536 Ω at 20 kHz.

Thus the load labels describe nominal 1 kHz resistive targets. Cable and actual MM-input capacitance, cartridge impedance, and transformer parasitics alter the broadband complex load. These figures are calculations from the current 81.24 pF interface model, not measured cartridge-terminal impedance.

## 4. Relay implementation proposal

A four-contact load bank can realize the states without putting relay contacts in series with the cartridge signal path:

- **K49.3:** one normally-closed contact connects the 49.3 kΩ connector termination. It is opened only for the 500 Ω state.
- **K12:** one normally-open contact adds 12.1 kΩ for the 40 Ω state.
- **K59:** one normally-open contact adds 59.0 kΩ for the 100 Ω state.
- **K147:** one normally-open contact adds 147 kΩ for the 500 Ω state.

All resistor returns connect to the common input-ground return node defined by the LL1941 1:16 connection drawing when MC is selected, and by the MM input-ground plan when MM is selected. Only one of K12, K59 or K147 may be commanded closed at a time. K49.3 remains closed for MM, MC-40 and MC-100; K49.3 opens only when K147 is selected.

| State | K49.3 (NC 49.3 kΩ) | K12 (NO 12.1 kΩ) | K59 (NO 59 kΩ) | K147 (NO 147 kΩ) |
|---|---|---|---|---|
| Power-off / default | closed | open | open | open |
| MM | closed | open | open | open |
| MC 40 Ω | closed | closed | open | open |
| MC 100 Ω | closed | open | closed | open |
| MC 500 Ω | open | open | open | closed |

This gives a 49.3 kΩ connector resistor plus the coupled 1 MΩ grid-return default termination (approximately 47.0 kΩ effective at 1 kHz) if relay control power is absent. It does not guarantee correct loading under welded/open contact faults; those remain ordinary functional failure modes to be assessed with the selected relay and control implementation.

### Switching sequence

Mute the audio path before changing MC load state and keep it muted until relay settling is complete. Enforce break-before-make between K12 and K59. For transitions to 500 Ω, open any 12.1 kΩ/59 kΩ branch before changing K49.3/K147. For transitions from 500 Ω, restore K49.3 before removing K147, then select the 40 Ω or 100 Ω shunt branch. This avoids an unintended high-impedance/open-secondary interval during normal commanded transitions.

The source-selection relay routes MM or MC to the common input node; the load relays switch only shunt-load branches, not the cartridge signal conductor. Select sealed low-level signal relays with manufacturer-specified contact material suitable for dry-circuit service, low contact resistance, low capacitance and adequate lifetime. Exact relay model, coil drive, contact ratings and parasitic capacitance are not selected here.

## 5. Tolerance and loading margin

The existing complete-interface tolerance screen is the controlling calculation record:
`analysis/phono/ll1941_complete_interface_load_tolerance.py` and `docs/G2_LL1941_COMPLETE_INTERFACE_LOAD_TOLERANCE_REV0_1.md`.

For the 1:16 / 100 Ω candidate, the model's assumed worst-low 1 kHz corner (external resistors −1%, winding DCR −10% from 20 °C nominal, copper at 0 °C) gives 103.163 Ω real part. This leaves 3.163 Ω margin over 100 Ω under those explicit assumptions. The ±10% winding-DCR range and 0–60 °C temperature envelope are sensitivity assumptions, not Lundahl specifications. The 1% resistor grade is therefore a minimum candidate, not a released component requirement.

The same model gives a 20 kHz complex load of 96.570 − j25.004 Ω at that assumed worst-low corner (magnitude 99.754 Ω). This must not be silently compared with a manufacturer recommendation expressed as a nominal resistive load. The final acceptance definition must distinguish the 1 kHz resistive loading target from the broadband complex source/load interaction.

## 6. Layout, grounding and implementation constraints

1. Place LL1941 at the rear/input boundary, physically separated from mains transformer, rectifier, heater-current loops, indicator circuitry and digital/RF modules. Preserve orientation/spacing guidance from the manufacturer's mechanical drawing.
2. Keep the cartridge primary loop short, twisted/shielded as appropriate, and away from magnetic-field sources. Do not route it alongside heater or rectifier wiring.
3. Keep the secondary/load loop short. Place load resistors and the 2.2 µF coupling interface close enough to avoid adding uncontrolled capacitance; the actual capacitance budget must replace the current 50 pF + 31.24 pF estimates.
4. Keep cartridge return, secondary return and MM input ground explicit in the schematic. Do not use the transformer can/core or chassis as an undocumented signal-current path.
5. Connect pin 9 and pin 8 to the defined input-ground node as required by Lundahl. Define the node's chassis/PE bond elsewhere in the complete grounding plan.
6. Maintain left/right channel symmetry: same relay topology, resistor series, placement, return routing and transformer orientation.
7. Do not use the relay state to switch transformer ratio. This proposal is for 1:16 only.

## 7. Engineering checks still required

- Draw and review the complete two-channel schematic, including the actual LL1941 footprint/component-side pin orientation and manufacturer's 1:16 connection drawing. Do not release PCB wiring from this prose note alone.
- Implement the source selector so the single 49.3 kΩ termination/load bank is connected to the selected MM cartridge or LL1941 secondary, never duplicated or left disconnected unintentionally.
- Verify control truth table, power-up/power-loss state, interlock, mute timing and relay contact failure behavior.
- Recalculate the complete input capacitance with actual relay, PCB, connector, cable and tube contributions.
- Re-run noise and overload with the final selected load state(s), then verify the full phono/RIAA response.
- Obtain actual LL1941 loaded response for the intended 1:16 connection and 100 Ω state. The inferred 0.363 H scenario is not a measurement and does not establish loaded DL-103 response.
- Review low-level grounding, magnetic pickup, hum and channel crosstalk in the completed chassis.
- Obtain explicit user approval of PH-003 load range and the final load-bank proposal before freezing the circuit.

## 8. Evidence classification and limitations

- **Manufacturer specifications:** LL1941 winding DCR, turns ratio, pin layout and grounding instructions from Lundahl datasheet R101123.
- **Calculated:** cartridge-referred complex loads and tolerance corners from the existing complete-MM-interface analytical model.
- **Assumptions:** 50 pF fixed secondary shunt, 31.24 pF Miller estimate, 2.2 µF coupling, 1 MΩ grid return, winding-DCR tolerance and temperature stress envelope.
- **Proposal:** relay truth table, physical placement and switching sequence.
- **Not performed:** schematic capture, PCB/layout, SPICE simulation, physical transformer measurement, relay bench test, noise/hum test, overload test or safety review.

G2 remains OPEN. This proposal advances the actual preamplifier input implementation; it does not authorize construction or claim the LL1941 loaded-response uncertainty has been resolved.
