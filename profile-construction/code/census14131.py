"""Endpoint census for the 1.4131 check — DESIGN-14131-check.md s3
as amended by DESIGN-14131-check-AMENDMENT-1.md. Survivor
identification inherits P-40 s5 verbatim
(DESIGN-p40-primordial-soup-census.md); the E_r pricing is
Amendment 1 Provision 1 (basin energy), a recorded divergence
from P-40 s5's core-masked E_r.

On a final-print field state S (28-array BSSN state, production
layout): connected regions where |phi|^2 exceeds 25% of the print's
peak |phi|^2, separated by >= 2 cells of below-threshold field
(distinct 6-neighbour connected components satisfy this by
construction); per region, masked charge Q_r (production charge
density, region + 1-cell apron) and basin energy E_r (production
energy density). Production densities are the exact
diagnostics integrands of the validated drivers: rho from
phaseB2_bssn.matter, q = 2*chi^(-3/2)*(phi0*Pi1 - phi1*Pi0),
e = chi^(-3/2)*rho, each summed x dx^3 (charge_energy's formulas).

Basin energy (Amendment 1 Provision 1): every grid cell's energy
density is assigned to exactly one region — the one whose
centroid (the region's centre of mass, index coordinates) is
nearest, ties to the lower-indexed region — and a region's E_r
is the sum over its basin. The basins partition the print, so
the region E_r values sum to the print's total field energy with
nothing dropped and nothing double-counted. A survivor's E_r is
its basin sum; cells whose nearest region is sub-floor belong to
no survivor and enter no survivor's E_r.

A region is a localised survivor iff |Q_r| >= 20 (P-40 s5 floor).
If >= 2 survivors: R = E1/E2, the basin energies of the two
largest-|Q_r| survivors, ordered so R >= 1. If < 2 survivors the
seed casts a no-pair vote (no ratio is fabricated).

No peak-finder position, no slot adapter, and no tracker output
enters any judged line (the P-16 fence, design s3).
"""
import numpy as np
from scipy import ndimage

from phaseB2_bssn import State, matter, unpack

STRUCT6 = ndimage.generate_binary_structure(3, 1)
APRON_STRUCT = np.ones((3, 3, 3), dtype=bool)  # 1-cell apron (Chebyshev)
SURVIVOR_Q_FLOOR = 20.0
THRESHOLD_FRAC = 0.25


def production_densities(S, dx):
    """Per-cell charge and energy (integrand x dx^3) of a state."""
    st = State([np.asarray(S[i], dtype=np.float64) for i in range(28)])
    chi, gt, K, At, Gam, alpha, beta, B, phi, Pi = unpack(st)
    rho, _Si, _Sij, _Str, _Phi, _g2 = matter(st, dx, False)
    sq = chi ** (-1.5)
    qden = 2.0 * sq * (phi[0] * Pi[1] - phi[1] * Pi[0]) * dx ** 3
    eden = sq * rho * dx ** 3
    return qden, eden, phi


def _basin_energies(eden, centroids_idx):
    """Amendment 1 Provision 1 basin sums: assign every cell's
    energy density to the region with the nearest centroid
    (index coordinates; ties to the lower-indexed region —
    np.argmin returns the first minimum and the regions are
    passed in ascending label order). Returns one basin sum per
    region, in the order given; the sums partition eden.sum()
    exactly (each cell counted once)."""
    nreg = len(centroids_idx)
    E = np.zeros(nreg, dtype=np.float64)
    if nreg == 0:
        return E
    cents = np.asarray(centroids_idx, dtype=np.float64)
    coords = np.indices(eden.shape, dtype=np.float64)
    coords = coords.reshape(3, -1).T
    flat = eden.ravel()
    per = max(1, int(2 ** 25) // nreg)
    for s in range(0, flat.size, per):
        blk = coords[s:s + per]
        d2 = ((blk[:, None, :] - cents[None, :, :]) ** 2).sum(axis=2)
        owner = np.argmin(d2, axis=1)
        E += np.bincount(owner, weights=flat[s:s + per],
                         minlength=nreg)
    return E


def endpoint_census(S, dx):
    """The s3 census of one final print. Returns a JSON-able dict."""
    qden, eden, phi = production_densities(S, dx)
    amp2 = phi[0] ** 2 + phi[1] ** 2
    peak = float(amp2.max())
    mask = amp2 > THRESHOLD_FRAC * peak
    lab, nreg = ndimage.label(mask, structure=STRUCT6)
    meta = []
    for i in range(1, nreg + 1):
        reg = lab == i
        apron = ndimage.binary_dilation(reg, structure=APRON_STRUCT)
        Q_r = float(qden[apron].sum())
        cen = ndimage.center_of_mass(reg)
        meta.append((int(i), int(reg.sum()),
                     [float(c) for c in cen], Q_r))
    basin_E = _basin_energies(eden, [m[2] for m in meta])
    regions = []
    for (i, ncells, cen, Q_r), E_r in zip(meta, basin_E):
        regions.append({
            "region": i,
            "ncells": ncells,
            "centroid_idx": cen,
            "Q_r": Q_r,
            "E_r": float(E_r),
            "survivor": bool(abs(Q_r) >= SURVIVOR_Q_FLOOR),
        })
    survivors = sorted((r for r in regions if r["survivor"]),
                       key=lambda r: -abs(r["Q_r"]))
    R = None
    if len(survivors) >= 2:
        e_a, e_b = survivors[0]["E_r"], survivors[1]["E_r"]
        E1, E2 = max(e_a, e_b), min(e_a, e_b)
        R = float(E1 / E2) if E2 != 0.0 else None
    return {
        "peak_amp2": peak,
        "n_regions": int(nreg),
        "regions": regions,
        "n_survivors": len(survivors),
        "survivors": survivors,
        "R": R,
        "no_pair_vote": bool(len(survivors) < 2),
    }
