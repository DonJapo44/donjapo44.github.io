"""Small plots for Notes/probability-distributions.html.

Draws one small figure per distribution with matplotlib and writes it, as
inline SVG, into the page between the markers

    <!-- plot:NAME -->  ...  <!-- /plot:NAME -->

The SVGs use CSS variables for the curve colours (--d1, --d2, --d3) and
currentColor for the axes, so they follow the site's light/dark theme.

Usage (from the repository root):

    pip install matplotlib scipy numpy
    python3 Notes/scripts/probability_distributions_plots.py
"""

import io
import logging
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)

PAGE = Path(__file__).resolve().parent.parent / "probability-distributions.html"

# Placeholder colours, replaced by CSS variables after rendering.
C = ["#0000a1", "#0000a2", "#0000a3"]
AXIS = "#0000af"
CSS = {C[0]: "var(--d1)", C[1]: "var(--d2)", C[2]: "var(--d3)", AXIS: "currentColor"}

plt.rcParams.update({
    "svg.fonttype": "none",
    "font.family": ["IBM Plex Mono", "DejaVu Sans Mono", "monospace"],
    "font.size": 7.5,
    "axes.edgecolor": AXIS,
    "axes.labelcolor": AXIS,
    "xtick.color": AXIS,
    "ytick.color": AXIS,
    "axes.linewidth": 0.7,
    "xtick.major.width": 0.7,
    "ytick.major.width": 0.7,
    "xtick.major.size": 2.5,
    "ytick.major.size": 2.5,
    "figure.facecolor": "none",
    "axes.facecolor": "none",
    "savefig.transparent": True,
})


def new_axes():
    fig, ax = plt.subplots(figsize=(2.9, 1.75))
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.margins(x=0.03)
    return fig, ax


def discrete(ax, k, pmfs, offset=0.0):
    """Lollipops: thin stems with a dot, one series per colour."""
    n = len(pmfs)
    for i, p in enumerate(pmfs):
        dx = (i - (n - 1) / 2) * offset
        ax.vlines(k + dx, 0, p, color=C[i], lw=1.1, alpha=0.85)
        ax.plot(k + dx, p, "o", ms=2.8, color=C[i])
    ax.set_ylim(bottom=0)


def continuous(ax, x, pdfs, ymax=None):
    for i, f in enumerate(pdfs):
        ax.plot(x, f, color=C[i], lw=1.4)
        ax.fill_between(x, f, color=C[i], alpha=0.10, lw=0)
    ax.set_ylim(0, ymax)


def p_bernoulli(ax):
    k = np.array([0, 1])
    discrete(ax, k, [stats.bernoulli.pmf(k, p) for p in (0.2, 0.5, 0.8)], 0.12)
    ax.set_xticks([0, 1])
    ax.set_xlim(-0.5, 1.5)
    ax.set_ylim(0, 1)


def p_discrete_uniform(ax):
    k = np.arange(1, 7)
    discrete(ax, k, [np.full(6, 1 / 6)])
    ax.set_xticks(k)
    ax.set_ylim(0, 0.3)


def p_binomial(ax):
    k = np.arange(0, 41)
    discrete(ax, k, [stats.binom.pmf(k, n, p) for n, p in ((20, 0.5), (20, 0.7), (40, 0.5))])
    ax.set_xticks([0, 10, 20, 30, 40])


def p_geometric(ax):
    k = np.arange(1, 11)
    discrete(ax, k, [stats.geom.pmf(k, p) for p in (0.2, 0.5, 0.8)], 0.18)
    ax.set_xticks([1, 4, 7, 10])


def p_negative_binomial(ax):
    k = np.arange(1, 26)
    # trials until the r-th success: X = r + (failures), scipy counts failures
    discrete(ax, k, [stats.nbinom.pmf(k - r, r, 0.5) for r in (1, 3, 5)], 0.18)
    ax.set_xticks([1, 5, 10, 15, 20, 25])


def p_poisson(ax):
    k = np.arange(0, 21)
    discrete(ax, k, [stats.poisson.pmf(k, lam) for lam in (1, 4, 10)])
    ax.set_xticks([0, 5, 10, 15, 20])


def p_hypergeometric(ax):
    k = np.arange(0, 11)
    # population N = 50, K successes, n = 10 draws (scipy: M=N, n=K, N=draws)
    discrete(ax, k, [stats.hypergeom.pmf(k, 50, K, 10) for K in (10, 25, 40)])
    ax.set_xticks([0, 2, 4, 6, 8, 10])


def p_uniform(ax):
    x = np.array([-0.5, 0, 0, 1, 1, 1.5])
    f = np.array([0, 0, 1, 1, 0, 0])
    continuous(ax, x, [f], 1.4)
    ax.set_xticks([0, 1])


def p_normal(ax):
    x = np.linspace(-5, 6, 240)
    continuous(ax, x, [stats.norm.pdf(x, m, s) for m, s in ((0, 1), (0, 0.5), (2, 1.5))])
    ax.set_xticks([-4, -2, 0, 2, 4, 6])


def p_exponential(ax):
    x = np.linspace(0, 5, 240)
    continuous(ax, x, [stats.expon.pdf(x, scale=1 / lam) for lam in (0.5, 1, 2)], 2.1)
    ax.set_xticks([0, 1, 2, 3, 4, 5])


def p_gamma(ax):
    x = np.linspace(0, 12, 240)
    continuous(ax, x, [stats.gamma.pdf(x, a, scale=1) for a in (1, 2, 5)], 1.05)
    ax.set_xticks([0, 3, 6, 9, 12])


def p_beta(ax):
    x = np.linspace(0.002, 0.998, 240)
    continuous(ax, x, [stats.beta.pdf(x, a, b) for a, b in ((0.5, 0.5), (2, 5), (2, 2))], 3.0)
    ax.set_xticks([0, 0.5, 1])
    ax.set_xlim(0, 1)


def p_chi2(ax):
    x = np.linspace(0.01, 15, 240)
    continuous(ax, x, [stats.chi2.pdf(x, k) for k in (1, 3, 6)], 0.6)
    ax.set_xticks([0, 5, 10, 15])


def p_student_t(ax):
    x = np.linspace(-5, 5, 240)
    continuous(ax, x, [stats.t.pdf(x, nu) for nu in (1, 4, 30)], 0.45)
    ax.set_xticks([-4, -2, 0, 2, 4])


def p_lognormal(ax):
    x = np.linspace(0.001, 4, 240)
    continuous(ax, x, [stats.lognorm.pdf(x, s) for s in (0.25, 0.5, 1)], 1.8)
    ax.set_xticks([0, 1, 2, 3, 4])


def p_f_dist(ax):
    x = np.linspace(0.005, 4, 240)
    continuous(ax, x, [stats.f.pdf(x, m, n) for m, n in ((2, 10), (5, 10), (20, 20))], 1.1)
    ax.set_xticks([0, 1, 2, 3, 4])


def p_weibull(ax):
    x = np.linspace(0.005, 3, 240)
    continuous(ax, x, [stats.weibull_min.pdf(x, k) for k in (0.5, 1, 2)], 2.0)
    ax.set_xticks([0, 1, 2, 3])


def p_pareto(ax):
    # x_m = 1: the density jumps from 0 to alpha at x = 1
    x = np.concatenate([[0, 1], np.linspace(1, 5, 240)])
    pdfs = [np.concatenate([[0, 0], stats.pareto.pdf(x[2:], a)]) for a in (1, 2, 3)]
    continuous(ax, x, pdfs, 3.2)
    ax.set_xticks([0, 1, 2, 3, 4, 5])


def p_cauchy(ax):
    x = np.linspace(-6, 6, 240)
    continuous(ax, x, [stats.cauchy.pdf(x, scale=g) for g in (0.5, 1, 2)], 0.7)
    ax.set_xticks([-6, -3, 0, 3, 6])


def p_normal_hero(ax):
    """Header figure: standard normal with the 1σ and 2σ bands shaded."""
    x = np.linspace(-3.6, 3.6, 240)
    f = stats.norm.pdf(x)
    for k, alpha in ((2, 0.12), (1, 0.22)):
        m = np.abs(x) <= k
        ax.fill_between(x[m], f[m], color=C[0], alpha=alpha, lw=0)
    ax.plot(x, f, color=C[0], lw=1.6)
    ax.set_ylim(0, 0.45)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xticks([-2, -1, 0, 1, 2])
    ax.set_xticklabels(["−2σ", "−σ", "μ", "σ", "2σ"])
    ax.text(0, 0.17, "68%", ha="center", color=C[0], fontsize=7.5)
    ax.text(1.55, 0.035, "95%", ha="center", color=C[0], fontsize=6.5)


PLOTS = {
    "normal-hero": p_normal_hero,
    "bernoulli": p_bernoulli,
    "discrete-uniform": p_discrete_uniform,
    "binomial": p_binomial,
    "geometric": p_geometric,
    "negative-binomial": p_negative_binomial,
    "poisson": p_poisson,
    "hypergeometric": p_hypergeometric,
    "uniform": p_uniform,
    "normal": p_normal,
    "exponential": p_exponential,
    "gamma": p_gamma,
    "beta": p_beta,
    "chi2": p_chi2,
    "student-t": p_student_t,
    "lognormal": p_lognormal,
    "f-dist": p_f_dist,
    "weibull": p_weibull,
    "pareto": p_pareto,
    "cauchy": p_cauchy,
}


def inline_uses(svg):
    """Replace <use> by a copy of the path it points to.

    Browsers do not resolve CSS variables reliably inside <use> instances,
    so markers and filled areas would lose their colour otherwise.
    """
    defs = {m.group(1): m.group(2) for m in re.finditer(r'<path id="([^"]+)" d="([^"]*)"', svg)}

    def repl(m):
        ref, x, y, style = m.group(1), m.group(2), m.group(3), m.group(4)
        d = defs[ref]
        if "C" in d:  # a round marker: draw it as a circle
            nums = [float(v) for v in re.findall(r"-?\d+\.?\d*", d)]
            r = (max(nums[0::2]) - min(nums[0::2])) / 2
            return f'<circle cx="{float(x):.2f}" cy="{float(y):.2f}" r="{r:.2f}" style="{style}"/>'
        return f'<path d="{d}" transform="translate({x} {y})" style="{style}"/>'

    svg = re.sub(r'<use xlink:href="#([^"]+)" x="([^"]+)" y="([^"]+)" style="([^"]*)"\s*/>', repl, svg)
    return re.sub(r"<defs>\s*<path id=[^>]*/>\s*</defs>", "", svg)


def to_inline_svg(fig, name):
    plt.rcParams["svg.hashsalt"] = name  # stable, distinct clip-path ids
    buf = io.StringIO()
    fig.savefig(buf, format="svg", bbox_inches="tight", pad_inches=0.04)
    plt.close(fig)
    svg = buf.getvalue()
    svg = svg[svg.index("<svg"):]                      # drop XML prolog/doctype
    svg = re.sub(r"<metadata>.*?</metadata>", "", svg, flags=re.S)
    svg = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    svg = re.sub(r'\swidth="[^"]+"\sheight="[^"]+"', "", svg, count=1)
    svg = svg.replace("<svg ", f'<svg class="dplot" role="img" aria-label="{name} distribution" ', 1)
    svg = re.sub(r'id="([^"]+)"', lambda m: f'id="{name}-{m.group(1)}"', svg)
    svg = re.sub(r'url\(#([^)]+)\)', lambda m: f"url(#{name}-{m.group(1)})", svg)
    svg = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{name}-{m.group(1)}"', svg)
    svg = inline_uses(svg)
    # one decimal is plenty at this size and keeps the page light
    svg = re.sub(r' d="([^"]*)"', lambda m: ' d="' + re.sub(r"-?\d+\.\d+", lambda n: f"{float(n.group()):.1f}", m.group(1)) + '"', svg)
    svg = re.sub(r"\s*\n\s*", " ", svg)
    svg = re.sub(r"font-family: [^;\"]*", "font-family: 'IBM Plex Mono', monospace", svg)
    for hexcol, css in CSS.items():
        svg = svg.replace(hexcol, css)
    svg = re.sub(r">\s+<", "><", svg).strip()
    return svg


def main():
    html = PAGE.read_text(encoding="utf-8")
    for name, draw in PLOTS.items():
        fig, ax = new_axes()
        if name == "normal-hero":
            fig.set_size_inches(2.4, 1.45)
        draw(ax)
        svg = to_inline_svg(fig, name)
        pattern = re.compile(rf"(<!-- plot:{re.escape(name)} -->).*?(<!-- /plot:{re.escape(name)} -->)", re.S)
        if not pattern.search(html):
            raise SystemExit(f"marker for {name!r} not found in {PAGE.name}")
        html = pattern.sub(lambda m: m.group(1) + svg + m.group(2), html)
    PAGE.write_text(html, encoding="utf-8")
    print(f"wrote {len(PLOTS)} plots into {PAGE}")


if __name__ == "__main__":
    main()
