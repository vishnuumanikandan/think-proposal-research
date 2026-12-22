"""Check the false-alarm formula for a gated ("watch window") seizure warning.

Rule: a gate opening starts a window of length W. EEG alarms count at a
sensitive threshold inside windows and only at a strict threshold outside.
    p  = 1 - exp(-lam*W)               share of time covered (windows restart)
    FA = R_strict + (R_sens - R_strict)*q      q = p if gate and EEG independent
    Se = S_strict + g*(S_sens - S_strict)      g = P(window open at the alarm)
Rates are per day; W is in days. Inputs are illustrative, not measured.
Needs numpy only. Run: python3 gated_false_alarms.py
"""
from math import erf, exp, sqrt

import numpy as np

SEED = 20261222
DAYS = 100_000
H = 1 / 24  # one hour, in days
rng = np.random.default_rng(SEED)


def poisson_times(rate, days=DAYS):
    return np.sort(rng.uniform(0, days, rng.poisson(rate * days)))


def is_open(starts, t, W):
    """True where some start lies in (t - W, t]. This is the restarting window."""
    i = np.searchsorted(starts, t, side="right") - 1
    return (i >= 0) & (t - starts[np.maximum(i, 0)] < W)


def drop_starts_inside_window(starts, W, dead=0.0):
    """Non-restarting gate: ignore openings during a window (plus dead time)."""
    keep, free_at = [], -1.0
    for s in starts:
        if s >= free_at:
            keep.append(s)
            free_at = s + W + dead
    return np.array(keep)


def false_alarms(starts, eeg, Rs, Rt, W, days=DAYS):
    """Rate for nested thresholds: a share Rt/Rs of EEG alarms is also strict."""
    strict = rng.random(eeg.size) < Rt / Rs
    return np.sum(strict | is_open(starts, eeg, W)) / days


def line(name, formula, sim):
    print(f"{name:<58}{formula:>9.3f}{sim:>9.3f}")


def coverage_and_false_alarms():
    print(f"\n1. INDEPENDENT GATE AND EEG ({DAYS:,} days per row)")
    print(f"{'':<58}{'formula':>9}{'simul.':>9}")
    W, Rs = 1.5 * H, 3.6
    for lam in (1, 2, 5):
        gate = poisson_times(lam)
        probe = rng.uniform(0, DAYS, 1_000_000)
        p = 1 - exp(-lam * W)
        line(f"open share, lam={lam}, restarting", p, is_open(gate, probe, W).mean())
        fixed = drop_starts_inside_window(gate, W)
        pn = lam * W / (1 + lam * W)
        line(f"open share, lam={lam}, non-restarting", pn, is_open(fixed, probe, W).mean())
        for Rt in (0.0, 0.5, 1.0):
            sim = false_alarms(gate, poisson_times(Rs), Rs, Rt, W)
            line(f"FA/day, lam={lam}, Rs={Rs}, Rt={Rt}", Rt + (Rs - Rt) * p, sim)

    lam, dead = 5, 3 * H
    gate = drop_starts_inside_window(poisson_times(lam), W, dead)
    line("open share, lam=5, 3 h dead time after each window",
         lam * W / (1 + lam * (W + dead)), is_open(gate, probe, W).mean())

    # Windows of random length: only the mean length matters (restarting gate).
    lam, mean_len = 2, 8.5 * H
    s = poisson_times(lam)
    ends = np.maximum.accumulate(s + rng.exponential(mean_len, s.size))
    i = np.searchsorted(s, probe, side="right") - 1
    line("open share, lam=2, random length, mean 8.5 h",
         1 - exp(-lam * mean_len), np.mean((i >= 0) & (probe < ends[np.maximum(i, 0)])))

    # Real pre-seizure openings add coverage: 0.5 seizures/day, 78.7% scented.
    s = np.sort(np.concatenate([poisson_times(2), poisson_times(0.5 * 0.787)]))
    line("open share, lam=2 plus true windows at 0.39/day",
         1 - exp(-(2 + 0.5 * 0.787) * W), is_open(s, probe, W).mean())

    # EEG dead time: after a combined alarm, ignore further alarms for D.
    lam, Rt, D = 2, 0.5, 1.0 * H
    gate, eeg = poisson_times(lam), poisson_times(Rs)
    strict = rng.random(eeg.size) < Rt / Rs
    alarms = eeg[strict | is_open(gate, eeg, W)]
    fa = Rt + (Rs - Rt) * (1 - exp(-lam * W))
    line("FA/day, lam=2, Rt=0.5, no dead time (compare next row)", fa, alarms.size / DAYS)
    line("FA/day, same, 1 h EEG dead time: approx FA/(1+FA*D)",
         fa / (1 + fa * D), drop_starts_inside_window(alarms, D).size / DAYS)


def correlated():
    print("\n2. CORRELATED FALSE ALARMS (lam=2, Rs=3.6, Rt=0.5, W=1.5 h)")
    print("   'formula' = value if independence is wrongly assumed")
    lam, Rs, Rt, W = 2, 3.6, 0.5, 1.5 * H
    p = 1 - exp(-lam * W)
    naive = Rt + (Rs - Rt) * p

    # a) A shared state (stress, exercise, sleep loss...) covers 15% of the time
    #    in bouts averaging 3 h and multiplies both rates by k; means are kept.
    for k in (1, 3, 10):
        n = int(DAYS / (20 * H) * 1.05)
        dur = np.empty(2 * n)
        dur[0::2] = rng.exponential(17 * H, n)
        dur[1::2] = rng.exponential(3 * H, n)
        edges = np.cumsum(dur)  # an odd index means "inside a bout"
        scale = 1 / (0.85 + 0.15 * k)

        def modulated(rate):
            t = poisson_times(rate * scale * k)
            bout = np.searchsorted(edges, t) % 2 == 1
            return t[bout | (rng.random(t.size) < 1 / k)]

        gate, eeg = modulated(lam), modulated(Rs)
        q = is_open(gate, eeg, W).mean()
        line(f"FA/day, shared state x{k}: q={q:.3f} vs p={p:.3f}", naive,
             false_alarms(gate, eeg, Rs, Rt, W))

    # b) Shared triggers: a share kappa of gate openings also sets off an EEG
    #    false alarm within the window. The mean EEG rate stays at Rs.
    for kappa in (0.1, 0.25, 0.5, 1.0):
        gate = poisson_times(lam)
        hit = gate[rng.random(gate.size) < kappa]
        eeg = np.concatenate([poisson_times(Rs - kappa * lam),
                              hit + rng.uniform(0, W, hit.size)])
        q = p + (kappa * lam / Rs) * (1 - p)
        sim = false_alarms(gate, eeg, Rs, Rt, W)
        line(f"FA/day, kappa={kappa}: corrected formula {Rt + (Rs - Rt) * q:.3f}", naive, sim)


def sensitivity():
    print("\n3. SENSITIVITY (scent before 78.7% of seizures, mean lead 68.2 min)")
    lam, W, Ss, St = 2, 1.5 * H, 0.90, 0.40
    n = 400_000
    sz = np.arange(1, n + 1) * 10.0  # well separated seizures
    p = 1 - exp(-lam * W)
    false_gate = poisson_times(lam, sz[-1])
    scent = rng.random(n) < 0.787
    u = rng.random(n)
    eeg_t = sz - rng.uniform(5, 30, n) / 60 * H  # alarm 5-30 min ahead
    cases = [("scent keeps window open until the seizure", None),
             ("one trigger, lead exactly 68.2 min", 0),
             ("one trigger, lead SD 34 min", 4),
             ("one trigger, lead SD 68 min", 1)]
    for name, shape in cases:
        if shape is None:
            covered = scent
        else:
            lead = np.full(n, 68.2) if shape == 0 else rng.gamma(shape, 68.2 / shape, n)
            start = sz - lead / 60 * H
            covered = scent & (start <= eeg_t) & (eeg_t - start < W)
        g = 1 - (1 - covered.mean()) * (1 - p)
        opened = covered | is_open(false_gate, eeg_t, W)
        line(f"Se, {name} (g={g:.2f})", St + g * (Ss - St),
             np.mean((u < St) | ((u < Ss) & opened)))


def phi(z):
    return 0.5 * (1 + erf(z / sqrt(2)))


def z_of(prob):
    lo, hi = -9.0, 9.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if phi(mid) < prob else (lo, mid)
    return lo


def design_tables():
    W = 1.5 * H
    print("\n4. HIGHEST STRICT RATE (per day) THAT KEEPS FA < 1 PER DAY")
    print("   lam   p      Rs=3.6  Rs=2.4  Rs=1.2")
    for lam in (0, 1, 2, 5):
        p = 1 - exp(-lam * W)
        caps = [max(0.0, (1 - Rs * p) / (1 - p)) for Rs in (3.6, 2.4, 1.2)]
        print(f"   {lam:<4}{p:6.3f}" + "".join(f"{c:8.2f}" for c in caps))

    print("\n5. STRICT SENSITIVITY NEEDED FOR 80% OVERALL (scent coverage 78.7%)")
    print("   lam   g      Ss=0.80  0.85    0.90    0.95    1.00")
    for lam in (0, 1, 2, 5):
        g = 1 - (1 - 0.787) * exp(-lam * W)
        need = [max(0.0, (0.8 - g * s) / (1 - g)) for s in (0.8, 0.85, 0.9, 0.95, 1.0)]
        print(f"   {lam:<4}{g:6.3f}" + "".join(f"{x:8.2f}" for x in need))

    print("\n6. SENSITIVITY AT FA = 1 PER DAY FOR AN EEG MODEL WITH A GIVEN AUC")
    print("   Assumes one EEG decision per hour and an equal-variance normal ROC.")
    print("   'fixed' keeps Rs = 3.6/day (0.15/h); 'best' picks Rs freely.")
    print("   AUC    alone   | fixed: lam=1    2     5  | best: lam=1    2     5")
    for auc in (0.70, 0.75, 0.80, 0.85, 0.90, 0.95):
        d = sqrt(2) * z_of(auc)
        fixed = [combined(d, lam, W, 3.6) for lam in (1, 2, 5)]
        best = [combined(d, lam, W) for lam in (1, 2, 5)]
        print(f"   {auc:.2f}{se_at(d, 1.0):8.2f}      "
              + "".join(f"{x:6.2f}" for x in fixed) + "       "
              + "".join(f"{x:6.2f}" for x in best))
    print("   AUC needed for 80%:")
    funcs = [("EEG alone", lambda d: se_at(d, 1.0))]
    funcs += [(f"gated, lam={lam}, Rs=3.6", lambda d, lam=lam: combined(d, lam, W, 3.6))
              for lam in (1, 2, 5)]
    funcs += [(f"gated, lam={lam}, best Rs", lambda d, lam=lam: combined(d, lam, W))
              for lam in (1, 2, 5)]
    for name, f in funcs:
        lo, hi = 0.0, 6.0
        for _ in range(30):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(mid) < 0.8 else (lo, mid)
        print(f"     {name:<24}{phi(lo / sqrt(2)):.3f}")


def se_at(d, rate_per_day):
    """Sensitivity on a normal ROC with separation d, 24 decisions per day."""
    return phi(d + z_of(min(max(rate_per_day / 24, 1e-12), 1 - 1e-12)))


def combined(d, lam, W, Rs=None, coverage=0.787):
    """Overall sensitivity with the strict rate chosen so that FA = 1 per day."""
    p = 1 - exp(-lam * W)
    g = 1 - (1 - coverage) * (1 - p)
    if Rs is not None:
        Rt = max(0.0, (1 - Rs * p) / (1 - p))
        return se_at(d, Rt) + g * (se_at(d, Rs) - se_at(d, Rt))
    pairs = [(Rt, (1 - Rt * (1 - p)) / p) for Rt in np.linspace(0, 1, 201)]
    return max(se_at(d, Rt) + g * (se_at(d, R) - se_at(d, Rt)) for Rt, R in pairs if R <= 24)


if __name__ == "__main__":
    coverage_and_false_alarms()
    correlated()
    sensitivity()
    design_tables()
