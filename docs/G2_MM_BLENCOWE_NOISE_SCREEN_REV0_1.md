# G2 — Blencowe Empirical Triode Noise Applied to the MM Candidate

**Revision:** 0.1  
**Status:** Analytical empirical-model screen; proposal only  
**Recorded:** 2026-11-30T23:00:56+02:00 (Europe/Vilnius)  
**Gate:** G2 PHONO MM/MC

## 1. Objective

Apply Merlin Blencowe's complete six-page paper, “Noise in Triodes with Particular Reference to Phono Preamplifiers,” Journal of the Audio Engineering Society, Vol. 61, No. 11, November 2013, pp. 911–916, to the existing four-section MM candidate. This closes the source-acquisition blocker and replaces the previous white-noise-only tube estimate with a shot-plus-flicker empirical screen.

The source is the user-uploaded six-page PDF. The paper's equations, table and figures were read from the supplied document. This note does not claim that its average-valve constants predict an individual JJ sample.

## 2. Source-derived method

Blencowe Eq. (6), for the paper's stated typical cathode temperature of 1000 K, gives integrated anode-noise current:

\[
i_{aN}=\sqrt{3.5\times10^{-20}\frac{g_m}{\sigma}(f_2-f_1)
+K I_a^2\ln\left(\frac{f_2}{f_1}\right)}
\]

Eq. (7) gives equivalent input noise:

\[
v_{EIN}=\frac{i_{aN}}{g_m}
\]

The corresponding one-sided current-noise PSD used for frequency-by-frequency propagation is:

\[
S_{i_a}(f)=3.5\times10^{-20}\frac{g_m}{\sigma}
+\frac{K I_a^2}{f}
\]

and grid-referred voltage PSD is \(S_{e_g}=S_{i_a}/g_m^2\). The shot term is white; the flicker term is proportional to \(1/f\).

**Table 1 constants transcribed from page 4:**

| Type | \(\sigma\) | \(K\) |
|---|---:|---:|
| ECC88 (6DJ8) | 0.6 | 6.2 × 10⁻¹⁴ |
| ECC83 (12AX7) | 1.0 | 3.8 × 10⁻¹⁴ |

The paper's test noise bandwidth is 200 Hz–20 kHz (pages 3–5). Its measurement population includes historical worldwide production, not a controlled current JJ production lot. The author states the constants apply to a theoretically average triode and individual devices should not be expected to conform exactly.

**Important ECC83 qualification:** page 3 states the averaged ECC83 data are for both triodes in the envelope connected in parallel, and that a single triode can be expected to have approximately 3 dB worse EIN. The calculation therefore doubles the ECC83 single-section noise PSD (factor 2, +3.010 dB). This is an application of the author's stated correction, not a newly measured JJ property.

## 3. Candidate inputs and assumptions

The four Q-points and small-signal gm values are taken from the existing candidate Koren-model calculation and its AC-response module; they are not manufacturer-guaranteed or measured values.

| Section | Ia | gm used | Source constants |
|---|---:|---:|---|
| E88CC input gain | 1.6313 mA | 4.3784 mS | ECC88, sigma=0.6, K=6.2e-14 |
| E88CC RIAA follower | 12.0068 mA | 11.1429 mS | ECC88, same constants |
| ECC83S post-RIAA gain | 0.6997 mA | 1.4167 mS | ECC83, sigma=1.0, K=3.8e-14, single-section +3 dB correction |
| ECC83S final follower | 2.0091 mA | 1.9993 mS | ECC83, same constants and correction |

Integration is performed from 200 Hz to 20 kHz with 100,001 logarithmically spaced points. Each triode's uncorrelated grid-equivalent noise PSD is propagated through the existing nominal complex small-signal transfer from that triode's grid to the phono output. The four output contributions are RSS-combined.

The transfer model is inherited from the existing mm_full_chain_ac_response.py model: it retains the project's loaded-node RIAA reference plane and candidate stage loading. No new SPICE model or measurement is implied.

## 4. Calculated result

| Noise source | Phono-output contribution, 200 Hz–20 kHz |
|---|---:|
| E88CC input gain | 36.451 µV RMS |
| E88CC RIAA follower | 3.851 µV RMS |
| ECC83S post-RIAA gain | 67.350 µV RMS |
| ECC83S final follower | 0.996 µV RMS |
| **Four-triode RSS total** | **76.685 µV RMS** |

The dominant modelled terms are the ECC83S post-RIAA gain section and the E88CC input section. The RIAA follower's own noise is strongly attenuated by the following RIAA network; the final follower's contribution is small because it follows the high-gain post-RIAA stage.

This is the **tube-generated noise contribution only**. It is not the complete phono-output noise floor and is not an S/N result. Cartridge resistance/inductance, input loading, passive RIAA resistor noise and other passive source terms must be propagated and combined using compatible bandwidths and reference planes. Grid-current noise, microphonics, heater hum, B+ noise and coupling/layout noise are not included.

## 5. Cross-checks and interpretation

- Dimensional check: the shot coefficient times gm has units A²/Hz; K Ia²/f is the flicker-current PSD under the paper's Eq. (3) convention. Dividing by gm² gives V²/Hz.
- Integrating the PSD analytically gives Eq. (6): the white term multiplies (f2-f1), and the flicker term integrates to ln(f2/f1).
- The ECC83 single-section correction is explicitly applied as 2x PSD, equivalent to sqrt(2) noise voltage.
- The calculation uses the paper's 200 Hz lower limit; it does not claim coverage from 20–200 Hz, where the 1/f term continues to rise and subsonic/warp behavior matters.
- The previous 59.539 µV RMS white-only result used a different 20 Hz–20 kHz integration and an approximate 2.5/gm equivalent resistance. It is not a directly comparable number. The new result includes empirical flicker noise and uses the paper's stated bandwidth.
- The candidate E88CC Koren model already has a material mismatch against JJ typical data. Consequently the Q-points and gm inputs carry model uncertainty. The empirical constants are also averages across other production populations. The result is a screening estimate, not a guaranteed or validated tube-noise prediction.

## 6. Practical conclusions from the source

Blencowe's page 6 conclusions are directly relevant to this candidate:
- Each tube type has an optimum anode current for a specified noise bandwidth; Eq. (7) can estimate it if gm, sigma and K are known.
- Higher-gm triodes generally offer lower intrinsic noise, but microphonics and grid current may offset the advantage.
- The author recommends passive loading for minimum noise and warns that active loads/current sources and totem-pole/half-mu/SRPP stages can degrade SNR through their noise current.
- Heater-voltage reduction may improve noise below about 1 mA but tends to worsen it above that current, with reduced cathode life also a concern.

These are source conclusions, not project design approvals. In particular, the paper does not justify changing the present candidate operating points without re-optimizing gain, headroom, dissipation, loading, heater conditions and the actual tube's characteristics.

## 7. Limitations and next work

1. Obtain representative frequency-resolved noise measurements for the actual candidate tube types and operating points, or obtain traceable manufacturer data matching those operating points. Blencowe's model is only an average-population estimate.
2. Extend the integrated noise calculation below 200 Hz with a defensible flicker model and include cartridge/source resistance, input loading and every passive resistor at consistent reference planes.
3. Reconcile all contributions over the project-defined S/N measurement bandwidth and weighting once those requirements are fixed.
4. Revisit optimum-current selection only after validating gm(Ia) and the model's applicability; do not treat this screen as approval to change Q-points.

No SPICE noise simulation, physical noise measurement, tube characterization, circuit approval or G2 gate closure was performed.


## Proposed 50 kΩ T-pad input-load sensitivity — 2026-12-01

The original tube-noise result above uses a 100 kΩ Q4 output load. Repeating the same Blencowe PSD propagation with a 50 kΩ resistive termination gives:

| Tube-noise source | Output contribution |
|---|---:|
| E88CC input gain | 36.2742 µV RMS |
| E88CC RIAA follower | 3.8324 µV RMS |
| ECC83S post-RIAA gain | 67.0243 µV RMS |
| ECC83S final follower | 0.9907 µV RMS |
| **Four-section RSS** | **76.3134 µV RMS** |

The 50 kΩ load changes the four-section RSS from 76.6849 µV to 76.3134 µV. This is a small output-transfer change; it does not reduce the uncertainty of the historical Blencowe constants or the Koren-derived gm/Q-points. The real T-pad resistor network is not represented by a single 50 kΩ termination.

The calculation function and script now accept an explicit output-load argument and the command-line run prints both 100 kΩ and 50 kΩ cases. The script was inspected after editing but has not been executed as a file in this runtime.
