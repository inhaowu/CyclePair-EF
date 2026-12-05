#!/usr/bin/env python3
"""Reproduce reported LVEF evaluation metrics from CyclePair-EF test predictions."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
import numpy as np


def load_predictions(path: Path) -> tuple[np.ndarray, np.ndarray]:
    y_true, y_pred = [], []
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            y_true.append(float(row["EF"]))
            y_pred.append(float(row["PredEF"]))
    return np.asarray(y_true, dtype=np.float64), np.asarray(y_pred, dtype=np.float64)


def compute_metrics(y_true: np.ndarray, y_pred: np.ndarray) -> dict[str, float]:
    err = y_pred - y_true
    abs_err = np.abs(err)
    mae = float(np.mean(abs_err))
    rmse = float(np.sqrt(np.mean(err ** 2)))
    mape = float(np.mean(abs_err / np.abs(y_true)) * 100.0)
    ss_res = float(np.sum(err ** 2))
    ss_tot = float(np.sum((y_true - np.mean(y_true)) ** 2))
    r2 = 1.0 - ss_res / ss_tot
    return {"n": len(y_true), "mae": mae, "rmse": rmse, "mape": mape, "r2": r2}


def print_stratified(y_true: np.ndarray, y_base: np.ndarray, y_full: np.ndarray) -> None:
    strata = [
        ("Reduced (< 40%)", y_true < 40.0),
        ("Mildly reduced (40-50%)", (y_true >= 40.0) & (y_true < 50.0)),
        ("Abnormal (< 50%)", y_true < 50.0),
        ("Preserved (>= 50%)", y_true >= 50.0),
        ("Overall", np.ones_like(y_true, dtype=bool)),
    ]
    print("\n=== EchoNet-Dynamic Stratified LVEF MAE (Table 5) ===")
    print(f"{'LVEF Range':<26s} {'n':>5s} {'w/o VPPR':>10s} {'CyclePair-EF':>14s} {'Delta':>8s}")
    print("-" * 67)
    for label, mask in strata:
        m_base = float(np.mean(np.abs(y_base[mask] - y_true[mask])))
        m_full = float(np.mean(np.abs(y_full[mask] - y_true[mask])))
        delta = m_base - m_full
        print(f"{label:<26s} {int(mask.sum()):>5d} {m_base:>10.2f} {m_full:>14.2f} {delta:>+8.2f}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pred-dir", type=Path, default=Path(__file__).resolve().parent / "predictions")
    args = parser.parse_args()

    runs = [
        ("EchoNet-Dynamic (CyclePair-EF)", args.pred_dir / "echonet_dynamic_cyclepair_ef.csv"),
        ("EchoNet-Dynamic (w/o VPPR)", args.pred_dir / "echonet_dynamic_wo_vppr.csv"),
        ("EchoNet-Pediatric (CyclePair-EF)", args.pred_dir / "echonet_pediatric_cyclepair_ef.csv"),
    ]
    print("=== Overall LVEF Estimation Metrics ===")
    print(f"{'Cohort / Model':<36s} {'n':>5s} {'MAE':>7s} {'RMSE':>7s} {'MAPE(%)':>9s} {'R2':>7s}")
    print("-" * 75)
    loaded = {}
    for title, path in runs:
        yt, yp = load_predictions(path)
        loaded[path.name] = (yt, yp)
        m = compute_metrics(yt, yp)
        print(f"{title:<36s} {m['n']:>5d} {m['mae']:>7.2f} {m['rmse']:>7.2f} {m['mape']:>9.2f} {m['r2']:>7.2f}")

    yt_full, yp_full = loaded["echonet_dynamic_cyclepair_ef.csv"]
    yt_base, yp_base = loaded["echonet_dynamic_wo_vppr.csv"]
    assert np.allclose(yt_full, yt_base), "Ground-truth alignment mismatch"
    print_stratified(yt_full, yp_base, yp_full)


if __name__ == "__main__":
    main()
