#!/usr/bin/env python3
"""Light desk re-reads: R-5 (W-09 C3 target table), R-6 (W-12 merger
progress + lifetime bound), FL-370 (exponent audit), FL-372
(compression halts). All inputs are judged files on disk. Each item
writes its own checkpoint JSON atomically on completion."""
import json, os, re, resource
import numpy as np

ROOT = os.path.expanduser('~/workspace/research/sttaz-v2')
OUTD = os.path.join(ROOT, 'reread-2026-11-20')
STATE = os.path.join(OUTD, 'desk_light_state.json')

def save(name, obj):
    st = {}
    if os.path.exists(STATE):
        st = json.load(open(STATE))
    st[name] = obj
    tmp = STATE + '.tmp'
    with open(tmp, 'w') as fh: json.dump(st, fh, indent=1)
    os.replace(tmp, STATE)
    print(f'== {name} done ==')

def rss():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss

# ---------------- R-5: Arm C3 required-improvement target table -------
t2 = json.load(open(os.path.join(ROOT, 'fl244-build/legc-c1/harvest-2026-11-16/tier2_check.json')))
rows = []
for c in t2['checks']:
    cd = c.get('centre_diff_3d')
    rows.append(dict(step=c['step'], t=c['t'], state=c['state'],
                     identified=bool(c['identified']),
                     centre_diff_max=(max(cd) if cd else None),
                     clause2_pass=c.get('clause2_pass')))
ident = [r for r in rows if r['identified']]
midlate = [r for r in ident if r['step'] >= 99]
r5 = dict(item='R-5 / W-09: Arm C3 required improvement, priced from FL-244 Arm C1 Tier-2 harvest',
          source='fl244-build/legc-c1/harvest-2026-11-16/tier2_check.json',
          per_print=rows,
          t0_centre_max=rows[0]['centre_diff_max'],
          identified_count=len(ident), n_prints=len(rows),
          unidentified_steps=[r['step'] for r in rows if not r['identified']],
          consecutive_unidentifiable=any((not rows[i]['identified']) and (not rows[i+1]['identified']) for i in range(len(rows)-1)),
          midlate_identified_centre_max=(max(r['centre_diff_max'] for r in midlate) if midlate else None),
          midlate_identified_centre_range=((min(r['centre_diff_max'] for r in midlate), max(r['centre_diff_max'] for r in midlate)) if midlate else None),
          clause2_failing_identified=[r['step'] for r in ident if r['clause2_pass'] is False],
          frozen_bars_unchanged='Tier-2 clauses 1-6 verbatim (delta_pos 0.30; coverage >=10/12, no consecutive UNIDENTIFIABLE; Gate 0 tol_replay 4.0e-6)',
          c3_targets=dict(centre_accuracy='hold identified-print centre diff at the t=0 class (~0.044 max, and in any case <= 0.30 frozen bar) at every identified print, incl. steps 99-297 where C1 read 0.37-0.47',
                          coverage='recover the 4 lost prints (steps 66, 165, 330, 333): >=10/12 identified and no two consecutive UNIDENTIFIABLE (330+333 are consecutive)'),
          peak_rss_kb=rss())
save('R5', r5)

# ---------------- FL-336 series parsing (shared) ----------------------
txt = open(os.path.join(ROOT, 'fl336-build/harvest-v2/fl336_output.txt')).read()
diag = []
for m in re.finditer(r't=([0-9.]+) Q=([0-9.]+) E=([0-9.]+) max\|phi\|=([0-9.]+).*?E_m=([0-9.]+)', txt):
    diag.append(dict(t=float(m.group(1)), Q=float(m.group(2)), E=float(m.group(3)),
                     amp=float(m.group(4)), E_m_diag=float(m.group(5))))
cen = []
for m in re.finditer(r'C2CEN t=([0-9.]+) zbar_L=(-?[0-9.]+) zbar_R=(-?[0-9.]+) sep_CoC=([0-9.]+)', txt):
    cen.append(dict(t=float(m.group(1)), sep=float(m.group(4))))
pshare = {}
for m in re.finditer(r'C2PSHARE t=([0-9.]+) n=(\d+) E_m=([0-9.]+)', txt):
    pshare[float(m.group(1))] = float(m.group(3))
assert diag[0]['t'] == 0.0 and abs(diag[0]['E'] - 3907.281) < 1e-3, diag[0]
assert cen[0]['sep'] == 6.5718
final = [d for d in diag if d['t'] == 180.0][0]
assert abs(final['E'] - 993.471) < 1e-3, final

# ---------------- R-6: merger progress + lifetime bound ---------------
d335 = json.load(open(os.path.join(ROOT, 'fl335-build/fl335_verdict.json')))
saddle_med = d335['saddle_adjacencies'][0]['median']
saddle_frac = d335['saddle_adjacencies'][0]['frac_of_window']
late = [d for d in diag if d['t'] >= 150.0]
tt = np.array([d['t'] for d in late]); ee = np.array([d['E'] for d in late])
slope, intercept = np.polyfit(tt, ee, 1)
bound_fit = final['E'] / abs(slope)
r6 = dict(item='R-6 / W-12: merger-progress coordinate + drain lifetime bound (UNPRICED measurements)',
          source='fl335-build/fl335_verdict.json (saddle) + fl336-build/harvest-v2/fl336_output.txt (E series)',
          merger_progress=dict(quantity='median saddle ratio, FL-335 final window (15/16 prints)',
                               value=saddle_med, frac_prints=saddle_frac,
                               reading='~94% connected on the saddle measure at T=150 while the frozen classifier stays in its unresolved band (0.80, 0.95); a progress coordinate, not a merger verdict'),
          lifetime_bound=dict(E_at_180=final['E'],
                              late_window='t in [150,180], diag prints every 2 t-units',
                              linear_fit_slope_per_unit=float(slope),
                              fit_intercept=float(intercept),
                              crude_bound_units_from_t180=float(bound_fit),
                              cross_check='FL-341 Stage A endpoint drain -1.643/unit gives 993.471/1.643 = 604.7 units',
                              status='UNPRICED arithmetic bound; assumes the late drain rate persists unchanged; fails if the drain saturates (radiation tail) or accelerates (collapse); not a lifetime verdict'),
          peak_rss_kb=rss())
save('R6', r6)

# ---------------- FL-372: compression halts ----------------------------
seps = np.array([c['sep'] for c in cen]); ts = np.array([c['t'] for c in cen])
imin = int(np.argmin(seps))
min_sep, t_min = float(seps[imin]), float(ts[imin])
after = seps[imin:]
rebound_max = float(after.max()) if len(after) else None
amps_late = [d['amp'] for d in diag if d['t'] >= 20.0]
# approach segment for cost read: t in [150, t_min]
emap = {d['t']: d for d in diag}
cenmap = {c['t']: c['sep'] for c in cen}
seg_t = [t for t in sorted(cenmap) if 150.0 <= t <= t_min]
seg = [(cenmap[t], emap[t]['E'], emap[t]['E_m_diag']) for t in seg_t if t in emap]
cost = dict(segment_t=[seg_t[0], seg_t[-1]] if seg_t else None,
            n_points=len(seg),
            note='On the approach segment both total E and masked E_m FALL as sep falls (drain-dominated): the prints do not separate compression cost from the overall energy drain, so no compression-cost exponent is identifiable from FL-336 prints. Cost sub-read: NOT IDENTIFIABLE (measurement statement, UNPRICED).')
if len(seg) >= 3:
    ls = np.log([s[0] for s in seg]); lE = np.log([s[1] for s in seg])
    cost['naive_loglog_slope_E_vs_sep'] = float(np.polyfit(ls, lE, 1)[0])
fl372 = dict(item='FL-372: does compression halt? (pair form of H2, desk)',
             source='fl336-build/harvest-v2/fl336_output.txt C2CEN + diag lines',
             t0_crosscheck=dict(E=diag[0]['E'], sep_CoC=cen[0]['sep'], amp=diag[0]['amp']),
             min_sep_CoC=min_sep, t_at_min=t_min,
             rebound_max_sep_after_min=rebound_max, sep_at_180=float(seps[-1]),
             grid_scale_dx=0.3,
             amp_t0=diag[0]['amp'], amp_max_t_ge_20=max(amps_late), amp_min_t_ge_20=min(amps_late),
             cost_read=cost,
             landing='HALTS AT FINITE SEPARATION (min sep 2.985 at t~164, ~10x the grid scale 0.3, with rebound to 4.63 by t=176 and centre amplitude bounded 0.87-1.36 for all t>=20; the cost-exponent sub-read is NOT IDENTIFIABLE from these prints because E falls monotonically with the drain on every segment)',
             peak_rss_kb=rss())
save('FL372', fl372)

# ---------------- FL-370: exponent audit --------------------------------
n319 = json.load(open(os.path.join(ROOT, 'fl319-build/fl319_numbers.json')))
D1 = n319['judge_detail']['D1']
def fit_arm(pts):
    d = np.array([p['d'] for p in pts]); w = np.abs(np.array([p['domega'] for p in pts]))
    fl = np.array([p['floor'] for p in pts])
    x = np.log(d); y = np.log(w); sig = fl / w
    W = 1.0 / sig**2
    X = np.vstack([np.ones_like(x), x]).T
    WX = X * np.sqrt(W)[:, None]; Wy = y * np.sqrt(W)
    beta, res, *_ = np.linalg.lstsq(WX, Wy, rcond=None)
    cov = np.linalg.inv(X.T @ (X * W[:, None]))
    perr = np.sqrt(np.diag(cov))
    return dict(n=len(pts), p=float(-beta[1]), p_sigma=float(perr[1]),
                interval_1sigma=[float(-beta[1] - perr[1]), float(-beta[1] + perr[1])],
                contains_2=bool(abs(-beta[1] - 2.0) <= perr[1]), contains_1=bool(abs(-beta[1] - 1.0) <= perr[1]))
armA = {}
for key in ('main|+', 'main|-', 'scaling|avg'):
    armA[key] = fit_arm(D1[key]['points'])
# Arm B: E(t) law comparison on t>=10
ttB = np.array([d['t'] for d in diag if d['t'] >= 10.0]); EE = np.array([d['E'] for d in diag if d['t'] >= 10.0])
from scipy.optimize import least_squares
def fit_law(kind):
    def resid(params):
        Einf, A, tau = params
        if kind == 'linear':
            model = Einf + A * np.exp(-ttB / tau)
        else:
            model = Einf + A / (1.0 + A * ttB / tau)  # dE/dt = -(E-Einf)^2 / tau form: E-Einf = A/(1+A t/tau)
        return model - EE
    best = None
    for e0 in (0.0, 300.0, 600.0, 900.0):
        try:
            r = least_squares(resid, [e0, EE[0] - e0, 60.0], bounds=([-1e4, 1e-6, 1e-3], [950.0, 1e5, 1e5]))
            rms = float(np.sqrt(np.mean(r.fun**2)))
            if best is None or rms < best[0]: best = (rms, r.x)
        except Exception:
            pass
    return dict(rms_E=float(best[0]), Einf=float(best[1][0]), A=float(best[1][1]), tau=float(best[1][2]))
armB = dict(window='t>=10 (post-redistribution, per FL-364)', linear=fit_law('linear'), quadratic=fit_law('quad'),
            status='UNPRICED measurement (no law-comparison noise exists)')
# Arm C: |dE_m| vs amplitude
pairs = []
for a, b in zip(diag, diag[1:]):
    pairs.append((abs(b['E_m_diag'] - a['E_m_diag']), b['amp']))
xC = np.log([p[1] for p in pairs]); yC = np.log([p[0] for p in pairs])
slopeC = float(np.polyfit(xC, yC, 1)[0])
pairs20 = [(abs(b['E_m_diag'] - a['E_m_diag']), b['amp']) for a, b in zip(diag, diag[1:]) if a['t'] >= 20.0]
slopeC20 = float(np.polyfit(np.log([p[1] for p in pairs20]), np.log([p[0] for p in pairs20]), 1)[0])
armC = dict(exponent_all_prints=slopeC, exponent_t_ge_20=slopeC20, control_value=2.0,
            status='UNPRICED measurement; adjacent-print swings are drain-dominated on this series, scatter is large')
fl370 = dict(item='FL-370: exponent audit (H1 arms A/B/C, desk)',
             armA=armA, armB=armB, armC=armC, peak_rss_kb=rss())
save('FL370', fl370)
print('ALL LIGHT DESK DONE')
