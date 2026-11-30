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
- Q1 loaded gain: 19.0947 V/V at 1 kHz.
- Q2 loaded follower gain: 0.952305 V/V.
- RIAA network transfer to Q3 grid: 0.0990810 V/V.
- Q3 loaded gain: 67.1094 V/V.
- ECC99 Q4 candidate: two sections in parallel, Vgk=−7.5 V, 200 kΩ grid return, 100 kΩ output load.
- Approximate grid-current warning boundary: Vgk=0 V. This is not a grid-current model.

## 3. Signal levels and positive-grid margins

| Stage | Q-point Vgk | AC grid signal RMS | Positive peak Vgk | Margin to Vgk=0 |
|---|---:|---:|---:|---:|
| Q1 E88CC input gain | −2.447 V | 38.050 mV | −2.393 V | 2.393 V |
| Q2 E88CC RIAA follower | −1.646 V | 726.55 mV | −0.619 V | 0.619 V |
| Q3 ECC83S post-RIAA gain | −1.049 V | 68.554 mV | −0.953 V | 0.953 V |
| Q4 ECC99 parallel follower | −7.500 V | 4.6006 V | −0.994 V | 0.994 V |

The Q1 plate signal is 0.7266 V RMS; Q2 cathode signal is 0.6919 V RMS; Q3 plate/Q4 grid signal is 4.6006 V RMS. The provisional ECC99 Q4 quasi-static calculation gives 4.3191 V RMS output and H2–H10 THD 0.04424%.

Q2 is now the closest to the positive-grid boundary, with approximately 0.619 V peak margin. Q4 has approximately 0.994 V margin. The 1:16 case therefore passes this first-order boundary screen, but the margin is not yet a production tolerance result.

## 4. Cartridge / SUT comparison at 5×

| Cartridge / ratio | Q2 maximum Vgk | ECC99 Q4 maximum Vgk | First-order result |
|---|---:|---:|---|
| 2M Red MM, 5× | Below 0 V with substantial margin | Below 0 V with substantial margin | Passes this boundary screen |
| DL-103, LL1941 1:16, 5× | Below 0 V with substantial margin | Below 0 V with substantial margin | Passes this boundary screen |
| Quintet Red, LL1941 1:16, 5× | −0.619 V | −0.994 V | Passes; Q2 is limiting |
| Quintet Red, LL1941 1:32, 5× | +0.207 V | approximately +4.24 V | Fails; do not use 1:32 as default |

The 1:16 SUT ratio remains the preferred default among the screened LL1941 options. The 1:32 Quintet Red case exceeds both the Q2 and Q4 approximate positive-grid boundaries at the assumed 5× stress level.

## 5. Engineering disposition

Carry LL1941 1:16 as the default MC ratio candidate, subject to complete transformer, frequency-response, noise and nonlinear-overload analysis. Do not carry 1:32 as the default with the current shared MM/RIAA chain.

The ECC99 Q4 candidate removes the previous Q4 headroom failure at the 1:16 stress case in the current Koren calculation. Q2 E88CC now has the smallest grid-current margin and should be the next headroom focus if the approved groove-velocity envelope requires more than the assumed 5× level.

## 6. Limitations

- This is a 1 kHz screen; it does not cover RIAA low-frequency boost, warp/subsonic overload, high-frequency groove velocity or transformer saturation.
- Q1/Q2/Q3 transfers are small-signal calculations; Q4 is a quasi-static Koren calculation.
- The ECC99 low-current operating region has not been validated against JJ curves.
- Koren triode models do not model grid current, grid conduction or clipping recovery.
- Tube variation, resistor tolerance, cartridge output variation, section mismatch, thermal effects and source impedance tolerance are not included.
- The 5× multiplier is an engineering assumption, not an approved performance requirement.

No SPICE simulation, physical measurement or safety review is claimed.
