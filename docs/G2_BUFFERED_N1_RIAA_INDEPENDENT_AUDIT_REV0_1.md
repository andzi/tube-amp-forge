# G2 — Buffered N1 RIAA Network Independent Calculation Audit

**Revision:** 0.1  
**Recorded:** 2026-12-01  
**Status:** Independent analytical cross-check of existing candidate; no topology/value approval  
**Gate:** G2 PHONO MM/MC — OPEN  
**Audited artifacts:** `analysis/riaa/buffered_n1_ac_monte_carlo.py`, `simulation/riaa/buffered_n1_candidate.cir`, `docs/G2_MM_INTERSTAGE_BUFFER_COMPARISON.md`

## 1. Objective

Independently reproduce the existing buffered N1 network's nominal normalized RIAA response and its 5,000-trial tolerance statistics, then cross-check the complex transfer using a separately formulated nodal-admittance matrix. This audit checks arithmetic and reference-plane consistency; it does not validate the tube model, physical network, component availability or RIAA requirement compliance.

## 2. Baseline and assumptions

The audited passive network is driven by an E88CC cathode-follower Thevenin approximation:
- source resistance: 90 Ω;
- source-node shunt capacitance: 10 pF;
- input coupling: 22 µF;
- N1: R1 = 10.2 kΩ, R2 = 806 Ω, C1 = 293 nF, C2 = 100 nF;
- output coupling: 2.2 µF;
- following grid return: 1 MΩ;
- following-stage input capacitance: 170 pF.

These are candidate model inputs, not approved circuit values. The 90 Ω source resistance is an engineering estimate; 170 pF is a lumped following-stage capacitance estimate. Neither is a measured bound.

The ideal reference is the approved three-time-constant playback response:
[
H_{RIAA}(s)=\frac{1+s(318\,\mu s)}{(1+s(3180\,\mu s))(1+s(75\,\mu s))}
]
The reported error is normalized to the candidate/reference ratio at 1 kHz.

## 3. Independent nominal cross-check

Two distinct numerical formulations were evaluated:

1. **Series/parallel impedance reduction:** reproduce the committed script's cascade of source impedance, coupling capacitor, R1, N1 branch, output coupling and grid load.
2. **Five-node complex nodal-admittance solution:** independently formulate the circuit as a 5 × 5 complex admittance matrix at each frequency, with the ideal source represented through its 90 Ω series resistance. The nodal solution is not a reuse of the impedance-reduction transfer expression.

Both methods agree to better than 2 × 10⁻¹⁰ dB at 1 kHz and at the checked response points (numerical precision limited by floating-point arithmetic).

| Metric | Independent result |
|---|---:|
| Absolute transfer at 1 kHz | −20.15154 dB |
| Maximum absolute normalized RIAA error, 10 Hz–50 kHz | 0.037183 dB |
| Frequency of maximum error | 10 Hz |
| Error at 20 Hz | +0.03560 dB |
| Error at 22 Hz | +0.03513 dB |
| Error at 100 Hz | +0.02275 dB |
| Error at 1 kHz | 0 dB by normalization |
| Error at 20 kHz | +0.02309 dB |
| Error at 22 kHz | +0.02317 dB |
| Error at 50 kHz | +0.02342 dB |

The committed script's reported −20.152 dB insertion loss and 0.0372 dB maximum error are reproduced. The maximum is at the lower 10 Hz endpoint, not at the upper audio band.

## 4. Independent reproduction of Monte Carlo statistics

The committed Monte Carlo was independently reimplemented with NumPy using the stated seed and distributions:
- 5,000 trials per scenario;
- seed 20261129;
- independent uniform R1/R2 and C1/C2 tolerances as scenario inputs;
- source resistance 90 Ω ±25%;
- source capacitance uniformly 5–15 pF;
- 22 µF and 2.2 µF coupling capacitors ±5%;
- 1 MΩ grid return ±1%;
- 170 pF following-stage capacitance ±20%;
- worst absolute normalized error over the 501-point logarithmic 10 Hz–50 kHz grid.

| RIAA R/C scenario | P50 | P90 | P95 | P99 | P99.9 | Maximum |
|---|---:|---:|---:|---:|---:|---:|
| 0.1% R / 0.1% C | 0.03703 dB | 0.05201 dB | 0.05569 dB | 0.06141 dB | 0.06630 dB | 0.07007 dB |
| 0.1% R / 1% C | 0.05215 dB | 0.07866 dB | 0.08496 dB | 0.09498 dB | 0.10268 dB | 0.10680 dB |
| 1% R / 1% C | 0.06704 dB | 0.11617 dB | 0.13029 dB | 0.15278 dB | 0.17827 dB | 0.19039 dB |

The independent results reproduce the existing report values to the shown precision. This is a reproducibility check, not an independent statistical population or worst-case guarantee: it uses the same model assumptions and seed.

## 5. Reference-plane distinction confirmed

The buffered N1 standalone network transfer is −20.15154 dB with a 90 Ω Thevenin source. The integrated four-triode MM chain instead uses:
- E88CC follower gain already calculated into its loaded cathode node (approximately −0.425 dB);
- transfer from that loaded node to the ECC83S grid, excluding a second 90 Ω source impedance (approximately −20.080 dB).

The standalone −20.152 dB transfer must not be multiplied after the already-loaded follower gain. Doing so double-counts the follower's output resistance. The current integrated +41.412 dB gain record correctly uses the loaded-node reference plane.

## 6. Findings and limitations

- No arithmetic or transfer-function discrepancy was found in the audited standalone network or its published Monte Carlo percentiles.
- The Monte Carlo is conditional on independent uniform tolerances. It does not represent supplier distributions, correlated capacitor temperature coefficients, aging, tube population distributions or production yield.
- The 90 Ω ±25% source-resistance envelope and 10 pF ±5 pF source-capacitance envelope are assumptions, not demonstrated limits for the actual E88CC follower.
- The 170 pF grid capacitance is a lumped estimate; actual ECC83S interelectrode capacitance, Miller effect, socket, wiring and layout must be established.
- The study does not vary tube gm/rp, bias, B+ or cathode-resistor tolerance in a coupled operating-point model.
- The nominal and Monte Carlo results are small-signal linear-network calculations. They are not LTspice runs, tube simulations, physical measurements or proof of PH-001 compliance.
- PH-001 specifies the three time constants but does not state a numerical maximum RIAA error in the current requirements baseline. No pass/fail tolerance can be inferred or approved from this audit.

## 7. Engineering disposition and next work

Retain the buffered N1 network as the leading analytical candidate; do not freeze its values. The existing calculations are arithmetically reproducible, but their uncertainty is dominated by unverified interface assumptions rather than by the nominal passive RIAA component tolerances alone.

Next required analytical work:
1. derive the E88CC follower's small-signal output impedance from its actual bias, cathode resistor, load and JJ datasheet-consistent gm/rp envelope;
2. derive the ECC83S post-RIAA input capacitance from the actual gain-stage operating point and manufacturer capacitance data, retaining socket/layout parasitics as explicit bounds;
3. propagate the resulting correlated tube/interface envelope through the RIAA transfer and gain, without treating gm, rp, gain and Miller capacitance as independent random variables;
4. compare the resulting error against a separately approved numerical RIAA tolerance, if one is established.

No requirements or approved decisions are changed. No SPICE simulation, physical measurement, safety review or G2 gate closure is claimed.


## Q2 source-resistance model correction — 2026-12-01

A follow-on audit of `analysis/phono/mm_stage_operating_point.py` found that its displayed follower output resistance used only \(1/g_m\). That is an approximation which omits finite \(r_p\) and the cathode resistor. At the existing Koren-derived Q2 point, \(g_m=11.14289\,mS\), \(r_p=3.13119\,k\Omega\), and \(R_k=6.8\,k\Omega\), the unloaded output resistance with the plate treated as AC ground is 86.1377 Ω. The script and operating-point report were corrected. The integrated follower gain already used the complete denominator \(g_m+1/r_p+1/R_k+1/Z_{load}\), so the 1 kHz gain and loaded-node RIAA transfer are unchanged. The standalone N1 Monte Carlo's 90 Ω rounded source model remains within its ±25% envelope; the standalone nominal response figures above are unchanged because that separate analysis explicitly assumes 90 Ω.

This is a reporting/source-model correction only. Actual B+ rail impedance and layout parasitics remain outside the model; the E88CC model mismatch against JJ typical data remains material.

 
## Corrected nominal Q2 source resistance propagated into RIAA model — 2026-12-01

The Q2 source-resistance correction was propagated into the standalone buffered-N1 model, its LTspice-compatible passive netlist and the Monte Carlo report. The source model is now 86.1377187 ohm, calculated from the candidate Koren point with the plate treated as AC ground, rather than the rounded 90 ohm approximation. The following results supersede the 90 ohm results in Sections 3–4 above:

| Metric | Corrected-source result |
|---|---:|
| 1 kHz insertion loss | −20.14849 dB |
| Maximum normalized error, 10 Hz–50 kHz | 0.034280 dB at 10 Hz |
| Error at 20 Hz | +0.03296 dB |
| Error at 22 Hz | +0.03264 dB |
| Error at 20 kHz | +0.02330 dB |
| Error at 22 kHz | +0.02337 dB |
| Error at 50 kHz | +0.02364 dB |

A fresh independent five-node MNA solution agrees with the impedance-reduction calculation within approximately 1.3 × 10⁻⁷ dB at the 10 Hz–50 kHz response extrema and checked points.

The 5,000-trial Monte Carlo was rerun with the corrected 86.1377187 ohm nominal source resistance, retaining the ±25% uniform envelope, 10 pF ±5 pF source capacitance, all previous component tolerances, 501-point frequency grid and seed 20261129:

| RIAA R/C scenario | P50 | P90 | P95 | P99 | P99.9 | Maximum |
|---|---:|---:|---:|---:|---:|---:|
| 0.1% R / 0.1% C | 0.03435 dB | 0.04858 dB | 0.05230 dB | 0.05788 dB | 0.06272 dB | 0.06650 dB |
| 0.1% R / 1% C | 0.05093 dB | 0.07832 dB | 0.08485 dB | 0.09509 dB | 0.10284 dB | 0.10696 dB |
| 1% R / 1% C | 0.06635 dB | 0.11433 dB | 0.12754 dB | 0.14997 dB | 0.17503 dB | 0.18685 dB |

The committed script constant, printed assumptions, passive netlist source resistor and comparison report were updated. The integrated four-triode cascade still uses the loaded follower gain and loaded-node-to-grid transfer; this source-model update applies to the separate standalone N1 Thevenin analysis only. The 90 ohm historical result remains documented above for traceability but is superseded for the current candidate model.

These are still conditional linear-network calculations. The source resistance depends on the third-party Koren model, assumed ideal AC-grounded plate, and candidate operating point. Actual B+ rail impedance, tube spread, temperature, parasitics and measurement are not represented. No SPICE or hardware validation is claimed.

 
## ECC83S manufacturer-capacitance lower bound propagated — 2026-12-01

The official JJ ECC83S datasheet lists Cgk = 1.6 pF and Cga = 1.7 pF as typical values for each triode system. At the candidate Q3 gain of 67.1094 V/V, the first-order JJ-typical Miller estimate is 117.786 pF. The third-party Koren model's 2.3 pF / 2.4 pF values give 165.763 pF. The previous 170 pF lumped network value is close to the Koren estimate; relative to JJ typical data it implicitly includes 52.214 pF of unmeasured socket/layout parasitic allowance. Datasheet typical values are not production maximums.

The reproducible Monte Carlo was widened from 170 pF ±20% to a uniform assumed total-capacitance envelope of 117.786–204 pF. The lower endpoint is the JJ-typical intrinsic Miller estimate with zero additional parasitic; the upper endpoint retains the previous 204 pF sensitivity bound. The 170 pF nominal response/netlist value is unchanged. Updated 5,000-trial results (seed 20261129):

| RIAA R/C scenario | P50 | P90 | P95 | P99 | P99.9 | Maximum |
|---|---:|---:|---:|---:|---:|---:|
| 0.1% R / 0.1% C | 0.03416 dB | 0.04826 dB | 0.05199 dB | 0.05760 dB | 0.06246 dB | 0.06583 dB |
| 0.1% R / 1% C | 0.05095 dB | 0.07883 dB | 0.08530 dB | 0.09569 dB | 0.10364 dB | 0.10752 dB |
| 1% R / 1% C | 0.06639 dB | 0.11411 dB | 0.12736 dB | 0.14978 dB | 0.17459 dB | 0.18619 dB |

A separate nominal sensitivity calculation with the corrected 86.1377187 Ω source gives −20.14611 dB insertion loss and 0.03217 dB maximum normalized error at 117.786 pF, compared with −20.14849 dB and 0.03428 dB at 170 pF. The 170 pF lumped value is therefore retained provisionally; the exact parasitic contribution remains unmeasured.

The official JJ datasheet source is https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc83s.pdf. The capacitance budget and uncertainty interpretation are in `docs/G2_ECC83S_POST_RIAA_INPUT_CAPACITANCE_BUDGET_REV0_1.md`. This remains a linear-network model and assumed uncertainty envelope, not a tube-population Monte Carlo, SPICE run, physical measurement or RIAA acceptance test.

 
## Correction to JJ-typical Miller-capacitance arithmetic — 2026-12-01

The earlier JJ-typical Miller estimate of 117.786 pF was 0.400 pF too high due to an arithmetic error. Correct calculation:
1.6 pF + 1.7 pF × (1 + 67.1094) = 117.386 pF.
The corresponding implicit parasitic allowance to reach the 170 pF lumped network value is 52.614 pF. A separate complete small-signal nodal solution using the JJ typical capacitances and Q3 gm/rp/cathode network gives 117.403 pF at 1 kHz.

The Monte Carlo lower capacitance endpoint is corrected from 117.786 pF to 117.386 pF, with the upper endpoint retained at 204 pF. The updated 5,000-trial results (seed 20261129) are:

| RIAA R/C scenario | P50 | P90 | P95 | P99 | P99.9 | Maximum |
|---|---:|---:|---:|---:|---:|---:|
| 0.1% R / 0.1% C | 0.03415 dB | 0.04825 dB | 0.05199 dB | 0.05760 dB | 0.06246 dB | 0.06582 dB |
| 0.1% R / 1% C | 0.05095 dB | 0.07885 dB | 0.08532 dB | 0.09572 dB | 0.10366 dB | 0.10753 dB |
| 1% R / 1% C | 0.06640 dB | 0.11411 dB | 0.12737 dB | 0.14977 dB | 0.17458 dB | 0.18617 dB |

The maximum response error and the nominal 170 pF response are unchanged. The earlier 117.786 pF endpoint, 52.214 pF parasitic allowance and Monte Carlo values in the previous addendum are superseded. The correction is numerical only; no topology or requirement changed.
