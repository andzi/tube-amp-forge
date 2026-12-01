# G3 T-pad and E88CC Volume-Buffer Input-Capacitance Screen

**Revision:** 0.1  
**Status:** Analytical interface screen; volume attenuator and buffer remain proposals  
**Date:** 2026-12-01  
**Affected requirements:** PERF-001 (10 Hz–50 kHz, +0/−0.5 dB); PERF-009 (channel balance); G3 volume/tone interface

## 1. Objective

Extend the earlier 20 kHz-only T-pad output-capacitance budget to the full PERF-001 upper frequency of 50 kHz, and estimate the E88CC cathode-follower grid input capacitance from the candidate operating point already recorded in the project.

## 2. Controlled project inputs

- Proposed matched T-pad characteristic impedance: 50 kΩ.
- With matched source/load terminations, calculated T-pad output Thevenin resistance: 25.000 kΩ at every code.
- Existing source-impedance sensitivity gives a maximum 25.538 kΩ output resistance for the 2.2 kΩ external-source sensitivity case. This is a sensitivity bound, not a confirmed source-selector impedance.
- Proposed volume-buffer termination: 50 kΩ AC grid-reference resistance.
- Candidate JJ E88CC cathode-follower point reused from the existing MM RIAA-follower screen: 180 V B+, 80 V grid reference, 6.8 kΩ cathode resistor, 12.007 mA, model-derived gm = 11.143 mS and rp = 3.13 kΩ.
- JJ E88CC datasheet-transcribed interelectrode capacitances: Cgk = 3.1 pF and Cga = 1.4 pF. The datasheet gives no tolerance or measurement conditions for these capacitances.

These are candidate/interface inputs, not approved component choices or a finalized volume-buffer circuit.

## 3. Cathode-follower input capacitance estimate

For the unloaded small-signal cathode-follower estimate, with the anode treated as AC ground and the cathode resistor as the dominant AC load:

```
Av = gm*Rk / (1 + gm*Rk + Rk/rp)
```

Using gm = 11.143 mS, Rk = 6.8 kΩ and rp = 3.13 kΩ:

- Av = 0.959813.
- Cin = Cgk + Cga*(1 - Av) = 3.1563 pF.

This is a first-order estimate. A deliberately conservative interelectrode-only bound, allowing Av to range from 0 to 1, is 3.1–4.5 pF. The actual tone-network load, cathode-node coupling, grid stopper, wiring, socket, PCB and relay parasitics are not included. The E88CC Koren model has a documented mismatch against JJ typical data; its gm/rp values are screening inputs, not validated device parameters.

## 4. Full-band output-node capacitance limit

For a lumped shunt capacitance C at the T-pad output:

```
L(f) = 10*log10(1 + (2*pi*f*Rth*C)^2) dB
Cmax = sqrt(10^(Lmax/10)-1)/(2*pi*f*Rth)
```

At the nominal Rth = 25.000 kΩ:

| Frequency | Cmax for 0.10 dB | Cmax for 0.25 dB | Cmax for 0.50 dB |
|---:|---:|---:|---:|
| 20 kHz | 48.58 pF | 77.48 pF | 111.19 pF |
| 50 kHz | 19.43 pF | 30.99 pF | 44.48 pF |

At the 25.538 kΩ source-impedance sensitivity bound, the 50 kHz limits reduce to 19.02 pF, 30.34 pF and 43.54 pF respectively.

The estimated 3.1563 pF tube input capacitance alone produces:
- 0.000427 dB loss at 20 kHz, nominal Rth = 25 kΩ.
- 0.002668 dB loss at 50 kHz, nominal Rth = 25 kΩ.
- 0.002784 dB loss at 50 kHz, Rth = 25.538 kΩ sensitivity bound.

The conservative 4.5 pF interelectrode-only bound produces 0.00542 dB at 50 kHz and 25 kΩ. Thus the tube's electrode capacitance is not the limiting item in this first-order model. The remaining nominal 0.10 dB capacitance allowance at 50 kHz is approximately 16.28 pF after subtracting the 3.1563 pF estimate; it is approximately 14.52 pF under the 25.538 kΩ sensitivity bound.

## 5. Engineering disposition

1. The previous 20 kHz-only budget is insufficient as a full PERF-001 interface limit. The governing frequency for this single-pole shunt-capacitance screen is 50 kHz.
2. The E88CC candidate's intrinsic input capacitance appears small relative to the 50 kHz budget.
3. Relay off-state capacitance, PCB/wiring capacitance, grid stopper placement, the actual 50 kΩ reference implementation and source-impedance variation now dominate the remaining interface-capacitance uncertainty.
4. Keep 0.10 dB as a provisional engineering allocation only. PERF-001's approved total response limit remains +0/−0.5 dB.
5. The 25 kΩ matched T-pad and E88CC buffer remain proposals. No relay part, layout, final buffer circuit or tone-network transfer has been selected.

## 6. Cross-checks and limitations

- Dimensional check: 2πfRthC is dimensionless.
- Limiting case: C → 0 gives 0 dB loss; the calculated loss increases monotonically with f, Rth and C.
- Independent arithmetic was evaluated from the closed-form equation for both nominal and source-impedance sensitivity Rth.
- This is not a full network AC analysis, SPICE simulation, tube-noise analysis, measurement or safety validation. It excludes distributed capacitance, frequency-dependent source/load impedance, relay contact coupling, downstream transfer and all component tolerances.

## 7. Sources

1. JJ Electronic, **E88CC / 6922 datasheet**, official manufacturer PDF: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf. Source revision/date not stated in the PDF.
2. Project transcription: `docs/datasheets/JJ_E88CC_6922_DATASHEET_TRANSCRIPTION.md`, Section 6 (interelectrode capacitances).
3. Project candidate point: `docs/G1_INTEGRATED_LINE_STAGE_AND_POWER_RECONCILIATION.md`, Section 3.2. The point is explicitly model-derived and reused as a proposal.
4. Project requirement: `docs/REQUIREMENTS.md`, PERF-001.
5. Prior T-pad interface analyses: `docs/G3_TPAD_ALL_CODE_NOISE_REV0_1.md`, `docs/G3_TPAD_SOURCE_IMPEDANCE_SENSITIVITY_REV0_1.md` and `docs/G3_TPAD_OUTPUT_CAPACITANCE_BUDGET_REV0_1.md`.

**Evidence classification:** manufacturer datasheet capacitances (as transcribed); model-derived candidate operating point; analytical calculation; engineering judgment. No SPICE or physical validation is claimed.
