# G1 ECC88 Differential Pair — Small-Signal CMRR and Mismatch Screen

**Created:** 2026-11-30T09:40:50+02:00
**Correction:** 2026-11-30T09:46:00+02:00  
**Revision:** 0.3  
**Status:** Preliminary analytical small-signal calculation; no circuit or CMRR target approved  
**Gate:** G1 OPEN  
**Requirements:** SYS-002, OUT-002, OUT-006, OUT-007, OUT-009, PERF-007, PSU-001/002, SAFE-001–004  
**Parent:** `docs/G1_ACTIVE_ECC88_DIFFERENTIAL_PROPOSED_OPERATING_POINT_REV0_1.md`; `docs/G1_ECC88_DIFFERENTIAL_TAIL_SOURCE_REQUIREMENTS_REV0_1.md`; `docs/G1_MPSA42_TAIL_SINK_MODEL_OUTPUT_RESISTANCE_SCREEN_REV0_1.md`  
**Reproducible calculation:** `analysis/xlr/ecc88_diff_pair_cmrr_mismatch.py`

## 1. Objective and scope

Recalculate the proposed ECC88 long-tailed pair with finite tail impedance and quantify how plate-load, transconductance and plate-resistance mismatch convert common-mode input into differential output.

This is a linearized three-node modified-nodal analytical solution using local tube parameters. It is not a SPICE simulation, nonlinear distortion analysis, validated tube-pair production model or complete XLR CMRR result. It covers the differential voltage pair only; it excludes the follower stages, output coupling networks, connector wiring, feedback, grounding and common-mode behavior of the complete output.

No numeric XLR CMRR acceptance target has been identified in the approved requirement set used for this calculation. The earlier 60 dB value is a first-order design screen, not an approved acceptance limit.

## 2. Inputs and assumptions

Per channel, at the candidate operating point:

| Parameter | Value | Status |
|---|---:|---|
| ECC88 local transconductance, each triode | 10.001 mS | Third-party JJ Koren model local value; not curve-validated |
| ECC88 local plate resistance, each triode | 3.424 kΩ | Same model point; not guaranteed |
| Plate load, nominal | 10.000 kΩ | Proposed value |
| Tail impedance, low-frequency case | 135.2 kΩ | Prior unvalidated MPSA42 model-derived screen |
| Tail impedance, 20 kHz case | 122.0 kΩ | Prior simplified CJC shunt estimate |
| Tail current / operating point | 16.227 mA / 8.1136 mA per triode | Proposed ideal-tail operating point |
| B+ | 180 V | Unapproved parent-candidate assumption |

The mismatch cases below are deliberately illustrative:
- plate-load resistors: 10.1 kΩ and 9.9 kΩ (opposite ±1% deviations);
- gm mismatch: one triode +1% and the other −1%, or ±5%;
- rp mismatch: one triode +5% and the other −5%.

These are sensitivity cases, not guaranteed tube matching distributions or component tolerances.

## 3. Small-signal equations

For each triode, the linearized plate-to-cathode current is represented by:

\[
i_{p,k}=g_m(v_g-v_k)+\frac{v_p-v_k}{r_p}
\]

The plate-node KCL with plate resistor (R_a) is:

\[
\frac{v_p}{R_a}+i_{p,k}=0
\]

For the common cathode node and a resistive small-signal tail impedance (Z_t):

\[
i_{p,k1}+i_{p,k2}=\frac{v_k}{Z_t}
\]

The script solves the resulting three simultaneous nodal equations for (v_{p1}), (v_{p2}) and (v_k). CMRR is calculated as the ratio of differential output produced by a 1 V differential grid stimulus (±0.5 V) to the differential output produced by a 1 V common-mode grid stimulus (both grids +1 V):

\[
CMRR=20\log_{10}\left|
\frac{(v_{p1}-v_{p2})_{diff}}{(v_{p1}-v_{p2})_{CM}}
\right|
\]

The tail element is represented by a real impedance to AC ground. This deliberately isolates mismatch behavior; a real reference network may have complex impedance and correlated noise.

## 4. Calculated results

At (Z_t=122.6\;k\Omega), corresponding to the prior simplified 20 kHz tail-impedance screen:

| Case | Differential output from 1 V CM input | Calculated pair CMRR |
|---|---:|---:|
| Perfectly matched triodes and loads | 0 V in ideal arithmetic | Ideal by symmetry |
| Plate loads 10.1 kΩ / 9.9 kΩ | 0.202 mV | 102.03 dB |
| gm mismatch ±1% | 32.64 mV | 60.25 dB |
| gm mismatch ±5% | 163.21 mV | 46.25 dB |
| rp mismatch ±5% | 161.91 mV | 46.32 dB |
| Plate loads ±1% plus gm ±1% | 15.45 mV | 64.36 dB |

At the same mismatch assumptions, the calculated CMRR versus tail impedance is:

| Tail impedance | Plate loads ±1% | gm mismatch ±1% | gm mismatch ±5% |
|---:|---:|---:|---:|
| 125 Ω resistor | 50.23 dB | 34.38 dB | 20.39 dB |
| 50.0 kΩ | 94.26 dB | 56.31 dB | 42.31 dB |
| 122.0 kΩ | 101.99 dB | 60.23 dB | 46.23 dB |
| 135.2 kΩ | 102.88 dB | 60.59 dB | 46.59 dB |
| 500 kΩ | 114.23 dB | 63.50 dB | 49.50 dB |

### Interpretation

1. Increasing tail impedance from 51.3 kΩ to 500 kΩ improves the ±1% gm-mismatch result by less than 1 dB in this model. Once the common cathode node is sufficiently stiff in common-mode, triode mismatch dominates.
2. A ±1% gm mismatch produces approximately 60 dB pair CMRR in this illustrative model. A ±5% mismatch produces approximately 50 dB.
3. The ±1% plate-load mismatch case is much less limiting with the high-impedance tail because common-mode signal produces little branch-current change.
4. The 125 Ω resistor tail performs poorly for all mismatch cases.
5. The numerical results are sensitive to the assumed local gm/rp, the precise definition of mismatch, source impedances and tail impedance. They are not production guarantees.


### Illustrative one-variable matching limits

The same nodal model can be inverted to find the symmetric mismatch limit that just meets a chosen CMRR value. At 122.0 kΩ tail impedance, with only one parameter mismatched at a time:

| Pair CMRR screen | Each triode gm deviation | Each triode rp deviation | Each plate-load deviation |
|---:|---:|---:|---:|
| 60 dB | ±1.672% | ±1.695% | Greater than ±50% (not reached) |
| 70 dB | ±0.529% | ±0.536% | ±39.75% |
| 80 dB | ±0.167% | ±0.170% | ±12.57% |

These are model-derived mathematical limits for this simplified pair, not recommended production tolerances. The plate-load mismatch limit at 60 dB was not reached within the ±50% numerical search bound and is not a practical resistor-selection recommendation. Multiple simultaneous mismatches combine and may either reinforce or partially cancel; no cancellation credit should be taken without a full corner analysis.

The results emphasize that a 60 dB pair-level target would require approximately ±1.7% section gm/rp matching under this model, while an 80 dB target would require approximately ±0.17%. A real procurement criterion must be tied to measured operating current, plate voltage, warm-up, temperature and tube ageing. These figures do not define an approved XLR CMRR requirement.

## 5. Design implications

- Tube matching is not optional if the design expects predictable high CMRR from this topology. A procurement/matching specification would need to define test voltage, current, warm-up, temperature and acceptable gm/current/rp mismatch.
- Tail-source improvement remains useful, but cannot compensate for arbitrary ECC88 section mismatch.
- The previous 0.5 MΩ tail-impedance investigation target should not be interpreted as a complete-stage 80 dB CMRR guarantee.
- The active XLR system must also control resistor matching, grid-source impedance symmetry, follower gain/phase tracking, output coupling capacitor matching, connector/wiring symmetry and any feedback network.
- The actual complete-stage CMRR must be calculated and then measured using a defined common-mode test level, frequency range, source impedances and differential output convention. The approved requirements do not yet define an XLR CMRR acceptance threshold.

## 6. Limitations

- Koren local gm/rp values are from a third-party model with a material typical-point mismatch to JJ's E88CC datasheet.
- The 2026-11-30 correction uses the model's correct plate-to-cathode voltage at the proposed LTP operating point. Previous mismatch numbers based on the inconsistent operating point are superseded.
- No JJ curve digitization, tube pair measurement or production distribution data were used.
- Mismatch values are illustrative, not statistically based or guaranteed.
- Tail impedance is represented as a real resistor at each case; the real CCS is frequency-dependent and may couple reference noise.
- The 122.0 kΩ at 20 kHz value comes from a simplified transistor junction-capacitance shunt approximation, not a complete hybrid-π or SPICE result.
- No follower-stage imbalance, global feedback, output coupling capacitor mismatch, cable capacitance, layout or chassis/grounding effects are included.
- No nonlinear THD, noise, transient, startup or fault simulation was performed.

## 7. Next work

1. Obtain or create a defensible ECC88 curve-validated model and characterize realistic within-envelope section mismatch.
2. Define whether a matched dual-triode pair is a procurement requirement and specify a reproducible matching method.
3. Replace the resistive tail model with the exact selected CCS/reference small-signal network.
4. Extend the model through both cathode followers, output coupling networks and any proposed feedback.
5. Define XLR common-mode stimulus, source impedance, frequency and CMRR acceptance criteria before claiming compliance.
6. Run a reproducible LTspice AC/transient study only after the circuit and model are frozen; preserve model, simulator version, netlist, directives, logs, raw data and plots.

## 8. Verification status

**Performed:** analytical nodal solution; sweep of tail impedance and illustrative gm/rp/plate-load mismatch; reproducible standard-library Python script.

**Not performed:** SPICE simulation, Monte Carlo, JJ curve digitization, tube matching/measurement, physical CMRR measurement, full XLR-stage analysis, safety review, component selection, topology approval or G1 closure.

G1 remains OPEN.


### Tail-impedance input correction — 2026-11-30T09:46:00+02:00

The operating-point correction also updates the illustrative MPSA42-derived tail-impedance screen: approximately 135.2 kΩ at low frequency and 122.0 kΩ at 20 kHz, using the same unvalidated third-party transistor model and simplified junction-capacitance shunt. The mismatch script now uses 122.0 kΩ as its 20 kHz nominal tail case. These values remain model-derived sensitivity inputs, not verified CCS impedance.
