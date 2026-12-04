"""Generate the hero figure: time-fractional diffusion profiles.

Solves  D_t^alpha u = u_xx on (0,1), u(0)=u(1)=0, u(x,0)=sin(pi x)
with the L1 scheme (implicit Euler in the diffusion term) and writes a
hand-tuned SVG so the typography matches the rest of the site.
"""
from __future__ import annotations

import math
import pathlib

import numpy as np

OUT = pathlib.Path(__file__).resolve().parents[1] / "assets" / "img" / "subdiffusion.svg"

T = 2.0
TAU = T / 400.0
NX = 160
ALPHAS = [0.4, 0.7, 1.0]
COLORS = {0.4: "#243a86", 0.7: "#2f7d72", 1.0: "#b0472f"}


def solve(alpha: float, t_end: float = T) -> tuple[np.ndarray, np.ndarray]:
    """Return (x, u) at t_end for one fractional order."""
    x = np.linspace(0.0, 1.0, NX + 2)
    h = x[1] - x[0]
    u0 = np.sin(math.pi * x)
    u0[0] = u0[-1] = 0.0

    nsteps = int(round(t_end / TAU))
    mu = TAU**alpha * math.gamma(2.0 - alpha)
    lam = mu / (math.pi**2 * h**2)

    # (I - mu * A) u^n = rhs, A = tridiagonal second difference / h^2
    lower = -lam * np.ones(NX - 1)
    diag = (1.0 + 2.0 * lam) * np.ones(NX)
    upper = -lam * np.ones(NX - 1)

    b = np.array([(k + 1) ** (1 - alpha) - k ** (1 - alpha) for k in range(nsteps + 1)])
    b[0] = 1.0  # the closed form degenerates at alpha = 1 (0 ** 0)

    # Thomas algorithm, constant matrix: factor once.
    cp = np.empty(NX)
    dp = np.empty(NX)
    cp[0] = upper[0] / diag[0]
    for i in range(1, NX - 1):
        cp[i] = upper[i] / (diag[i] - lower[i - 1] * cp[i - 1])

    history = [u0[1:-1].copy()]
    prev = u0[1:-1].copy()
    for n in range(1, nsteps + 1):
        rhs = b[n - 1] * u0[1:-1]
        # sum_{j=1}^{n-1} (b_j - b_{j-1}) u^{n-j}
        if n > 1:
            acc = np.zeros(NX)
            for j in range(1, n):
                acc += (b[j] - b[j - 1]) * history[n - j]
            rhs -= acc
        # forward sweep
        dp[0] = rhs[0] / diag[0]
        for i in range(1, NX):
            dp[i] = (rhs[i] - lower[i - 1] * dp[i - 1]) / (diag[i] - lower[i - 1] * cp[i - 1])
        # back substitution
        cur = np.empty(NX)
        cur[-1] = dp[-1]
        for i in range(NX - 2, -1, -1):
            cur[i] = dp[i] - cp[i] * cur[i + 1]
        history.append(cur.copy())
        prev = cur
    full = np.concatenate(([0.0], prev, [0.0]))
    return x, full


# ---------------------------------------------------------------- svg helpers
W, H = 640, 430
L, R, TOP, BOT = 62.0, 18.0, 22.0, 54.0
PW, PH = W - L - R, H - TOP - BOT
XMIN, XMAX = 0.0, 1.0
YMIN, YMAX = 0.0, 0.5


def sx(v: float) -> float:
    return L + (v - XMIN) / (XMAX - XMIN) * PW


def sy(v: float) -> float:
    return TOP + (YMAX - v) / (YMAX - YMIN) * PH


def path_for(x: np.ndarray, u: np.ndarray) -> str:
    step = max(1, len(x) // 90)
    pts = [(sx(a), sy(b)) for a, b in zip(x[::step], u[::step])]
    if pts[-1][0] < sx(x[-1]) - 1e-6:
        pts.append((sx(x[-1]), sy(u[-1])))
    d = f"M{pts[0][0]:.2f},{pts[0][1]:.2f}"
    d += "".join(f"L{a:.2f},{b:.2f}" for a, b in pts[1:])
    return d


def build() -> str:
    curves = {a: solve(a) for a in ALPHAS}

    parts: list[str] = []
    parts.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
        f'width="{W}" height="{H}" role="img" aria-labelledby="figTitle figDesc">'
    )
    parts.append('<title id="figTitle">Subdiffusion profiles</title>')
    parts.append(
        '<desc id="figDesc">Numerical solutions of a time-fractional diffusion '
        "equation at T = 2.0 for fractional orders alpha = 0.4, 0.7 and 1.0.</desc>"
    )

    # grid
    for k in range(6):
        yv = k * 0.1
        yy = sy(yv)
        parts.append(
            f'<line x1="{L}" y1="{yy:.2f}" x2="{L + PW}" y2="{yy:.2f}" '
            f'stroke="#e7e1d5" stroke-width="1"/>'
        )
        parts.append(
            f'<text x="{L - 12}" y="{yy + 4:.2f}" text-anchor="end" font-size="13" '
            f'font-family="Georgia, serif" fill="#8a8378">{yv:.1f}</text>'
        )
    for k in range(5):
        xv = k / 4
        xx = sx(xv)
        parts.append(
            f'<line x1="{xx:.2f}" y1="{TOP + PH}" x2="{xx:.2f}" y2="{TOP + PH + 5}" '
            f'stroke="#c9c2b4" stroke-width="1"/>'
        )
        parts.append(
            f'<text x="{xx:.2f}" y="{TOP + PH + 21}" text-anchor="middle" font-size="13" '
            f'font-family="Georgia, serif" fill="#8a8378">{xv:g}</text>'
        )

    # axes
    parts.append(
        f'<line x1="{L}" y1="{TOP + PH}" x2="{L + PW}" y2="{TOP + PH}" '
        f'stroke="#b9b1a1" stroke-width="1.2"/>'
    )
    parts.append(
        f'<line x1="{L}" y1="{TOP}" x2="{L}" y2="{TOP + PH}" '
        f'stroke="#b9b1a1" stroke-width="1.2"/>'
    )

    # curves, lightest last drawn? draw alpha=1 first so low alpha sits on top
    for a in sorted(ALPHAS, reverse=True):
        x, u = curves[a]
        parts.append(
            f'<path d="{path_for(x, u)}" fill="none" stroke="{COLORS[a]}" '
            f'stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>'
        )

    # axis labels
    parts.append(
        f'<text x="{L + PW / 2:.1f}" y="{H - 8}" text-anchor="middle" font-size="15" '
        f'font-style="italic" font-family="Georgia, serif" fill="#5f594f">x</text>'
    )
    parts.append(
        f'<text transform="translate(16,{TOP + PH / 2:.1f}) rotate(-90)" text-anchor="middle" '
        f'font-size="15" font-style="italic" font-family="Georgia, serif" '
        f'fill="#5f594f">u(x, 2)</text>'
    )

    # legend
    lx, ly = L + PW - 132, TOP + 16
    for i, a in enumerate(ALPHAS):
        yy = ly + i * 22
        parts.append(
            f'<line x1="{lx}" y1="{yy}" x2="{lx + 24}" y2="{yy}" stroke="{COLORS[a]}" '
            f'stroke-width="2.6" stroke-linecap="round"/>'
        )
        parts.append(
            f'<text x="{lx + 32}" y="{yy + 4.5}" font-size="15" font-family="Georgia, serif" '
            f'fill="#3f3a33">\u03b1 = {a:g}</text>'
        )
    # small tag
    parts.append(
        f'<text x="{L + 2}" y="{TOP + 14}" font-size="11.5" letter-spacing="1.4" '
        f'font-family="Georgia, serif" fill="#a09889">L1 SCHEME</text>'
    )
    parts.append("</svg>")
    return "\n".join(parts)


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")



