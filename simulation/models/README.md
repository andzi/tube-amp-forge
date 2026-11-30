# Curated JJ triode Koren models

This folder contains a curated subset of the public `Koren_Tubes_25.cir` model library:
- `JJ-ECC83S`
- `JJ-E88CC`
- `JJ-ECC99`
- the generic `TRIODE` subcircuit required by those models.

**Provenance:** https://github.com/smalcolmbrown/Koren_Tubes  
Source file: `Koren_Tubes_25.cir`  
Source file blob SHA: `75f17b3a77f0b7cf6efec28ce12f81a0aa60402b`  
License: CC0 1.0 Universal, copied to `LICENSE_CC0.txt`.

The model library is a third-party Koren-equation fit using JJ datasheet information. It is not supplied or endorsed by JJ Electronic. The exact model parameters are copied unchanged from the source file. Do not treat the models as validated merely because their names include the JJ tube type.

Run `analysis/models/validate_jj_koren_models.py` to compare predicted current, transconductance, plate resistance and amplification factor at published typical operating points. The initial check shows:
- ECC83S: close agreement at the cited typical point.
- ECC99: close agreement at the cited typical point.
- E88CC: at the JJ typical point (90 V, -1.3 V), the model predicts 13.226 mA / 11.443 mS / 3.067 kΩ / μ=35.097 versus JJ typical 15 mA / 12.5 mS / 2.6 kΩ / μ=33. Errors are -11.83% current, -8.46% gm, +17.97% rp and +6.36% μ. See docs/G2_E88CC_KOREN_TYPICAL_POINT_MISMATCH_REV0_1.md.

The script is an analytical evaluation of the Koren equation, not an LTspice simulation. It does not validate capacitances, noise, microphonics, heater-cathode transients, aging, tube-to-tube variation or production spread. The models must be compared with the relevant JJ datasheet curves over the actual operating region before any circuit is frozen.
