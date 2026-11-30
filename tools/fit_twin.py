"""Bench data -> the motor-twin parameters Dropbear's simulator uses, and how far they are from the datasheet.

    python tools/fit_twin.py data/example_x8-120_synthetic.csv --motor X8-120
    python tools/fit_twin.py my_run.csv --motor X10-200 --json out.json

Input CSV columns (one row per sample, any rate): t_s, speed_rpm (output), torque_Nm (output, measured: torque
sensor or current x Kt), current_A (optional), temp_C (optional), phase ("envelope" | "friction" | "step"),
cmd (optional: the commanded value, for "step" rows).

Fits, as the simulator models a motor (dropbear-wbc source/dropbear_wbc/robots/hw_motor_specs.py):
  envelope   peak torque, and the straight line through the rated point that falls to zero at the no-load speed
             (fit to the upper edge of the torque-speed cloud in the "envelope" rows)
  friction   Coulomb + viscous: torque needed to turn the unloaded output at constant speed ("friction" rows)
  delay      command-to-motion delay from a step ("step" rows: first sample after the step where speed moves)
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

import numpy as np

DATASHEET = {  # rated N m, peak N m, rated rpm, no-load rpm (48 V, MyActuator V4)
    "X8-120": (43.0, 120.0, 127.0, 158.0), "X10-200": (60.0, 170.0, 74.0, 80.0), "X6-60": (20.0, 60.0, 153.0, 176.0),
    "X8 Pro": (10.0, 25.0, 110.0, 160.0)}


def load(path: Path) -> dict[str, np.ndarray]:
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    cols = {k: np.array([float(r[k]) if r.get(k) not in (None, "") else np.nan for r in rows]) for k in rows[0]
            if k != "phase"}
    cols["phase"] = np.array([r.get("phase", "") for r in rows])
    return cols


def fit_envelope(w: np.ndarray, tau: np.ndarray) -> dict:
    """Upper edge of |torque| vs |speed|: peak = high quantile at low speed; the falling line by a robust fit of the
    per-bin maxima above the knee."""
    w, tau = np.abs(w), np.abs(tau)
    bins = np.linspace(0, w.max(), 25)
    idx = np.digitize(w, bins)
    edge = np.array([(w[idx == i].mean(), np.percentile(tau[idx == i], 98)) for i in range(1, len(bins))
                     if (idx == i).sum() >= 5])
    peak = float(np.percentile(edge[: max(3, len(edge) // 4), 1], 75))
    fall = edge[edge[:, 1] < 0.9 * peak]
    if len(fall) >= 3:
        k, b = np.polyfit(fall[:, 0], fall[:, 1], 1)
        no_load = float(-b / k) if k < 0 else float("nan")
    else:
        k, b, no_load = float("nan"), float("nan"), float("nan")
    return {"peak_Nm": peak, "slope_Nm_per_rpm": float(k), "no_load_rpm": no_load, "edge": edge.round(2).tolist()}


def fit_friction(w: np.ndarray, tau: np.ndarray) -> dict:
    s = np.sign(w)
    A = np.stack([s, w], 1)
    (c, v), *_ = np.linalg.lstsq(A, tau, rcond=None)
    return {"coulomb_Nm": float(c), "viscous_Nm_per_rpm": float(v)}


def fit_delay(t: np.ndarray, cmd: np.ndarray, w: np.ndarray) -> dict:
    jump = np.flatnonzero(np.abs(np.diff(cmd)) > 1e-6)
    if not len(jump):
        return {"delay_ms": None}
    i0 = jump[0] + 1
    base = np.abs(w[:i0]).max() if i0 else 0.0
    moved = np.flatnonzero(np.abs(w[i0:]) > base + 0.5)
    return {"delay_ms": float((t[i0 + moved[0]] - t[i0]) * 1000.0) if len(moved) else None}


def main() -> int:
    ap = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    ap.add_argument("csv")
    ap.add_argument("--motor", required=True, choices=sorted(DATASHEET))
    ap.add_argument("--json")
    a = ap.parse_args()
    d = load(Path(a.csv))
    rated, peak, w_r, w0 = DATASHEET[a.motor]
    out = {"motor": a.motor, "source": a.csv}
    e = d["phase"] == "envelope"
    if e.any():
        out["envelope"] = fit_envelope(d["speed_rpm"][e], d["torque_Nm"][e])
    f = d["phase"] == "friction"
    if f.any():
        out["friction"] = fit_friction(d["speed_rpm"][f], d["torque_Nm"][f])
    s = d["phase"] == "step"
    if s.any() and "cmd" in d:
        out["step"] = fit_delay(d["t_s"][s], d["cmd"][s], d["speed_rpm"][s])
    print(f"{a.motor}: datasheet peak {peak:.0f} N m, no-load {w0:.0f} rpm, line through {rated:.0f} N m @ {w_r:.0f} rpm")
    if "envelope" in out:
        en = out["envelope"]
        print(f"  measured peak {en['peak_Nm']:.1f} N m ({en['peak_Nm'] / peak:.0%} of datasheet), "
              f"no-load {en['no_load_rpm']:.0f} rpm ({en['no_load_rpm'] / w0:.0%})")
    if "friction" in out:
        print(f"  friction: Coulomb {out['friction']['coulomb_Nm']:.2f} N m, viscous {out['friction']['viscous_Nm_per_rpm']:.4f} N m/rpm")
    if "step" in out:
        print(f"  command delay: {out['step']['delay_ms']:.1f} ms (first sample 0.5 rpm above rest)")
    if a.json:
        Path(a.json).write_text(json.dumps(out, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
