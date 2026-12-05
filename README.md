# spacetime-lab

Curved spacetimes from the metric up. A metric is written in sympy and
everything else is derived from it: the inverse metric, the Christoffel
symbols, the curvature and the stress-energy that would source it. The
symbolic results are then turned into numpy functions to integrate the motion
of neutral and charged particles.

Kerr–Newman is one metric among many here: the package grew out of the
[Kerr–Newman black hole simulator](https://andrea-giannuzzi.github.io/black-hole-simulator.html)
and extends its physics core.

## What it covers

- Metrics: written by hand, as a line element or as a sympy matrix, possibly
  with unknown functions such as f(r), or taken from the built-in library:
  Minkowski, Schwarzschild, Kerr–Newman with Kerr and Reissner–Nordström as
  its limits; then Rezzolla–Zhidenko and Kerr–de Sitter. Library metrics are
  written the same way, so the rest of the package treats both alike.
- Curvature: Riemann, Ricci, Einstein and Kretschmann.
- Electromagnetism: potential A_μ, field F_μν, Einstein–Maxwell check.
- Matter: the stress-energy a metric requires, with the energy conditions;
  metrics sourced by matter, starting with TOV stars.
- Motion: geodesics, conserved quantities, Lorentz force; a fixed-step RK4
  and scipy's adaptive integrators.
- Properties: horizons, ergosphere, ISCO, photon sphere.

## From the metric to the motion

Everything starts from the line element $ds^2 = g_{\mu\nu} dx^\mu dx^\nu$,
with signature $(-,+,+,+)$ and geometrized units, $G = c = 1$. From
$g_{\mu\nu}$ the Christoffel symbols follow symbolically,

```math
\Gamma^\lambda_{\mu\nu} = \tfrac12\, g^{\lambda\sigma}\left(\partial_\mu g_{\sigma\nu}
+ \partial_\nu g_{\sigma\mu} - \partial_\sigma g_{\mu\nu}\right),
```

and from them the Riemann tensor, its contractions and the Einstein tensor
$G_{\mu\nu}$. Read backwards, Einstein's equations give the matter a metric
needs, $T_{\mu\nu} = G_{\mu\nu}/8\pi$; read forwards, with a source, they give
the metric itself, as for a TOV star. Particles of charge $q$ and mass $m$
follow

```math
\frac{du^\mu}{d\tau} + \Gamma^\mu_{\alpha\beta}\, u^\alpha u^\beta
= \frac{q}{m}\, F^\mu{}_\nu\, u^\nu,
```

integrated with a fixed-step RK4 or with scipy's adaptive methods.

## Status

Work in progress: only the package skeleton exists so far, and the sections
above describe the plan.

## Setup

```
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

## License

MIT, see [LICENSE](LICENSE).
