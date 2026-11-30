# D-026 ECC83S Global-Feedback Line Stage — Small-Signal MNA AC Screen

**Created:** 2026-11-30T18:41:45+02:00
**Updated:** 2026-11-30T18:48:27+02:00  
**Revision:** 0.3  
**Status:** Analytical small-signal MNA screen; candidate compensation selected for further verification; not SPICE or hardware validation  
**Decision context:** D-026  
**Calculation script:** `analysis/line_stage/ecc83_global_feedback_ac_mna.py`  
**Nonlinear Q-point / THD screen:** `analysis/line_stage/ecc83_global_feedback_line_stage_screen.py`  
**Candidate circuit report:** `docs/G1_ECC83S_GLOBAL_FEEDBACK_LINE_STAGE_CANDIDATE_REV0_4.md`

## 1. Objective

Extend the D-026 quasi-static nonlinear screen with a frequency-domain small-signal model that includes tube inter-electrode capacitances, coupling capacitors, grid stoppers, source impedance, output-stage input loading and lumped stray capacitance. Estimate the closed-loop line-stage response, input/output impedance, return ratio, phase margin and gain margin. Select a provisional compensation element only if the stated screening cases support it.

This is a custom nodal-admittance calculation. It is **not LTspice, ngspice or another SPICE simulation**.

## 2. Circuit and operating points

The circuit is the D-026 topology: two ECC83S common-cathode gain stages followed by an ECC83S cathode follower, with 30.0 kΩ / 22 µF global feedback from the AC-coupled output to the first-stage cathode.

Nominal Q points from the same third-party Koren model used in the D-026 nonlinear screen:

| Parameter | Each gain triode | Output follower |
|---|---:|---:|
| B+ | 250 V | 250 V |
| Plate-to-cathode voltage | 195.613 V | 169.235 V |
| Grid-to-cathode voltage | −1.749 V | −0.765 V |
| Anode current | 0.77408 mA | 2.00907 mA |
| (g_m) | 1.40449 mS | 1.99931 mS |
| (g_p) | 14.7018 µS | 20.3985 µS |
| (r_p=1/g_p) | 68.019 kΩ | 49.023 kΩ |
| (g_m/g_p) | 95.531 | 98.013 |

Model capacitances used per ECC83 triode: Cgk=1.6 pF, Cga=1.7 pF, Cak=0.5 pF. These are taken from the project's third-party Koren library; they are not manufacturer curve validation.

The MNA includes 68 kΩ plate resistors, 2.26 kΩ gain-stage cathode resistors, 40.2 kΩ follower cathode resistor, 1 MΩ grid returns, 0.47 µF input/interstage coupling capacitors, 220 µF output coupling, 30 kΩ / 22 µF global feedback, and a 100 kΩ output-stage input load.

## 3. Compensation selection

Without additional compensation, the stress-case linearized return-ratio calculation gives only **24.4° phase margin** and **10.61 dB gain margin**. This is too little robustness to carry forward as the preferred candidate without compensation.

The preferred compensation candidate is **22 pF across the second-stage grid and plate** (in parallel with the model's intrinsic Cga). This is a local Miller-compensation capacitor, not a capacitor directly across the global output-to-first-cathode feedback path. The latter was not selected.

The 22 pF value is provisional. The capacitor sees approximately the second-stage DC plate-to-grid voltage (about 197 V at nominal Q); a suitably rated high-voltage C0G/NP0 part and its open/short failure behavior must be reviewed. No exact component is selected.

## 4. Deterministic MNA scenarios

| Parameter | Nominal screening case | Stress screening case |
|---|---:|---:|
| Source resistance | 1.0 kΩ | 5.0 kΩ |
| Grid stopper, each grid | 1.0 kΩ | 4.7 kΩ |
| Lumped stray capacitance to ground at each internal node | 5 pF | 15 pF |
| Output-stage input capacitance allowance | 10 pF | 50 pF |
| Output-stage input resistance | 100 kΩ | 100 kΩ |
| Stage-2 grid-to-plate compensation | 22 pF | 22 pF |

These are explicit deterministic assumptions, not statistical tolerances or worst-case guarantees. The stress case deliberately combines higher source resistance, larger grid stoppers and higher lumped capacitance.

## 5. Closed-loop frequency response and gain

Gain is measured from the ideal source ahead of the source resistance and input coupling network to the internal line-stage output, into 100 kΩ. Values below are relative to 1 kHz within each scenario.

| Frequency | Nominal response | Stress response |
|---:|---:|---:|
| 10 Hz | −0.0016 dB | −0.0017 dB |
| 20 Hz | −0.0003 dB | −0.0004 dB |
| 1 kHz | 0.0000 dB reference | 0.0000 dB reference |
| 10 kHz | −0.0152 dB | −0.0058 dB |
| 20 kHz | −0.0609 dB | −0.0236 dB |
| 50 kHz | **−0.3682 dB** | **−0.1547 dB** |

Absolute 1 kHz active gain:
- Nominal source / stopper case: **+22.586 dB**.
- Stress source / stopper case: **+22.517 dB**.
- The quasi-static ideal-source calculation in the companion report gives +22.644 dB; the difference is due to the finite coupling capacitors and the explicit source / grid-stopper network in this MNA model.

The line-stage-only small-signal response remains within the project's +0/−0.5 dB target from 10 Hz to 50 kHz in both deterministic cases. This does not establish complete-system response: the passive tone/DIRECT network and D-022/D-025 output stages still need integration.

Using the provisional 6.02 dB T-pad loss, 6.00 dB tone-flat / matched DIRECT loss and D-025 transfer of −0.612 dB, the corresponding conditional connector gain is:
- Ideal-source quasi-static allocation: **+10.012 dB**.
- Nominal MNA input case: **+9.954 dB**.
- Stress MNA input case: **+9.885 dB**.

All remain within the approved 6–12 dB line-stage gain range. The D-022 XLR closed-loop transfer target should match the D-025 RCA transfer, provisionally **−0.612 dB**, to keep RCA/XLR gain aligned.

## 6. Return-ratio stability screen

Return ratio is calculated by opening the global feedback branch and applying the matrix determinant lemma to the rank-one feedback admittance stamp. Phase is unwrapped before phase-margin interpolation.

| Result | Nominal case | Stress case |
|---|---:|---:|
| Unity-gain crossover | 138.37 kHz | 115.51 kHz |
| Phase at unity-gain crossover | −94.20° | −107.71° |
| **Phase margin** | **85.80°** | **72.29°** |
| −180° phase crossover | 1.667 MHz | 593.19 kHz |
| **Gain margin** | **29.24 dB** | **22.26 dB** |

The 22 pF local compensation improves the stress-case phase margin from approximately 24.4° to 72.3° and gain margin from approximately 10.61 dB to 22.26 dB in this linearized model. Only one unity-gain crossing was found in the 1 Hz–100 MHz search interval for the compensated cases.

This is a return-ratio result for the stated lumped model only. It is not a stability guarantee for a physical layout or production tubes.

## 7. Input and output impedance

The effective input capacitance is obtained from the complex input admittance of the complete linearized MNA network, including the 22 pF stage-2 compensation capacitor and the stated stray/source cases.

| Result | Nominal case | Stress case |
|---|---:|---:|
| Equivalent input capacitance at 1 kHz | 8.162 pF | 18.018 pF |
| Equivalent input capacitance at 50 kHz | 8.323 pF | 18.661 pF |
| Input impedance magnitude at 50 kHz | 365.2 kΩ | 169.6 kΩ |
| Input impedance phase at 50 kHz | −72.72° | −83.93° |

The earlier 4.61 pF value is the intrinsic first-order Miller estimate from the static feedback-closed plate gain; it excludes the additional node stray capacitances and full network interactions. For G3 screening, use approximately **1 MΩ || 8.16 pF nominal** and **1 MΩ || 18.02 pF stress**, retaining 35.9 pF as a historical stress/reference case for the rejected D-023 circuit until the full AC input admittance is available.

Internal line-stage output impedance (feedback closed, output coupling included, 100 kΩ resistive load removed; the scenario's output-stage input-capacitance allowance is retained):

| Frequency | Nominal case | Stress case |
|---:|---:|---:|
| 20 Hz | 21.49 Ω | 21.63 Ω |
| 1 kHz | 21.69 Ω | 21.92 Ω |
| 50 kHz | 165.1 Ω | 195.3 Ω |

The higher 50 kHz internal output impedance causes only a small divider loss into the 100 kΩ output-stage input, and is included in the response table. PERF-007 is an output-connector requirement after the dedicated RCA/XLR output stage; these internal figures are not connector-output impedance results.

## 8. Independent cross-checks

1. **Local triode linearization:** the stage-1 small-signal MNA gain is −18.3413541 V/V; the finite-difference derivative of the nonlinear Koren stage equation is −18.3413541 V/V at the same Q point.
2. **Return-ratio algebra:** the determinant identity (det(Y_{closed})/det(Y_{open})=1+T) is satisfied to residual below (2\times10^{-10}) at the checked frequencies (1 kHz, unity-gain crossover and phase crossover).
3. **Two screening cases:** the same 22 pF compensation value maintains more than 72° phase margin and more than 22 dB gain margin across the stated nominal/stress assumptions.

## 9. Limitations, safety and next verification

- The MNA uses a linearized third-party Koren model at nominal Q points. It does not include tube spread, section mismatch, ageing, noise, grid current, nonlinear transient behavior or heater effects.
- Stray capacitances are lumped assumptions; distributed wiring, socket layout, chassis coupling, ground-return inductance and actual PCB/layout parasitics are not represented.
- The D-022/D-025 input admittances are approximated as 100 kΩ in parallel with 10 pF nominal / 50 pF stress; actual stage input networks must replace this assumption.
- Capacitor ESR/ESL, feedback resistor inductance, grid-stopper placement, output cable, power-supply impedance and cross-channel coupling are omitted.
- The 22 pF compensation capacitor is a candidate only. Verify its voltage rating, dielectric, physical placement, open/short failure behavior and interaction with the complete schematic.
- Run a complete two-channel LTspice simulation with the exact tube models, all coupling/bypass capacitors, output-stage input networks, tone/DIRECT network, cable/load envelope, PSU impedance and parasitics. Check loop stability over tube and component corners.
- Repeat nonlinear THD/headroom analysis with the final compensation and complete system; then measure physical prototypes using the approved analyzer method.
- B+ remains hazardous. No live-probing, construction or service authorization is implied. Qualified safety review remains mandatory.

**Disposition:** Carry 22 pF across the second-stage grid-to-plate as the preferred compensation candidate for the next schematic iteration. The MNA screen supports the D-026 architecture under the stated assumptions; it does not close G1/G3, establish compliance, or replace SPICE and physical verification.


## 10. Erratum — input impedance reference plane

**Recorded:** 2026-11-30T18:48:27+02:00. The input-impedance calculation is referenced to the preamplifier input connector and therefore excludes the external source resistance while retaining the internal grid stopper and input coupling capacitor. The corrected values in Section 7 are 8.162 / 18.018 pF equivalent input capacitance at 1 kHz, 8.323 / 18.661 pF at 50 kHz, and 365.2 / 169.6 kΩ input impedance magnitude at 50 kHz for nominal / stress cases. Earlier intermediate values included the external source resistance and are superseded. The MNA return-ratio and frequency-response results are unchanged.
