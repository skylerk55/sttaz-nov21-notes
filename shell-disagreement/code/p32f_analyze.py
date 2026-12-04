#!/usr/bin/env python3
"""P-32F shed-energy spectrum — mechanical analyzer.

Implements DESIGN-p32-followup-floor.md (Nov 3, 2026), the
control-floor re-registration successor to P-32 (loose end L-54).
The readout is the parent's, unchanged (DESIGN-p32-shed-spectrum
section 3 as amended by DESIGN-p32-AMENDMENT-1.md sections 4-6):
for each leg and shell, the probe series on the analysis window
t in [20, 120] is Hann-windowed and Fourier transformed — the
probe field is complex, so the transform is the full complex FFT
and the readout uses its positive-frequency half; bin power
P(nu) = nu * |phihat(nu)|^2 summed over the shell's 18 probe
points; band fraction f = sum P over nu in [0.765, 0.935] divided
by sum P over nu in [0.02, nu_Nyq]. A resolution's band fraction
is its PRIMARY shell (r = 10) value.

What changed vs the parent is ONLY the control floor, re-priced
per the successor design section 3b (the parent's 0.01 absolute
floor priced the relaxed-lump control as numerical noise; the
parent run measured it at 5.994e-02 of the source's primary-shell
power, with its own band fraction ~0.958 — a settled lump's tail
is a genuine narrowband emitter at the shells). Judgment order:
completeness -> separation (control primary-shell total spectral
power <= 0.15 x source's, both dx = 0.30) -> baseline witness
(the control-subtracted excess spectrum's primary band fraction
must agree with the raw source fraction within 0.10) -> shell
agreement (0.10, each resolution) -> resolution agreement (0.10)
-> thresholds 0.70 / 0.30 (parent, verbatim). No physics here; no
free parameters; every threshold is frozen by the design.

Usage:
  python3 p32f_analyze.py SRC30 SRC20 CTRL
    SRC30 = p32_series_d6_dx030.npz   (source, dx = 0.30)
    SRC20 = p32_series_d6_dx020.npz   (source, dx = 0.20)
    CTRL  = p32_series_d0_dx030.npz   (control, dx = 0.30)
"""
import sys

import numpy as np

WIN_LO, WIN_HI = 20.0, 120.0
BAND_LO, BAND_HI = 0.765, 0.935      # omega = 0.85 +- 10%
TOT_LO = 0.02
NARROW, BROAD = 0.70, 0.30
AGREE = 0.10
SEP = 0.15                           # separation bar (design s3b.1)
PRIMARY = 1                          # shell index of r = 10


def shell_spectra(leg):
    """Return (nu, per-shell summed power spectra P(nu))."""
    t = leg["t"]
    probe = leg["Probe"]
    dt = float(leg["dt"])
    m = (t >= WIN_LO - 1e-9) & (t <= WIN_HI + 1e-9)
    idx = np.flatnonzero(m)
    assert len(idx) > 100, "analysis window nearly empty"
    seg = probe[:, idx]                       # (54, N)
    n = seg.shape[1]
    hann = np.hanning(n)
    spec_full = np.fft.fft(seg * hann[None, :], axis=1)
    nu_full = 2.0 * np.pi * np.fft.fftfreq(n, d=dt)
    keep = (nu_full >= 0) & (nu_full <= np.pi / dt + 1e-9)
    spec = spec_full[:, keep]
    nu = nu_full[keep]
    power = nu[None, :] * (np.abs(spec) ** 2)  # (54, nfreq)
    return nu, [power[sh * 18:(sh + 1) * 18].sum(axis=0)
                for sh in range(3)]


def fractions_from_spectra(nu, spectra):
    """(band fractions per shell, total power per shell)."""
    band = (nu >= BAND_LO) & (nu <= BAND_HI)
    tot = (nu >= TOT_LO)
    fr, tp = [], []
    for sp in spectra:
        tot_p = float(sp[tot].sum())
        band_p = float(sp[band].sum())
        tp.append(tot_p)
        fr.append(band_p / tot_p if tot_p > 0 else float("nan"))
    return fr, tp


def band_fraction(leg):
    nu, spectra = shell_spectra(leg)
    return fractions_from_spectra(nu, spectra)


def excess_fraction(nu, src_spec, ctrl_spec, shell):
    """Band fraction of the signed excess spectrum at one shell."""
    exc = src_spec[shell] - ctrl_spec[shell]
    fr, _ = fractions_from_spectra(nu, [exc])
    return fr[0]


def verdict(src30_path, src20_path, ctrl_path):
    legs = {}
    for name, path in (("source dx=0.30", src30_path),
                       ("source dx=0.20", src20_path),
                       ("control dx=0.30", ctrl_path)):
        try:
            legs[name] = np.load(path)
        except Exception as e:  # missing file = the run did not land
            print(f"P-32F VERDICT: UNCLEAR (run failure — {name} "
                  f"series file unreadable: {e})")
            return
    # 1. completeness (design s4 step 2)
    for name, leg in legs.items():
        if not bool(leg["complete"]):
            print(f"P-32F VERDICT: UNCLEAR (run failure — {name} leg "
                  f"incomplete: {len(leg['t'])} samples)")
            return
    nu30, spec30 = shell_spectra(legs["source dx=0.30"])
    f30, p30 = fractions_from_spectra(nu30, spec30)
    f20, p20 = band_fraction(legs["source dx=0.20"])
    nuc, specc = shell_spectra(legs["control dx=0.30"])
    fc, pc = fractions_from_spectra(nuc, specc)
    assert np.allclose(nu30, nuc), "src/ctrl frequency grids differ"
    print("P-32F band fractions (window t in [20, 120], band "
          "[0.765, 0.935], power weight nu*|phihat|^2):")
    for nm, fr in (("source dx=0.30", f30), ("source dx=0.20", f20),
                   ("control dx=0.30 (descriptive)", fc)):
        print(f"  {nm}: r=8 {fr[0]:.4f}  r=10 {fr[1]:.4f}  "
              f"r=12 {fr[2]:.4f}")
    ratio = pc[PRIMARY] / p30[PRIMARY]
    print(f"  primary-shell total spectral power: source30 "
          f"{p30[PRIMARY]:.6g}, control {pc[PRIMARY]:.6g}, "
          f"ratio {ratio:.3e} (separation bar <= {SEP})")
    exc = [excess_fraction(nu30, spec30, specc, sh) for sh in range(3)]
    print(f"  excess (source - control) band fractions, dx=0.30: "
          f"r=8 {exc[0]:.4f}  r=10 {exc[1]:.4f}  r=12 {exc[2]:.4f} "
          f"(r=10 is the baseline witness; witnesses descriptive)")
    print(f"  baseline witness: |f_exc - f_src30(r=10)| = "
          f"{abs(exc[PRIMARY] - f30[PRIMARY]):.4f} (bar <= {AGREE})")
    for nm, leg in (("source dx=0.30", legs["source dx=0.30"]),
                    ("source dx=0.20", legs["source dx=0.20"]),
                    ("control dx=0.30", legs["control dx=0.30"])):
        ph = leg["PhiShell"]
        tt = leg["t"]
        m = (tt >= WIN_LO - 1e-9) & (tt <= WIN_HI + 1e-9)
        _trap = np.trapezoid if hasattr(np, "trapezoid") else np.trapz
        integ = _trap(ph[:, m], tt[m], axis=1)
        print(f"  DESCRIPTIVE {nm}: window-integrated shell flux "
              f"crossings r=8/10/12 = {integ[0]:.3f} / {integ[1]:.3f}"
              f" / {integ[2]:.3f} (no verdict rides on these)")
    # 2. separation (design s4 step 3 — the re-priced floor)
    if pc[PRIMARY] > SEP * p30[PRIMARY]:
        print("P-32F VERDICT: UNCLEAR (control separation — the "
              "settled-lump control's primary-shell power exceeds "
              "0.15 x the source's; the instrument cannot separate "
              "the shedder from the settled baseline)")
        return
    # 3. baseline witness (design s4 step 4)
    if not np.isfinite(exc[PRIMARY]) or \
            abs(exc[PRIMARY] - f30[PRIMARY]) > AGREE:
        print(f"P-32F VERDICT: UNCLEAR (baseline sensitivity — "
              f"subtracting the control's measured spectrum moves "
              f"the primary band fraction from {f30[PRIMARY]:.4f} "
              f"to {exc[PRIMARY]:.4f}, beyond the 0.10 clause; the "
              f"spectrum cannot be attributed to shedding)")
        return
    # 4. shell agreement (parent clause, explicit)
    for nm, fr in (("dx=0.30", f30), ("dx=0.20", f20)):
        for sh in (0, 2):
            if abs(fr[sh] - fr[PRIMARY]) > AGREE:
                print(f"P-32F VERDICT: UNCLEAR (shell disagreement — "
                      f"{nm}: r={[8, 10, 12][sh]} fraction "
                      f"{fr[sh]:.4f} vs primary r=10 {fr[PRIMARY]:.4f},"
                      f" beyond the 0.10 clause)")
                return
    # 5. resolution agreement (parent clause)
    if abs(f30[PRIMARY] - f20[PRIMARY]) > AGREE:
        print(f"P-32F VERDICT: UNCLEAR (resolution disagreement — "
              f"f(dx=0.30) = {f30[PRIMARY]:.4f} vs f(dx=0.20) = "
              f"{f20[PRIMARY]:.4f}, beyond the 0.10 clause)")
        return
    # 6. thresholds (parent design s3, verbatim)
    a, b = f30[PRIMARY], f20[PRIMARY]
    if a >= NARROW and b >= NARROW:
        v = "NARROWBAND SHEDDING"
    elif a <= BROAD and b <= BROAD:
        v = "BROADBAND"
    else:
        v = "MIXED"
    print(f"P-32F VERDICT: {v} — primary-shell band fractions "
          f"f(dx=0.30) = {a:.4f}, f(dx=0.20) = {b:.4f} "
          f"(bars: narrowband >= 0.70 both, broadband <= 0.30 both)")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(2)
    verdict(sys.argv[1], sys.argv[2], sys.argv[3])
