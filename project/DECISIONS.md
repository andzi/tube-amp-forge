# Decision Register

**Rule:** proposals are not approved decisions. Add new entries; do not silently rewrite history.

| ID | Topic | Current state | Rationale / next action |
|---|---|---|---|
| D-001 | Primary analog signal path | Confirmed: tube-based | Preserve original requirement; auxiliary semiconductor circuits permitted |
| D-002 | Stereo architecture | Confirmed: two channels | Keep channel symmetry and crosstalk visible in design |
| D-003 | Output stage strategy | Preferred: separate tube RCA and XLR stages | Compare against shared-buffer architecture later |
| D-004 | True-balanced XLR | Confirmed function; implementation open | Compare active differential and transformer-coupled; impedance-balanced alone is insufficient |
| D-005 | B+ rectification | Confirmed: vacuum-tube rectifier | Choose only after load/transformer/rectifier calculations |
| D-006 | Tone controls | Confirmed: passive bass/treble with physical DIRECT bypass | Calculate insertion loss and gain compensation |
| D-007 | Remote controls | Confirmed: remote adjusts volume only | Do not add remote input/tone/gain functions without approval |
| D-008 | Volume implementation | Open | Compare motorized potentiometer and relay attenuator |
| D-009 | MC topology | Open | Compare SUT and active low-noise stage |
| D-010 | Heater supply | Open | Compare AC/DC and reference/elevation |
| D-011 | PHONO supply | Open | Compare shared rectifier with dedicated filtering vs separate supply |
| D-012 | Bluetooth module/codec | Open | Select module and codec after interface/noise requirements |
| D-013 | Safety conformity route | Open | Identify sales/use jurisdiction and qualified assessment path |
| D-014 | Numerical performance proposal set | Not approved | Resolve conflicts/conditions with user before baseline freeze |

## Decision record template

For each new decision include:
- ID and date
- Decision statement
- Status: Proposed / Approved / Rejected / Superseded
- Context and requirement IDs
- Options considered
- Quantitative evidence and sources
- Safety/performance/cost implications
- Reversibility and affected documents
- User approval evidence
- Supersedes / superseded by


| D-015 | Revised master prompt | Approved by user on 2026-11-29 | Approval covers the revised English master prompt as the project working baseline; it does not automatically approve open numerical targets, loading values, jurisdiction or implementation choices. |


## User design guidance (not a technical requirement or architecture approval)

**Recorded:** 2026-11-29

- **Design philosophy:** Balanced — pursue high-end performance with engineering pragmatism.
- **Cost philosophy:** Cost-conscious — control cost and avoid unjustified expense.
- **Constraint:** This guidance does not authorize changing, weakening, or reinterpreting any confirmed requirement or approved performance target. In particular, the original THD target and all safety requirements remain unchanged unless the user explicitly approves a formal revision.
- **Application:** When comparing candidate architectures and components, show measurable performance, safety/reliability implications, lifecycle and availability considerations, and total cost. Prefer the least-cost option that demonstrably meets the approved requirements with adequate engineering margin; do not select a cheaper option that compromises safety, correctness, or confirmed performance.
- **Status:** Guidance only. It does not select a circuit topology, component, performance target, or implementation.

## D-016 — Input interfaces and source selection

**Date:** 2026-11-29  
**Status:** Approved by user

- Two stereo RCA LINE inputs.
- No balanced XLR inputs.
- Bluetooth is an independent, separately selectable source.
- Input/source selection is manual.
- Input signal switching uses relays.

**Scope and constraints:** This decision confirms the source interface and selection method only. It does not authorize remote input selection; remote control remains volume-only. Relay type, contact arrangement, control circuit, grounding, mute sequencing, and failure-state behavior remain engineering design items. The confirmed balanced XLR output requirement is unchanged.

**Evidence:** Explicit user answers in the project conversation on 2026-11-29.
