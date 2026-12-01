from __future__ import annotations

import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


OUT = Path(__file__).resolve().parent
BLUE = "#0072B2"
VERMILLION = "#D55E00"
INK = "#243746"
PALE_BLUE = "#EAF4FA"
PALE_ORANGE = "#FCF0E8"


def draw_history_split() -> None:
    fig, ax = plt.subplots(figsize=(7.2, 2.65))
    ax.set(xlim=(0, 1), ylim=(0, 1))
    ax.axis("off")

    def box(x: float, y: float, width: float, height: float, title: str,
            body: str, edge: str, face: str) -> None:
        patch = FancyBboxPatch(
            (x, y), width, height,
            boxstyle="round,pad=0.015,rounding_size=0.018",
            linewidth=1.5, edgecolor=edge, facecolor=face,
        )
        ax.add_patch(patch)
        ax.text(x + width / 2, y + height * 0.70, title, ha="center", va="center",
                fontsize=10, fontweight="bold", color=INK)
        ax.text(x + width / 2, y + height * 0.35, body, ha="center", va="center",
                fontsize=8.2, color=INK, linespacing=1.35)

    box(0.015, 0.36, 0.22, 0.29, "Free path law $\\gamma$",
        "periodic path $b(u)$\nindependent $b_0$ and $v(u)$", INK, "#F5F7F8")
    box(0.325, 0.62, 0.28, 0.23, "Good reference",
        "$G$: $\\|v\\|_\\infty\\leq r$\nSSH also requires $|b_0|\\leq R$", BLUE, PALE_BLUE)
    box(0.325, 0.15, 0.28, 0.23, "Complementary tail",
        "$G^c$ under $\\gamma$\nSSH also includes $|b_0|>R$", VERMILLION, PALE_ORANGE)
    box(0.735, 0.34, 0.25, 0.33, "Exact recovered law",
        "$(1-p)\\gamma(\\cdot\\mid G)$\n$+p\\gamma(\\cdot\\mid G^c)$\n$=\\gamma$", INK, "#F5F7F8")

    def arrow(start: tuple[float, float], end: tuple[float, float], color: str,
              label: str, label_pos: tuple[float, float]) -> None:
        ax.add_patch(FancyArrowPatch(
            start, end, arrowstyle="-|>", mutation_scale=12,
            linewidth=1.25, color=color, connectionstyle="arc3,rad=0.0",
        ))
        ax.text(*label_pos, label, ha="center", va="center", fontsize=7.5, color=color,
                bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.5})

    arrow((0.235, 0.56), (0.325, 0.72), BLUE, "condition on $G$", (0.28, 0.69))
    arrow((0.235, 0.44), (0.325, 0.27), VERMILLION, "condition on $G^c$", (0.28, 0.31))
    arrow((0.605, 0.72), (0.735, 0.57), BLUE, "keep: $1-p$", (0.67, 0.69))
    arrow((0.605, 0.27), (0.735, 0.43), VERMILLION, "replace: $p$", (0.67, 0.31))
    ax.text(0.5, 0.96, "Conditioning defines the reference; independent replacement restores the full path law",
            ha="center", va="center", fontsize=9.2, color=INK)
    fig.tight_layout(pad=0.8)
    fig.savefig(OUT / "history-split.pdf", bbox_inches="tight")
    fig.savefig(OUT / "history-split.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


def threshold_root(x: float, e_over_t: float) -> float:
    coefficient = 2**25 * x**2  # U/t = 1

    def residual(y: float) -> float:
        return y**3 - coefficient * (1.0 + math.log1p(e_over_t / y))

    low = 0.0
    high = 1.0
    while residual(high) <= 0:
        high *= 2.0
    for _ in range(100):
        middle = (low + high) / 2.0
        if residual(middle) > 0:
            high = middle
        else:
            low = middle
    return (low + high) / 2.0


def draw_threshold() -> None:
    xs = [10 ** (-12 + 9 * index / 119) for index in range(120)]
    fig, ax = plt.subplots(figsize=(7.2, 4.0))
    ax.plot(xs, [threshold_root(x, 1.0) for x in xs], color=BLUE, linewidth=2.2,
            label="Holstein ($E/t=1$)")
    ax.plot(xs, [threshold_root(x, 2.0) for x in xs], color=VERMILLION, linewidth=2.2,
            linestyle=(0, (5, 2)), label="Bond SSH ($E/t=2$)")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("$x=\\Omega/t$", fontsize=10)
    ax.set_ylabel("$y=\\tau_*/t$", fontsize=10)
    ax.set_title("Pairing-temperature upper bound at $U/t=1$", fontsize=11, color=INK, pad=10)
    ax.grid(which="major", color="#D7DEE3", linewidth=0.7, linestyle=":")
    ax.tick_params(labelsize=8.5, colors=INK)
    ax.legend(frameon=False, fontsize=8.5, loc="upper left")
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    fig.tight_layout(pad=1.0)
    fig.savefig(OUT / "threshold-bound.pdf", bbox_inches="tight")
    fig.savefig(OUT / "threshold-bound.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "mathtext.fontset": "dejavusans",
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "axes.labelcolor": INK,
        "text.color": INK,
    })
    draw_history_split()
    draw_threshold()


if __name__ == "__main__":
    main()
