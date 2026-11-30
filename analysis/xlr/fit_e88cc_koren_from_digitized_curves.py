#!/usr/bin/env python3
"""Fit and independently assess a Koren triode model against digitized JJ E88CC curves.

Input CSV columns:
curve_family,curve_id,vpk_v,vgk_v,ia_ma,split,uncertainty_ma
curve_family is 'plate' or 'transfer'; split is 'train' or 'validation'.
Do not enter values inferred from memory or an uncalibrated screenshot.
This is curve fitting to typical published curves, not production-spread modelling.
"""
import argparse
import csv
from math import exp, isfinite, log1p, sqrt
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

BASE = np.array([35.56, 1.134, 196.7, 278.19, 300.0, 0.0], dtype=float)
LOWER = np.array([20.0, 0.70, 20.0, 50.0, 10.0, -1.0])
UPPER = np.array([60.0, 2.00, 1000.0, 1000.0, 2000.0, 1.0])
NAMES = ("mu", "ex", "kg1", "kp", "kvb", "vct")


def softplus(x):
    return max(x, 0.0) + log1p(exp(-abs(x)))


def ia_ma(vpk, vgk, p):
    mu, ex, kg1, kp, kvb, vct = p
    if vpk <= 0.0:
        return 0.0
    e1 = vpk / kp * softplus(
        kp * (1.0 / mu + (vgk + vct) / sqrt(kvb + vpk * vpk))
    )
    return 2.0 * max(e1, 0.0) ** ex / kg1 * 1000.0


def load_points(path):
    required = {"curve_family", "curve_id", "vpk_v", "vgk_v",
                "ia_ma", "split", "uncertainty_ma"}
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if not required.issubset(reader.fieldnames or []):
            raise ValueError(f"CSV must contain columns: {', '.join(sorted(required))}")
        rows = []
        for n, r in enumerate(reader, 2):
            row = {
                "line": n, "family": r["curve_family"].strip().lower(),
                "curve": r["curve_id"].strip(),
                "vpk": float(r["vpk_v"]), "vgk": float(r["vgk_v"]),
                "ia": float(r["ia_ma"]), "split": r["split"].strip().lower(),
                "sigma": float(r["uncertainty_ma"]),
            }
            if row["family"] not in {"plate", "transfer"}:
                raise ValueError(f"line {n}: family must be plate or transfer")
            if row["split"] not in {"train", "validation"}:
                raise ValueError(f"line {n}: split must be train or validation")
            if not row["curve"]:
                raise ValueError(f"line {n}: curve_id must not be empty")
            if not all(isfinite(row[k]) for k in ("vpk", "vgk", "ia", "sigma")):
                raise ValueError(f"line {n}: numeric fields must be finite")
            if row["vpk"] <= 0 or row["ia"] < 0 or row["sigma"] <= 0:
                raise ValueError(f"line {n}: invalid voltage/current/uncertainty")
            rows.append(row)
    return rows


def validate_splits(train, validation):
    if len(train) < 12 or len(validation) < 4:
        raise ValueError("Require >=12 training points and >=4 independent validation points.")
    train_curves = {r["curve"] for r in train}
    validation_curves = {r["curve"] for r in validation}
    if len(train_curves) < 3:
        raise ValueError("Training set must cover at least three distinct curve IDs.")
    if train_curves & validation_curves:
        overlap = ", ".join(sorted(train_curves & validation_curves))
        raise ValueError(f"Validation curve IDs must be disjoint from training curve IDs; overlap: {overlap}")
    for split_name, split_rows in (("training", train), ("validation", validation)):
        families = {r["family"] for r in split_rows}
        if families != {"plate", "transfer"}:
            raise ValueError(f"{split_name} data must include both plate and transfer curves.")


def metrics(rows, p, label):
    if not rows:
        print(f"{label}: no points")
        return
    e = np.array([ia_ma(r["vpk"], r["vgk"], p) - r["ia"] for r in rows])
    print(f"{label}: n={len(rows)}, bias={np.mean(e):+.3f} mA, "
          f"MAE={np.mean(np.abs(e)):.3f} mA, RMSE={np.sqrt(np.mean(e**2)):.3f} mA, "
          f"max_abs={np.max(np.abs(e)):.3f} mA")
    for family in ("plate", "transfer"):
        sub = [r for r in rows if r["family"] == family]
        if sub:
            ee = np.array([ia_ma(r["vpk"], r["vgk"], p) - r["ia"] for r in sub])
            print(f"  {family}: n={len(sub)}, bias={np.mean(ee):+.3f} mA, "
                  f"MAE={np.mean(np.abs(ee)):.3f} mA, "
                  f"RMSE={np.sqrt(np.mean(ee**2)):.3f} mA")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv", type=Path)
    ap.add_argument("--out", type=Path, default=Path("e88cc_koren_fit_parameters.csv"))
    args = ap.parse_args()
    rows = load_points(args.csv)
    train = [r for r in rows if r["split"] == "train"]
    validation = [r for r in rows if r["split"] == "validation"]
    try:
        validate_splits(train, validation)
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc

    def objective(p):
        return np.array([
            (ia_ma(r["vpk"], r["vgk"], p) - r["ia"]) / r["sigma"]
            for r in train
        ])

    fit = least_squares(objective, BASE, bounds=(LOWER, UPPER),
                        max_nfev=100000, x_scale="jac")
    print("JJ E88CC Koren fit — typical curves only; not a tube-spread model")
    print(f"optimizer_success={fit.success}; message={fit.message}")
    print("Parameters:")
    for name, value in zip(NAMES, fit.x):
        print(f"  {name}={value:.8g}")
    metrics(train, BASE, "Original model / training")
    metrics(validation, BASE, "Original model / independent validation")
    metrics(train, fit.x, "Fitted model / training")
    metrics(validation, fit.x, "Fitted model / independent validation")
    print("Boundary-hit parameters:",
          ", ".join(NAMES[i] for i, x in enumerate(fit.x)
                    if abs(x-LOWER[i]) < 1e-5 or abs(x-UPPER[i]) < 1e-5) or "none")
    with args.out.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["parameter", "value"])
        w.writerows(zip(NAMES, fit.x))
    print(f"Saved fitted parameter table: {args.out}")
    print("Do not accept the fit solely on training error. Review curve-wise residuals, "
          "digitization uncertainty, boundary hits and independent validation first.")


if __name__ == "__main__":
    main()
