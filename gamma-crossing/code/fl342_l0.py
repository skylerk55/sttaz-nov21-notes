#!/usr/bin/env python3
"""
FL-342 Stage L0 ONLY — provenance / bias closure (design s.3.3).

Scope fence: this script does NOT run any FL-342 variant (V1-V4),
does NOT run L1-L3, does NOT price bars, and does NOT judge.
It applies FL-316's frozen linear estimator (imported read-only,
unmodified, from fl316-build/fl316_metric.py: fit_gamma, window
[15, 25]) to:
  (a) FL-316's real archived profiles (fl316-build/profiles_exc.npz)
      — must reproduce gamma_exc = 1.04957117 at print precision
      (FL-316's read stage printed gamma with %.8f);
  (b) the exact synthetic curve B = (1 - 2*M0*x)^-1,
      A = 1 - 2*M0*x on the same radial grid / window, with the
      design-frozen M0 = 0.441225 — c_B must be within 2e-3 of the
      series prediction 0.92598 (design s.1) and gamma within
      2e-3 of the 1.04957117 class value (design s.3.3 L0).

Checkpoint: ckpt/l0.json (atomic tmp+rename).
Run single-threaded with the programme venv python.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FL316 = os.path.join(ROOT, 'fl316-build')
PROFILES = os.path.join(FL316, 'profiles_exc.npz')
READ_JSON = os.path.join(FL316, 'ckpt', 'read.json')
CKPT = os.path.join(HERE, 'ckpt')

M0 = 0.441225            # design s.3.3, frozen
SERIES_CB = 0.92598      # design s.1 series prediction through x^3
TARGET_GAMMA = 1.04957117  # FL-316 filed gamma_exc, print precision
TOL = 2e-3               # design s.3.3 L0 tolerance


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def main():
    sys.path.insert(0, FL316)
    import numpy as np
    import fl316_metric as m316  # read-only import; never modified

    profiles_sha = sha256(PROFILES)
    d = np.load(PROFILES)
    r, A, B = d['r'], d['A_exc'], d['B_exc']
    nu_inf_arch = float(d['nu_inf'][0])

    # (a) real archived profiles, FL-316's frozen linear fit, W0=[15,25]
    real = m316.fit_gamma(r, A, B, m316.MAIN_WINDOW)
    real_print = f"{real['gamma']:.8f}"
    real_pass = (real_print == f"{TARGET_GAMMA:.8f}")

    # cross-check against FL-316's own filed read record
    filed = json.load(open(READ_JSON))
    filed_gamma = float(filed['gamma_exc'])
    filed_cb = float(filed['c_B'])
    filed_mexc = float(filed['M_exc'])

    # (b) exact synthetic curve on the same grid
    with np.errstate(divide='ignore', invalid='ignore'):
        x = np.where(r > 1e-12, 1.0 / np.maximum(r, 1e-12), 0.0)
    A_syn = np.where(r > 1e-12, 1.0 - 2.0 * M0 * x, 1.0)
    B_syn = np.where(r > 1e-12, 1.0 / (1.0 - 2.0 * M0 * x), 1.0)
    syn = m316.fit_gamma(r, A_syn, B_syn, m316.MAIN_WINDOW)
    syn_cb_pass = bool(abs(syn['c_B'] - SERIES_CB) <= TOL)
    syn_gamma_pass = bool(abs(syn['gamma'] - TARGET_GAMMA) <= TOL)

    passed = bool(real_pass and syn_cb_pass and syn_gamma_pass)
    out = dict(
        stage='L0', item='FL-342', passed=passed,
        profiles_path='fl316-build/profiles_exc.npz',
        profiles_sha256=profiles_sha,
        nu_inf_archived=nu_inf_arch,
        estimator=('FL-316 fit_gamma imported unmodified from '
                   'fl316-build/fl316_metric.py; window [15, 25]; '
                   'C-FIT-1 least squares in x = 1/r'),
        real=dict(gamma=float(real['gamma']), gamma_print=real_print,
                  target_print=f"{TARGET_GAMMA:.8f}",
                  c_B=float(real['c_B']), M_exc=float(real['M_exc']),
                  rms_A=float(real['rms_A']), rms_B=float(real['rms_B']),
                  n=int(real['n']),
                  filed_gamma_exc=filed_gamma, filed_c_B=filed_cb,
                  filed_M_exc=filed_mexc,
                  abs_diff_vs_filed=float(abs(real['gamma'] - filed_gamma)),
                  passed=bool(real_pass)),
        synthetic=dict(M0=M0, c_B=float(syn['c_B']),
                       series_prediction=SERIES_CB,
                       abs_diff_c_B=float(abs(syn['c_B'] - SERIES_CB)),
                       c_B_pass=syn_cb_pass,
                       gamma=float(syn['gamma']),
                       abs_diff_gamma_vs_target=float(
                           abs(syn['gamma'] - TARGET_GAMMA)),
                       gamma_pass=syn_gamma_pass,
                       M_exc=float(syn['M_exc']), n=int(syn['n'])),
        criterion=('Design s.3.3 L0: real profiles reproduce '
                   '1.04957117 at print precision; synthetic exact '
                   'curve c_B within 2e-3 of 0.92598 and gamma '
                   'within 2e-3 of the 1.04957117-class value.'),
        scope=('L0 only. No V1-V4 real read, no L1-L3, no bars '
               'pricing, no verdict.'))
    os.makedirs(CKPT, exist_ok=True)
    tmp = os.path.join(CKPT, 'l0.json.tmp')
    with open(tmp, 'w') as fh:
        json.dump(out, fh, indent=2, default=float)
    os.replace(tmp, os.path.join(CKPT, 'l0.json'))
    print(f"L0 real: gamma = {real['gamma']:.10f} (print {real_print}) "
          f"vs target {TARGET_GAMMA:.8f}; c_B = {real['c_B']:.8f}; "
          f"M_exc = {real['M_exc']:.8f}; n = {real['n']} -> "
          f"{'PASS' if real_pass else 'FAIL'}")
    print(f"L0 real vs FL-316 filed read.json: |dgamma| = "
          f"{abs(real['gamma'] - filed_gamma):.3e}")
    print(f"L0 synthetic: c_B = {syn['c_B']:.8f} vs series "
          f"{SERIES_CB} (|diff| = {abs(syn['c_B'] - SERIES_CB):.3e}, "
          f"tol {TOL}) -> {'PASS' if syn_cb_pass else 'FAIL'}; "
          f"gamma_syn = {syn['gamma']:.8f} vs {TARGET_GAMMA} "
          f"(|diff| = {abs(syn['gamma'] - TARGET_GAMMA):.3e}) -> "
          f"{'PASS' if syn_gamma_pass else 'FAIL'}")
    print(f"L0: {'PASS' if passed else 'FAIL'}")
    return 0 if passed else 1


if __name__ == '__main__':
    raise SystemExit(main())
