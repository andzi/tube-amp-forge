# G1 Active ECC88 XLR — Nonlinear Mismatch Sensitivity Screen

**Created:** 2026-11-30T10:00:29+02:00  
**Revision:** 0.1  
**Status:** Illustrative analytical sensitivity calculation; no matching specification or topology approved  
**Gate:** G1 OPEN  
**Requirements:** OUT-002, OUT-006, OUT-009, PERF-005, PERF-007, PSU-001/002, SAFE-001–004  
**Parent:** `docs/G1_ACTIVE_ECC88_XLR_NONLINEAR_HEADROOM_SCREEN_REV0_1.md`  
**Calculation:** `analysis/xlr/active_ecc88_nonlinear_mismatch_screen.py`

## 1. Objective

Test how a small set of explicit, deliberately illustrative component/model mismatches changes the active ECC88 XLR candidate's 5 V RMS differential THD and fundamental leg balance.

This is a quasi-static nonlinear Koren-model sensitivity screen, not SPICE, Monte Carlo, measured tube matching data or a production tolerance prediction.

## 2. Inputs and mismatch cases

The nominal circuit and operating assumptions are inherited from the parent nonlinear headroom screen:

- B+ = 180 V.
- Differential pair: 10.0 kΩ plate loads and ideal 16.2272 mA tail current.
- Two direct-coupled ECC88 followers, each with a nominal 10.0 kΩ cathode resistor.
- 470 µF output coupling capacitor per leg, treated as an AC short at 1 kHz.
- 10 kΩ differential output load; 4.975 kΩ per-leg odd-mode load including the two 1 MΩ output returns.
- Perfectly symmetrical wiring and purely resistive small-signal output loading.

Sensitivity cases, with opposite deviations applied to the two signal legs:

| Case | Perturbation | Interpretation |
|---|---|---|
| Baseline | All nominal | Ideal matched reference |
| Pair model parameter | Differential-pair KG1 −5% / +5% | Arbitrary tube-model sensitivity, not a tube-spread guarantee |
| Follower model parameter | Follower KG1 −5% / +5% | Arbitrary tube-model sensitivity, not a tube-spread guarantee |
| Plate resistors | 10.1 kΩ / 9.9 kΩ | Opposite ±1% plate-load tolerance |
| Follower cathode resistors | 10.1 kΩ / 9.9 kΩ | Opposite ±1% cathode-resistor tolerance |

KG1 perturbation changes the Koren current law and therefore affects more than one local small-signal parameter. It is not equivalent to a guaranteed ±5% gm or rp tolerance. The cases are selected to expose sensitivity, not to represent a statistically justified population.

For every case, the differential input amplitude is recalculated to produce exactly 5.000 V RMS differential output. Harmonics 2–10 are extracted independently for each leg and for the differential output.

## 3. Results at 5 V RMS differential output

| Case | Required input (V RMS diff) | Differential THD H2–H10 | Differential H2 | Fundamental leg balance |
|---|---:|---:|---:|---:|
| Matched baseline | 0.20709 | 0.006727% | ≈0 mV | 0.00000 dB |
| Pair KG1 ±5% | 0.20711 | 0.006787% | 0.0447 mV RMS | −0.00174 dB |
| Follower KG1 ±5% | 0.20709 | 0.006798% | 0.0491 mV RMS | +0.01717 dB |
| Plate resistors ±1% | 0.20709 | 0.008146% | 0.2295 mV RMS | +0.17336 dB |
| Follower cathode resistors ±1% | 0.20709 | 0.006741% | 0.0210 mV RMS | +0.00039 dB |

Individual-leg THD at the same operating point is approximately:

| Case | Leg 1 THD | Leg 2 THD |
|---|---:|---:|
| Matched baseline | 0.02154% | 0.02154% |
| Pair KG1 ±5% | 0.02241% | 0.02068% |
| Follower KG1 ±5% | 0.02248% | 0.02064% |
| Plate resistors ±1% | 0.01706% | 0.02612% |
| Follower cathode resistors ±1% | 0.02194% | 0.02113% |

The ±1% plate-load case is the largest differential THD and fundamental amplitude-balance change among these limited cases. Its calculated 0.008146% THD remains below the 0.1% PERF-005 limit in this model, but that does not establish hardware compliance.

## 4. Interpretation and limitations

1. **Even-harmonic cancellation is mismatch-sensitive.** The matched baseline has essentially zero differential second harmonic, although each leg individually contains about 0.511 mV RMS of second harmonic. The mismatch cases show a non-zero differential H2.
2. **Plate-load matching matters in this selected set.** Opposite ±1% plate-load deviations produce about 0.173 dB fundamental leg-amplitude imbalance and the largest differential H2.
3. **The KG1 perturbations are not tube procurement limits.** No manufacturer distribution or matched-pair tolerance has been established.
4. **No reactive mismatch is represented.** The model contains no output capacitance, cable capacitance, transformer parasitics, relay resistance imbalance or feedback phase behavior. Phase balance cannot be inferred from this quasi-static calculation.
5. **No statistical confidence is implied.** This is a finite set of deterministic sensitivity cases, not Monte Carlo.
6. **Model validity remains the dominant limitation.** The JJ E88CC model still requires numerical curve digitization/validation; the tail source is still ideal in this calculation.

## 5. Next work

- Validate the JJ E88CC model against numerical plate/transfer-curve points and manufacturer typical data.
- Replace ideal tail current with the selected, fully calculated tail circuit.
- Add a justified tube-parameter population or measured matched-pair data before any Monte Carlo.
- Include reactive component and wiring mismatch, then extend through the complete XLR output network.
- Define XLR amplitude-balance, phase-balance and CMRR acceptance methods before architecture approval.

## 6. Evidence statement

**Performed:** script execution for the five deterministic cases; nonlinear operating-point solution at each sample; Fourier extraction of harmonics 2–10; read-back verification of the committed script and report.

**Not performed:** Monte Carlo, SPICE/LTspice, JJ curve digitization, measured tube matching, physical measurement, safety review, hardware work, component selection, PSU architecture selection, topology approval or G1 closure.

G1 remains OPEN.
