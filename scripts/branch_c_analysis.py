"""Day 27 Branch B & C analysis: parked vs moving median table, CUSUM start-frame estimator,
and linear regression (residual_px = intercept + slope * speed_ms) per camera.

Usage:
  python scripts/branch_c_analysis.py --seqs data/sequence_01 data/sequence_02 data/sequence_03 data/sequence_04
"""
import argparse
from pathlib import Path
import sys
import numpy as np
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fusion_checks_l2 as fc


def cusum_start_frame(frames, meds, mu0=2.5, slack=2.5, h=15.0):
    """One-sided upper CUSUM on per-frame median residual (px). Returns estimated fault start frame or None."""
    s_pos = 0.0
    last_zero = frames[0] if frames else 0
    for f, val in zip(frames, meds):
        s_pos = max(0.0, s_pos + (val - mu0 - slack))
        if s_pos == 0.0:
            last_zero = f
        if s_pos > h:
            return last_zero + 1
    return None


def analyze_sequence(seq_dir, th):
    ctx = fc.load_context(seq_dir, th)
    results = []
    for cam in sorted(ctx["calib"]["intrinsic"]):
        rows = [r for r in ctx["residuals"] if r["cam"] == cam]
        st = [r["px"] for r in rows if not r["moving"]]
        mv = [r["px"] for r in rows if r["moving"]]
        st_med = float(np.median(st)) if st else float("nan")
        mv_med = float(np.median(mv)) if mv else float("nan")

        per_f = {}
        for r in rows:
            per_f.setdefault(r["frame"], []).append(r["px"])
        frames = sorted(per_f)
        meds = [float(np.median(per_f[f])) for f in frames]
        c_start = cusum_start_frame(frames, meds)

        xs = np.array([ctx["speeds"][r["track_id"]] for r in rows], dtype=float)
        ys = np.array([r["px"] for r in rows], dtype=float)
        if len(xs) >= 2 and np.std(xs) > 0:
            slope, intercept = np.polyfit(xs, ys, 1)
            r_corr = float(np.corrcoef(xs, ys)[0, 1]) if np.std(ys) > 0 else 0.0
        else:
            slope, intercept, r_corr = 0.0, 0.0, 0.0

        results.append({
            "seq": ctx["seq"], "cam": cam,
            "static_med_px": st_med, "moving_med_px": mv_med, "diff_px": mv_med - st_med,
            "cusum_start": c_start, "intercept_px": float(intercept),
            "slope_px_per_ms": float(slope), "r": r_corr,
        })
    return results


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seqs", nargs="+", required=True)
    ap.add_argument("--thresholds", default="ket-qua/thresholds.yaml")
    args = ap.parse_args()
    th = {**fc.DEFAULTS, **(yaml.safe_load(Path(args.thresholds).read_text(encoding="utf-8")) or {})}
    print(f"{'seq':12s} {'cam':6s} {'st_px':>6s} {'mv_px':>6s} {'mv-st':>6s} {'CUSUM':>6s} {'int_px':>7s} {'slope':>7s} {'r':>6s}")
    for seq in args.seqs:
        for row in analyze_sequence(seq, th):
            c_str = str(row["cusum_start"]) if row["cusum_start"] is not None else "-"
            print(f"{row['seq']:12s} {row['cam']:6s} {row['static_med_px']:6.1f} {row['moving_med_px']:6.1f} "
                  f"{row['diff_px']:+6.1f} {c_str:>6s} {row['intercept_px']:7.2f} {row['slope_px_per_ms']:+7.2f} {row['r']:+6.2f}")


if __name__ == "__main__":
    main()
