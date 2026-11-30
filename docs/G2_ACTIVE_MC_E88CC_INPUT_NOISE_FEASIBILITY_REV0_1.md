# G2 — Direct Active MC E88CC Input-Noise Feasibility Screen

**Revision:** 0.1  
**Recorded:** 2026-11-30T23:10:12+02:00 (Europe/Vilnius)  
**Status:** Literature-based feasibility screen; proposal only  
**Gate:** G2 PHONO MM/MC — OPEN

## 1. Objective

Test whether the existing MM E88CC input-stage operating point is a credible direct-active MC input candidate, using the Blencowe empirical average-triode noise model and the cartridge source-noise limits already recorded in the MC comparison.

This is not a design of a dedicated MC stage. It is a screening comparison that prevents the existing MM input-stage noise estimate from being silently assumed suitable for MC use.

## 2. Inputs and evidence

### Cartridge reference cases

- Denon DL-103: 40 Ω electrical impedance at 1 kHz; 0.3 mV output at 1 kHz, 50 mm/s.
- Ortofon MC Quintet Red: 7 Ω DC internal impedance; 0.5 mV output at 1 kHz, 5 cm/s.

The 40 Ω and 7 Ω values are treated as resistive proxies at 293.15 K. The Ortofon value is DC resistance, not a broadband impedance specification.

### E88CC candidate input section

From the existing MM candidate:
- \(I_a=1.6313\ \mathrm{mA}\)
- \(g_m=4.3784\ \mathrm{mS}\)
- \(\sigma=0.6\)
- \(K=6.2\times10^{-14}\)

The Q-point and gm are from the third-party Koren model, which has a quantified mismatch against the JJ typical point; see docs/G2_E88CC_KOREN_TYPICAL_POINT_MISMATCH_REV0_1.md.

### Blencowe empirical model

Using the paper's 1000 K cathode-temperature model:

\[
S_{e_g}(f)=\frac{3.5\times10^{-20}g_m/\sigma+K I_a^2/f}{g_m^2}
\]

The source paper's empirical constants are average historical-triode data, not current JJ-specific guaranteed noise.

## 3. Calculated E88CC input noise

At 1 kHz, the candidate E88CC input section gives:

\[
e_{n,E88CC}(1\,\mathrm{kHz})=4.683\ \mathrm{nV}/\sqrt{\mathrm{Hz}}
\]

Across the paper's 200 Hz–20 kHz band, the input-referred integrated noise is:

\[
EIN_{200-20k}=0.55084\ \mu\mathrm{V RMS}
\]

The calculated spectral density is 7.507 nV/√Hz at 200 Hz and 3.709 nV/√Hz at 20 kHz. This is the empirical average-triode estimate at the candidate MM operating point, not a measurement of a JJ E88CC sample.

## 4. Comparison with MC cartridge source noise

At 293.15 K:

\[
e_{n,source}=\sqrt{4kTR_s}
\]

| Cartridge | Source thermal noise | Integrated 200 Hz–20 kHz |
|---|---:|---:|
| DL-103, 40 Ω proxy | 0.8047 nV/√Hz | 0.11323 µV RMS |
| Quintet Red, 7 Ω proxy | 0.3366 nV/√Hz | 0.04737 µV RMS |

The candidate E88CC input noise is therefore:
- 5.82× the DL-103 source-noise density at 1 kHz; integrated noise ratio 4.86×.
- 13.91× the Quintet Red source-noise density at 1 kHz; integrated noise ratio 11.63×.

If this E88CC input-stage noise were simply added to the cartridge source noise, the modelled added-noise penalties would be approximately 15.42 dB (DL-103) and 22.89 dB (Quintet Red) at 1 kHz. Integrating both over 200 Hz–20 kHz gives approximately 13.92 dB and 21.34 dB respectively. These are comparison screens, not measured system penalties.

## 5. Comparison with the existing active-stage noise ceilings

The existing direct-active MC budget calculated the amplifier input-noise ceiling that would cause a 1 dB or 3 dB increase over cartridge source-noise power:

| Cartridge | 1 dB added-noise ceiling | 3 dB added-noise ceiling |
|---|---:|---:|
| DL-103 | 0.4095 nV/√Hz | 0.8028 nV/√Hz |
| Quintet Red | 0.1713 nV/√Hz | 0.3358 nV/√Hz |

The candidate E88CC's 4.683 nV/√Hz at 1 kHz exceeds these ceilings by:
- DL-103: 11.44× the 1 dB ceiling and 5.83× the 3 dB ceiling.
- Quintet Red: 27.34× the 1 dB ceiling and 13.94× the 3 dB ceiling.

Therefore, **the present MM E88CC input stage at its current candidate operating point is not a credible direct-active MC input if the design objective is to keep added amplifier noise within 1–3 dB of cartridge thermal noise.**

This does not prove that every tube-only active MC topology is infeasible. A dedicated circuit could use a different tube type, multiple parallel sections, a different operating point or a different gain distribution. Those alternatives require their own noise, headroom, loading, stability and power calculations; they must not inherit the MM stage's assumed noise performance.

## 6. Engineering disposition

**Classification:** literature-based estimate / analytical calculation / model-dependent engineering judgment.  
**Status:** proposal only; no active MC topology or noise target approved.

The screen strongly favors retaining the SUT option as the leading MC candidate for these low-output cartridges while a dedicated active tube MC design remains unproven. The LL1941 integrated partial-noise screen includes the SUT winding DCR, 47 kΩ secondary load and shared MM/RIAA noise terms, but still omits transformer core loss, hum, remaining resistor noise and physical pickup.

The model is especially uncertain because:
- Blencowe constants describe average historical triodes, not current JJ production.
- The E88CC Koren model has −11.83% current and −8.46% gm error at the JJ published typical point.
- The candidate MM input Q-point differs materially from the JJ published typical operating point.
- No frequency-resolved noise measurement of actual JJ E88CC sections at this bias is available.

Do not reject all active MC circuits from this single candidate. Do not select one based on the present evidence either.

## 7. Remaining work

1. Obtain or measure frequency-resolved noise spectra for representative E88CC sections at the intended MC-stage operating points.
2. Screen alternative high-gm tube types or parallel-section topologies using manufacturer curves and validated operating-point models.
3. Include all input-network, cathode/plate resistor, grid-stopper, heater and B+ noise terms.
4. Compare the active-stage complete noise spectrum against the loaded LL1941 SUT chain using one common bandwidth and cartridge/source impedance envelope.
5. Complete overload/headroom and supply-coupling analysis before choosing either MC architecture.

No SPICE simulation, physical noise measurement, tube characterization, qualified safety review or G2 gate closure is claimed.

## 8. Sources

- Merlin Blencowe, “Noise in Triodes with Particular Reference to Phono Preamplifiers,” JAES, Vol. 61, No. 11, pp. 911–916, November 2013 (user-supplied complete PDF).
- Denon, DL-103 official owner's manual: https://www.denon.com/on/demandware.static/-/Library-Sites-denon_apac_shared/default/dw78e89003/downloads/dl-103-owners-manual-global.pdf
- Ortofon, MC Quintet Red official product specifications: https://ortofon.us/products/mc-quintet-red
- Existing direct-active MC budget: docs/G2_ACTIVE_MC_NOISE_BUDGET_SCREEN_REV0_1.md.
- Existing E88CC candidate Q-point: docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md.
