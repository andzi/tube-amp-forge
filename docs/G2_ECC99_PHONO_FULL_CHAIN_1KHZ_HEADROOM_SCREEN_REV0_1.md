# G2 — 1 kHz Full-Chain Headroom Screen with ECC99 Q4 Candidate

**Revision:** 0.1  
**Recorded:** 2026-11-30T23:59:58+02:00 (Europe/Vilnius)  
**Status:** Conditional analytical chain screen; ECC99 model region unvalidated  
**Gate:** G2 PHONO MM/MC — OPEN

## 1. Objective

Check the complete candidate MM/RIAA chain at 1 kHz with the provisional ECC99 Q4 follower (Vgk=−7.5 V) against the 5× Quintet Red / LL1941 1:16 cartridge-output stress case. The purpose is to identify which triode section reaches the approximate positive-grid boundary first.

## 2. Inputs and assumptions

- Quintet Red loaded LL1941 1:16 secondary signal: 7.610 mV RMS at 5 cm/s.
- Stress multiplier: 5×, giving 38.050 mV RMS at the Q1 grid. This is an engineering assumption, not an approved groove-velocity requirement.
- Q1 loaded gain: 19.0947 V/V at 1 kHz; Q1 cathode small-signal gain: 0.97327 V/V from the two-node common-cathode model using gm=4.378 mS, rp=6.96 kΩ, Ra=100 kΩ and Rk=1.5 kΩ.
- Q2 loaded cathode-follower gain: 0.952305 V/V.
- RIAA network transfer to Q3 grid: 0.0990810 V/V.
- Q3 ECC83S post-RIAA stage: Vgk,Q=−1.049 V; 470 µF cathode bypass; Q3 grid signal is therefore treated as essentially the full small-signal Vgk signal at 1 kHz.
- Q3 loaded gain with the leading 470 kΩ Q4 grid-return candidate: 63.707 V/V.
- ECC99 Q4 candidate: two sections in parallel, Vgk,Q=−7.5 V, Rk common=34.954 kΩ, 22 Ω per-section ballast, 100 kΩ output load.
- Q4 grid-return value 470 kΩ is a provisional analysis candidate, not an approved value.
- Approximate Vgk=0 boundary is used only as a screening marker. It is not a physical grid-current model.

## 3. Corrected instantaneous grid-to-cathode signal

The previous headroom calculation incorrectly added the full cathode-follower grid input signal to the quiescent Vgk while holding the cathode fixed. That is not valid for Q2 or Q4: their cathodes follow the grid. The instantaneous relation is:

\[
v_{gk}(t)=V_{gk,Q}+v_g(t)-v_k(t)
\]

For Q2, the first-order AC Vgk signal is (1−Av) times the grid signal. For Q4, the phase-by-phase nonlinear solver now calculates each section's cathode as the common output node plus its individual 22 Ω ballast drop, and evaluates instantaneous Vgk directly.

For the 5× Quintet Red / LL1941 1:16 case with 470 kΩ Q4 grid return:

| Stage | Q-point Vgk | AC grid signal RMS | Corrected peak Vgk | Method |
|---|---:|---:|---:|---|
| Q1 E88CC input gain | −2.447 V | 38.050 mV | −2.446 V | Two-node small-signal cathode tracking |
| Q2 E88CC RIAA follower | −1.646 V | 726.55 mV | −1.597 V | (1−0.952305) cathode-follower tracking |
| Q3 ECC83S post-RIAA gain | −1.049 V | 68.554 mV | −0.952 V | 470 µF cathode bypass; 1 kHz |
| Q4 ECC99 parallel follower | −7.500 V | 4.3673 V | −7.129 V | 8192-phase nonlinear Koren solution |

Q4's complete calculated instantaneous Vgk range is −7.880 to −7.129 V. The modelled Q4 output is 4.1001 V RMS, with H2–H10 THD 0.041981%. The corrected result shows that Q4 cathode tracking keeps its Vgk close to its quiescent value; the previous fixed-cathode estimate of −1.324 V was wrong.

Q3 is the closest stage to the approximate Vgk=0 boundary in this 1:16 5× case, at approximately −0.952 V. Q2's corrected margin is approximately 1.597 V, not 0.619 V. These remain model-based 1 kHz screens, not production margins.

## 4. Cartridge / SUT comparison at 5×

The table compares the 5× reference cases using the same candidate Q-points. Q2 uses cathode-follower tracking; Q3 is treated as a bypassed common-cathode stage; Q4 uses the nonlinear phase solver.

| Cartridge / ratio | Q1 peak Vgk | Q2 peak Vgk | Q3 peak Vgk | Q4 peak Vgk | First-order result |
|---|---:|---:|---:|---:|---|
| 2M Red MM | −2.446 V | −1.611 V | −0.979 V | −7.231 V | All remain below Vgk=0 |
| DL-103, LL1941 1:16 | −2.446 V | −1.622 V | −0.999 V | −7.309 V | All remain below Vgk=0 |
| Quintet Red, LL1941 1:16 | −2.446 V | −1.597 V | −0.952 V | −7.129 V | All remain below Vgk=0 |
| Quintet Red, LL1941 1:32 | −2.444 V | −1.558 V | −0.874 V | −6.838 V | All remain below Vgk=0 in this 1 kHz model |

For the 1:32 Quintet case, Q4 grid drive is 7.8773 V RMS and the nonlinear Koren screen gives 7.3949 V RMS output, 0.07626% H2–H10 THD, and instantaneous Vgk from −8.194 to −6.838 V. This is not a complete overload approval: line-stage maximum level, transformer response/core flux, low-frequency RIAA boost, high-frequency groove velocity, tube spread and actual grid-current behavior remain to be checked.

The previous conclusion that 1:32 exceeds Q2 and Q4 positive-grid boundaries was based on treating both follower cathodes as fixed. That conclusion is withdrawn. The 1:32 option remains a higher-output candidate and is not the preferred default pending full-chain gain, line-stage headroom, SUT loading/noise and frequency-response analysis. It is unsuitable for the cited DL-103 if its reflected cartridge load is below the manufacturer's ≥100 Ω recommendation.

## 5. Engineering disposition

The 470 kΩ Q4 grid-return candidate remains provisional. The corrected 1 kHz calculation does not identify Q2 or Q4 positive-grid operation as the limiting mechanism at the 5× Quintet Red / LL1941 1:16 case. Q3 has the smallest calculated negative-grid margin, approximately 0.952 V, because it is a bypassed common-cathode gain stage. The Q2 cathode follows its grid, and the Q4 parallel ECC99 cathode follower follows its grid.

Do not infer a maximum groove-velocity multiplier from these nominal calculations. The models omit physical grid current, tube variation and full-band nonlinear behavior. The 5× multiplier remains an engineering stress assumption, not an approved requirement.

## 6. Limitations

- This is a 1 kHz screen; it does not cover RIAA low-frequency boost, warp/subsonic overload, high-frequency groove velocity or transformer saturation.
- Q1/Q2/Q3 transfers are small-signal calculations; Q4 is a quasi-static Koren calculation.
- The ECC99 low-current operating region has not been validated against JJ curves.
- Koren triode models do not model grid current, grid conduction or clipping recovery.
- Tube variation, resistor tolerance, cartridge output variation, section mismatch, thermal effects and source impedance tolerance are not included.
- The 5× multiplier is an engineering assumption, not an approved performance requirement.

No SPICE simulation, physical measurement or safety review is claimed.


## Q3 loading correction for the ECC99 grid return — 2026-12-01

The original screen's Q3 gain of 67.1094 V/V and Q4 grid drive of 4.6006 V RMS assumed a 1 MΩ Q3 AC load. That is inconsistent with the proposed 200 kΩ ECC99 Q4 grid return. Q3's source resistance is approximately 180 kΩ || 68.7 kΩ = 49.72 kΩ. The 200 kΩ return therefore lowers Q3 gain to 56.420 V/V and reduces the actual 5× Quintet Red / LL1941 1:16 Q4 grid drive to 3.8678 V RMS. Q4 peak Vgk becomes −2.030 V, giving 2.03 V margin to the approximate Vgk=0 boundary. Q2 remains limiting at −0.619 V.

The follow-on grid-return sweep identifies 470 kΩ as the leading provisional candidate, not an approved value. At 470 kΩ, Q3 gain is 63.707 V/V, Q4 grid drive is 4.3673 V RMS and peak Vgk is −1.324 V. Q2 remains the limiting stage in the 1:16 case. At 1 MΩ, the Q4 grid drive returns to 4.6006 V RMS and peak Vgk is −0.994 V. The 1:32 case still exceeds the Q2 and Q4 positive-grid boundaries for all compared values.

The original 4.6006 V RMS input remains a valid standalone, more severe ECC99 follower stress test, but it is not the actual full-chain grid drive when Q4's grid-return resistor is below 1 MΩ. The corrected gain, noise and loading trade-off is in docs/G2_ECC99_Q3_LOAD_AND_FULL_CHAIN_GAIN_CORRECTION_REV0_1.md and the reproducible script analysis/phono/ecc99_q3_loading_full_chain_correction.py. No circuit value or gain is approved.
