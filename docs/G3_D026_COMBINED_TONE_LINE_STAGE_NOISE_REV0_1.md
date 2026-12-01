# Combined G3 Tone Network + D-026 Line Stage — Tube and Resistor Noise MNA Screen

**Revision:** 0.1  
**Date:** 2026-12-01  
**Status:** Analytical partial noise budget; candidate model only  
**Affected requirements:** PERF-006; G3 tone and D-026 G1 line-stage candidate  
**Calculation:** analysis/line_stage/g3_tone_d026_combined_noise_mna.py

## 1. Objective and reference plane

Propagate D-026 ECC83 tube noise and all explicit tone-network/D-026 resistor thermal noise through the combined passive-tone + D-026 MNA. The tone network is connected to the actual D-026 input coupling capacitor and grid network, so no constant equivalent-C input load is added.

The output reference plane is the internal D-026 output node, before the RCA/XLR output stage. The calculation uses shorted input conditions: the buffer source is zeroed through an assumed 150 Ω output impedance. That 150 Ω is an active-stage output-impedance assumption, **not** a physical resistor noise source. E88CC buffer noise is separately excluded.

The common integration band is 200 Hz–20 kHz because the Blencowe tube-noise model is only applied over the bandwidth used by the paper. A-weighting is mathematical analog weighting, normalized at 1 kHz; no analyzer conformance is claimed.

## 2. Circuit and noise-source method

The combined matrix includes:
- the candidate passive network: R1=10 kΩ, R2=R6=20 kΩ linear pots, R3=10 kΩ, R4=680 Ω, R5=1.5 MΩ, C1=C2=51 nF and C3=C4=2.0 nF;
- the full D-026 three-triode linearization, Q points, Cgk/Cga/Cak, 1 MΩ grid returns, coupling capacitors, 22 pF compensation, global feedback and 100 kΩ output load;
- nominal/stress grid stoppers, internal-node stray capacitance and output-stage input capacitance.

### Tube noise

Each Blencowe equivalent grid-voltage noise source is represented as an ideal series voltage source between the external grid network and a separate internal triode-grid node, enforced by an MNA auxiliary current unknown. No grid is clamped to ground.

The average-triode PSD is:

S_eg(f) = 2 * [3.5e-20 * gm / sigma + K * Ia^2 / f] / gm^2

with sigma=1, K=3.8e−14 and factor 2 for a single ECC83 triode section. Q1/Q2 use Ia=0.77408 mA and gm=1.40449 mS; Q3 uses Ia=2.00907 mA and gm=1.99931 mS. These are nominal third-party Koren-model Q-point estimates, not measured JJ tube data.

### Resistor noise

Each explicit resistor is represented by an independent Norton current source. For a direct shunt resistor, PSD is 4*k*T/R. For a resistor R in a series RC branch with total impedance Z, terminal current PSD is 4*k*T*R/|Z|^2. This covers the D-026 input/interstage grid stoppers and global-feedback resistor as well as the passive network.

Tone-pot track sections are treated as two independent resistors on either side of an ideal wiper. Wiper contact resistance/noise is excluded. The 150 Ω active buffer output impedance is used to terminate the tone network but is not assigned Johnson noise.

Temperature is 290 K. All listed noise sources are assumed mutually uncorrelated and RSS-combined.

## 3. Results

A-weighted contributions at the internal D-026 output, 200 Hz–20 kHz:

| Contribution | Nominal | Stress |
|---|---:|---:|
| Q1 ECC83 gain triode | 11.3019 µV | 11.3058 µV |
| Q2 ECC83 gain triode | 0.6259 µV | 0.6330 µV |
| Q3 ECC83 follower | 0.0541 µV | 0.0587 µV |
| **All ECC83 tube noise RSS** | **11.3194 µV** | **11.3237 µV** |
| Passive tone-network resistor RSS | 11.7289 µV | 11.6833 µV |
| D-026 resistor RSS | 10.9387 µV | 15.9190 µV |
| **All resistor noise RSS** | **16.0381 µV** | **19.7462 µV** |
| **Tube + resistor partial RSS** | **19.6304 µV** | **22.7627 µV** |

Unweighted 200 Hz–20 kHz results:
- Nominal: tube 14.0987 µV, resistors 19.6872 µV, combined partial 24.2148 µV RMS.
- Stress: tube 14.1140 µV, resistors 24.4698 µV, combined partial 28.2485 µV RMS.

### Dominant individual resistor contributions

| Resistor source | Nominal A-weighted | Stress A-weighted |
|---|---:|---:|
| Tone R1, 10 kΩ | 6.5191 µV | 6.4932 µV |
| Bass-pot upper segment | 1.0073 µV | 1.0032 µV |
| Bass-pot lower segment | 1.1038 µV | 1.0992 µV |
| Tone R3, 10 kΩ | 6.9342 µV | 6.9067 µV |
| Tone R4, 680 Ω | 3.4289 µV | 3.4153 µV |
| Tone R5, 1.5 MΩ | 0.6596 µV | 0.6570 µV |
| Treble-pot upper segment | 3.9964 µV | 3.9820 µV |
| Treble-pot lower segment | 4.0728 µV | 4.0582 µV |
| D-026 K1 cathode, 2.26 kΩ | 8.5066 µV | 8.5100 µV |
| D-026 input grid stopper | 5.9908 µV | 12.9383 µV |
| D-026 feedback resistor, 30 kΩ | 2.3365 µV | 2.3374 µV |
| D-026 P1 plate, 68 kΩ | 2.0708 µV | 2.0716 µV |
| D-026 G1 grid return, 1 MΩ | 0.9899 µV | 1.6561 µV |

The first-stage cathode resistor, tone-network R1/R3, treble-pot track and D-026 input grid stopper dominate. The 4.7 kΩ stress grid stopper materially raises its noise contribution.

## 4. Interpretation

1. Adding the passive tone network does not materially change the D-026 tube-generated partial; Q1 remains dominant.
2. The passive tone network itself adds approximately 11.7 µV RMS A-weighted at the D-026 output, mainly through its 10 kΩ input/ground resistors and 20 kΩ treble-pot track.
3. The combined tube-plus-resistor partial is approximately 19.63 µV nominal and 22.76 µV stress, A-weighted over 200 Hz–20 kHz.
4. The D-026 input grid stopper remains a significant stress-case term. Reducing its value is not recommended without a separate RF/stability/layout assessment.
5. The 150 Ω buffer output impedance is a termination assumption only. The buffer's own noise and the T-pad's resistor noise must be added at the same reference plane before any PERF-006 comparison.

## 5. Exclusions and limitations

Excluded:
- E88CC volume-buffer tube noise and T-pad resistor noise;
- potentiometer wiper/contact resistance and noise, pot taper error and gang mismatch;
- RCA/XLR output-stage tube/resistor noise and output-connector transfer;
- source selector, relay contacts, heater hum, PSU ripple, magnetic coupling, microphonics and grid-current noise;
- noise below 200 Hz and above 20 kHz;
- tube production spread, ageing and temperature variation;
- component tolerance and channel-to-channel statistical mismatch.

The Blencowe constants describe an average historical triode population and are not a guaranteed prediction for current JJ ECC83S samples. The D-026 Q points derive from the project's third-party Koren model. No SPICE noise analysis, physical measurement, complete-system noise budget or safety review was performed.

## 6. Engineering disposition

Carry **19.63 µV nominal / 22.76 µV stress A-weighted** as the combined tone-network + D-026 tube/resistor partial at the internal D-026 output, restricted to 200 Hz–20 kHz. This is not a PERF-006 result and must not be compared directly with the connector noise ceiling until downstream transfer, E88CC buffer/T-pad noise, RCA/XLR noise and the approved measurement bandwidth are included.

Next: propagate E88CC buffer and T-pad noise through the same combined MNA; add output-stage noise and connector transfer; then reconcile the complete system noise budget. No requirement or approved decision is changed; no gate is closed.

## 7. Sources

1. Merlin Blencowe, “Noise in Triodes with Particular Reference to Phono Preamplifiers,” *Journal of the Audio Engineering Society*, Vol. 61, No. 11, November 2013, pp. 911–916; project use recorded in docs/G2_MM_BLENCOWE_NOISE_SCREEN_REV0_1.md.
2. docs/G1_ECC83S_GLOBAL_FEEDBACK_AC_MNA_REV0_3.md and analysis/line_stage/ecc83_global_feedback_ac_mna.py, D-026 Q points and topology.
3. docs/G3_SYMMETRIC_JAMES_TONE_NETWORK_CANDIDATE_REV0_1.md, passive tone candidate.
4. Standard Johnson–Nyquist resistor thermal-noise relations at 290 K.

No SPICE simulation, physical measurement, PERF-006 verification, design approval or G1/G3 gate closure is claimed.
