# G1 ECC83S Line-Stage — 5 V RMS Internal-Swing Nonlinear Headroom Screen

**Created:** 2026-11-30T10:21:50+02:00  
**Revision:** 0.1  
**Status:** Preliminary analytical Koren-model result; candidate only  
**Gate:** G1 OPEN  
**Requirements:** PERF-001 through PERF-005, PERF-011, OUT-007  
**Calculation method:** Re-execution of the repository's quasi-static phase-domain Koren calculation; not SPICE/LTspice.

## 1. Why this calculation is necessary

The approved line-stage maximum-output requirement is at least 5 V RMS at 1 kHz into 10 kΩ with no more than 0.1% THD (PERF-005). The current ECC83S common-cathode plus cathode-follower candidate precedes a separate output stage. Its own nonlinear distortion must be quantified because distortion generated here will remain at the system output unless an enclosing feedback path or a redesign reduces it.

This calculation does not assume that the 50 kΩ internal stress load is the final 10 kΩ connector load. It asks what the existing candidate line block does when its cathode-follower output is 5 V RMS into the documented 50 kΩ stress load.

## 2. Inputs

From `docs/G1_LINE_STAGE_OPERATING_POINT_PRELIMINARY.md` and `analysis/line_stage/ecc83_line_stage_quasistatic.py`:

- B+ = 250 V
- Gain-stage plate resistor = 47 kΩ
- Gain-stage cathode resistor = 2.26 kΩ
- Follower cathode resistor = 40.2 kΩ
- Follower grid reference = 80 V
- Follower grid return = 1 MΩ
- Interstage grid-current resistance = 2 kΩ
- AC stress load = 50 kΩ
- JJ ECC83S Koren parameters as recorded in the existing script
- 1 kHz sine, 1024 uniformly spaced phase samples, H2–H10 Fourier projection
- Idealized interstage coupling at 1 kHz; tube capacitances and capacitor parasitics omitted

The Koren model has only a single published typical-point comparison in the current record; it is not validated across the signal trajectory. Treat results as a warning/sensitivity screen, not an accurate distortion prediction.

## 3. Numerical result

A numerical input search was performed using the same quasi-static solver equations to find the first-stage grid drive that produces 5.000 V RMS fundamental at the follower output into 50 kΩ.

| Quantity | Calculated result |
|---|---:|
| First ECC83S grid input | 0.39785 V RMS |
| Follower output fundamental | 5.000 V RMS |
| H2–H10 THD | **0.4880%** |
| Follower minimum (V_{gk}) | −1.0023 V |
| Follower maximum (V_{gk}) | −0.5399 V |
| Peak grid current in model | 0 mA |
| Gain-stage plate range | 203.647–218.836 V |
| Follower cathode range | 73.627–87.765 V |

The model predicts no positive-grid conduction at this particular drive level. This does not establish transient grid-current safety or behavior at other operating conditions.

### Comparison with approved limits

- 0.4880% is approximately **4.88 times** the PERF-005 maximum-output limit of 0.1%.
- It is approximately **48.8 times** the 0.01% 1 kHz THD limit in PERF-002, although PERF-002 is specified at 1 V RMS connector output, not this internal 5 V RMS node.

These ratios are diagnostic comparisons only: the simulated/calculated node is internal and loaded by 50 kΩ, whereas the approved performance limits apply at the output connector into 10 kΩ.

## 4. Engineering consequence

The present ECC83S line-block candidate creates a significant nonlinear-distortion burden before the dedicated output stage. A downstream output stage without feedback enclosing this line block cannot be assumed to remove that distortion. Even a feedback loop around only the output stage would not correct distortion generated upstream.

Therefore the existing candidate must not be accepted based on its DC operating point or small-signal gain alone. Before architecture selection, compare:
1. Lower gain and redistributed gain across tube stages.
2. A more linear tube operating point/topology with adequate swing and dissipation margin.
3. A feedback arrangement that genuinely encloses the nonlinear line-stage block, with stability and overload recovery analysed.
4. A lower-loss tone network only if the resulting gain budget and approved controls remain satisfied.

No option is selected here. The exact tone-network component values and control extrema are still absent, so the maximum-boost system drive cannot yet be calculated honestly.

## 5. Limitations

- Quasi-static Koren-law phase evaluation, not time-domain circuit simulation.
- No coupling-capacitor reactance, tube capacitance, wiring parasitics, transformer/output-stage loading or realistic source impedance.
- No tube production spread, ageing, noise or validated nonlinear model residuals across the full trajectory.
- The 50 kΩ load is a documented internal stress case, not the approved output connector load.
- No LTspice/SPICE run, Monte Carlo, physical measurement or performance verification is claimed.

## 6. Next necessary verification

1. Validate ECC83S model plate and transfer curves over the calculated trajectory.
2. Build the complete line-stage + exact tone network + output-stage model, including 10 kΩ connector load and feedback boundaries.
3. Run preserved LTspice transient and FFT analyses at 1 V and 5 V RMS connector output, plus 20 Hz and 20 kHz acceptance conditions.
4. Compare gain/headroom at all tone-control extremes once the actual passive network and potentiometer tracks are defined.
5. Reject or revise this candidate if the integrated model cannot meet PERF-002 through PERF-005 with credible margin.

**Disposition:** This is a material warning against treating the current ECC83S line block as a finished design. It does not by itself prove a system-level PERF-005 failure because the complete output-stage and feedback boundaries are not yet modelled. G1 remains OPEN.

## 7. Source

- Project-controlled operating-point and solver: `docs/G1_LINE_STAGE_OPERATING_POINT_PRELIMINARY.md`, `analysis/line_stage/ecc83_line_stage_quasistatic.py`
- JJ Electronic ECC83S datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc83s.pdf
