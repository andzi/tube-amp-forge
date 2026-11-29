# Engineering Rules

## Evidence and honesty

1. Never invent component specifications, datasheet values, citations, simulation output, measurement results, review approvals, commits or backups.
2. Label every statement as a requirement, sourced fact, calculation, simulation, measurement, assumption or proposal when ambiguity is possible.
3. Every numeric value must have units, operating conditions and a traceable source or derivation.
4. Preserve failed attempts and explain corrections; do not erase inconvenient results.
5. A simulation result is not a physical measurement. A simulated design is not a safety-certified product.
6. Cite manufacturer primary sources first: datasheets, application notes and standards. Record document revision/date and exact relevant parameter.
7. If sources conflict, show the conflict and resolve it using source authority, applicability and test conditions.

## Circuit design

- Calculate operating points and margins before selecting final components.
- Check voltage, current, power, pulse, temperature and lifetime ratings under nominal, worst-case and fault conditions.
- Evaluate tube parameter spread, ageing, microphonics and replacement availability.
- Include source impedance, load impedance, parasitics, wiring capacitance and real transformer behavior.
- For balanced outputs, explicitly define differential and common-mode quantities, both-leg drive, symmetry and load conditions.
- Analyze all return-current paths; a star-ground symbol alone is not a grounding design.
- Keep low-level phono inputs away from mains, rectifier pulses, transformers and digital/RF modules.
- Do not use premium-brand claims as a substitute for measurable component performance.

## Power and safety

- Mains and B+ work is restricted to competent personnel with suitable equipment and procedures.
- Never defeat protective earth or use PE as a signal-ground noise control.
- Design for the highest credible no-load and transient voltage, not only nominal loaded B+.
- Assess capacitor stored energy and discharge under normal and single-fault conditions.
- A bleeder resistor can fail open; never assume a capacitor is safe because time has elapsed.
- Use an appropriate insulated discharge tool and verify with a correctly rated meter before access.
- Determine creepage/clearance from the applicable standard and actual construction variables; never copy generic distances.
- Segregate mains primary, isolated secondary, high voltage, heaters, signal and digital/RF domains.
- Safety-critical protection must be analyzed for single faults and fail-safe behavior.

## Simulation

- Validate model provenance and operating-region validity.
- Preserve exact simulator version, directives, netlist, model libraries, logs and raw data.
- State convergence warnings and numerical settings.
- Verify FFT window, steady-state interval, timestep and harmonic count.
- Monte Carlo scope must state which parameters vary and which are omitted.
- Do not overstate tube noise/distortion accuracy when the model lacks validated physical noise and nonlinear behavior.

## Project records and change control

- Do not overwrite approved baselines. Create a new revision and explain the delta.
- Every design choice that affects topology, safety, performance, cost or interfaces gets a decision record.
- Update status only when evidence exists.
- Use append-only audit entries where practical.
- Calculate checksums over a declared file set; exclude the manifest itself or document a non-circular method.
- Never claim local backup completion from a GitHub commit. GitHub is a remote repository, not proof of three independent copies.
- A phase is complete only after evidence review and explicit gate approval.
