#!/usr/bin/env python3
"""Bootstrap CIs, tests, effect sizes for long-format CSV. See 02_playbooks/PB_STATS_CI.md."""
import argparse, numpy as np, pandas as pd
from scipy import stats
def boot_ci(x, fn=np.mean, B=10000, seed=0):
    x = np.asarray(x, float); rng = np.random.default_rng(seed)
    if len(x) < 2: return (np.nan, np.nan)
    idx = rng.integers(0, len(x), (B, len(x))); v = fn(x[idx], axis=1); return tuple(np.percentile(v, [2.5, 97.5]))
def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z*z/n; c = (p + z*z/(2*n)) / d; h = z*np.sqrt(p*(1-p)/n + z*z/(4*n*n)) / d; return c-h, c+h
def cliffs(a, b):
    a, b = np.asarray(a), np.asarray(b); return float((np.sign(a[:, None] - b[None, :])).mean())
ap = argparse.ArgumentParser(); ap.add_argument("--csv", required=True); ap.add_argument("--metric", required=True)
ap.add_argument("--group", default="variant"); ap.add_argument("--control"); ap.add_argument("--seed-col"); ap.add_argument("--proportion", action="store_true"); ap.add_argument("--out")
a = ap.parse_args(); df = pd.read_csv(a.csv); df = df[df["metric"] == a.metric] if "metric" in df.columns else df
val = "value" if "value" in df.columns else a.metric
rows, pvals = [], []
ctrl = df[df[a.group] == a.control][val].values if a.control else None
for g, sub in df.groupby(a.group):
    x = sub[val].values; n = len(x)
    if a.proportion: k = int(np.sum(x)); lo, hi = wilson(k, n); mean = k/n
    else: mean = x.mean(); lo, hi = boot_ci(x)
    med, iqr = np.median(x), np.subtract(*np.percentile(x, [75, 25]))
    nseed = sub[a.seed_col].nunique() if a.seed_col and a.seed_col in sub else n
    p = d = np.nan
    if ctrl is not None and g != a.control and len(ctrl) > 1 and n > 1:
        p = stats.ttest_ind(x, ctrl, equal_var=False).pvalue if (n >= 10 and len(ctrl) >= 10) else stats.mannwhitneyu(x, ctrl).pvalue
        d = cliffs(x, ctrl)
    rows.append([g, nseed, n, mean, lo, hi, med, iqr, p, d]); pvals.append(p)
# Holm correction
ps = np.array([p for p in pvals if not np.isnan(p)]); order = np.argsort(ps); adj = np.empty_like(ps); m = len(ps)
run = 0.0
for r, i in enumerate(order):
    run = max(run, min(1.0, ps[i] * (m - r))); adj[i] = run   # Holm step-down with the monotonicity step
it = iter(adj)
for r in rows: r[8] = next(it) if not np.isnan(r[8]) else np.nan
hdr = f"| {a.group} | n_seeds | n_obs | mean | 95% CI | median | IQR | p (Holm) vs {a.control} | Cliff's δ |\n|---|---|---|---|---|---|---|---|---|\n"
body = "".join(f"| {g} | {ns} | {n} | {m:.4g} | [{lo:.4g}, {hi:.4g}] | {md:.4g} | {iq:.4g} | {'' if np.isnan(p) else f'{p:.3g}'} | {'' if np.isnan(d) else f'{d:.2f}'} |\n" for g, ns, n, m, lo, hi, md, iq, p, d in rows)
out = f"### {a.metric} ({a.csv})\n\n" + hdr + body
print(out)
if a.out: open(a.out, "w").write(out); print("written", a.out)
