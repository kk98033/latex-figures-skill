# /// script
# requires-python = ">=3.10"
# dependencies = [
#   "matplotlib>=3.8",
#   "numpy>=1.26",
# ]
# ///
"""Publication-ready Matplotlib figure template for LaTeX papers.

Run with:
    uv run plot_paper_figure.py --outdir ./figures --stem ablation_curve

Exports:
    - <stem>.pdf  (vector PDF with TrueType Type-42 fonts for IEEE/CVPR/Overleaf)
    - <stem>.png  (300 DPI raster preview for immediate visual QA)
    - <stem>.pgf  (native LaTeX PGF code, exported automatically when TeX is on PATH)
"""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

# Standard print widths (inches)
VENUE_WIDTHS_IN = {
    "ieee_single": 3.30,
    "ieee_double": 6.875,
    "neurips": 5.50,
    "nature_single": 3.50,
    "nature_double": 7.20,
    "thesis": 5.90,
}

# Okabe-Ito colorblind-safe palette
OKABE_ITO = {
    "blue": "#0072B2",
    "vermilion": "#D55E00",
    "green": "#009E73",
    "orange": "#E69F00",
    "purple": "#CC79A7",
    "sky": "#56B4E9",
    "gray": "#4D4D4D",
}


def apply_paper_style(font_family: str = "serif", base_pt: float = 9.0) -> None:
    mpl.rcParams.update(
        {
            "font.family": font_family,
            "font.serif": ["Times New Roman", "STIXGeneral", "DejaVu Serif"],
            "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
            "mathtext.fontset": "stix" if font_family == "serif" else "dejavusans",
            "font.size": base_pt,
            "axes.titlesize": base_pt,
            "axes.labelsize": base_pt,
            "xtick.labelsize": base_pt - 1.0,
            "ytick.labelsize": base_pt - 1.0,
            "legend.fontsize": base_pt - 1.0,
            "axes.linewidth": 0.7,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": True,
            "grid.alpha": 0.25,
            "grid.linewidth": 0.5,
            "grid.linestyle": "--",
            "xtick.direction": "out",
            "ytick.direction": "out",
            "legend.frameon": False,
            "pdf.fonttype": 42,  # TrueType fonts (IEEE PDF eXpress / ACM safe)
            "ps.fonttype": 42,
            "savefig.bbox": "tight",
            "savefig.pad_inches": 0.03,
        }
    )


def save_publication_figure(fig: plt.Figure, outdir: Path, stem: str, dpi: int = 300) -> list[Path]:
    outdir.mkdir(parents=True, exist_ok=True)
    saved: list[Path] = []

    pdf_path = outdir / f"{stem}.pdf"
    png_path = outdir / f"{stem}.png"
    fig.savefig(pdf_path)
    fig.savefig(png_path, dpi=dpi)
    saved.extend([pdf_path, png_path])

    # Export native .pgf only when a TeX engine is available for font metrics
    if any(shutil.which(cmd) for cmd in ("xelatex", "pdflatex", "lualatex")):
        pgf_path = outdir / f"{stem}.pgf"
        try:
            fig.savefig(pgf_path)
            saved.append(pgf_path)
        except Exception as exc:  # pragma: no cover
            print(f"[WARN] Skipped .pgf export ({exc}); vector .pdf is ready.")
    else:
        print("[INFO] No local TeX binary found; exported vector .pdf + 300 DPI .png (Overleaf-ready).")

    return saved


def build_demo_figure(width_in: float) -> plt.Figure:
    height_in = width_in * 0.42
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(width_in, height_in), dpi=150)

    # Panel (a): Training validation curve with +/- 1 std band
    epochs = np.arange(0, 51, 5)
    base_mean = 31.2 + 4.3 * (1 - np.exp(-epochs / 18.0))
    base_std = 0.28 * np.exp(-epochs / 45.0) + 0.08
    ours_mean = 32.0 + 6.4 * (1 - np.exp(-epochs / 14.0))
    ours_std = 0.22 * np.exp(-epochs / 45.0) + 0.06

    ax1.plot(epochs, base_mean, "--s", color=OKABE_ITO["gray"], lw=1.3, ms=3.5, label="Baseline")
    ax1.fill_between(epochs, base_mean - base_std, base_mean + base_std, color=OKABE_ITO["gray"], alpha=0.14)
    ax1.plot(epochs, ours_mean, "-o", color=OKABE_ITO["blue"], lw=1.7, ms=4.0, label="Ours")
    ax1.fill_between(epochs, ours_mean - ours_std, ours_mean + ours_std, color=OKABE_ITO["blue"], alpha=0.16)
    ax1.set_title("(a) Validation Convergence", fontweight="bold")
    ax1.set_xlabel("Training Epoch")
    ax1.set_ylabel("PSNR (dB) $\\uparrow$")
    ax1.legend(loc="lower right")

    # Panel (b): Ablation bar comparison
    labels = ["Base", "+Freq", "+Edge", "Full"]
    values = [34.1, 36.2, 37.4, 38.3]
    colors = [OKABE_ITO["gray"], OKABE_ITO["sky"], OKABE_ITO["green"], OKABE_ITO["vermilion"]]
    bars = ax2.bar(labels, values, color=colors, width=0.56, edgecolor="#1E293B", linewidth=0.6)
    ax2.set_ylim(32.0, 39.6)
    ax2.set_title("(b) Module Ablation", fontweight="bold")
    ax2.set_ylabel("PSNR (dB) $\\uparrow$")
    for bar, val in zip(bars, values):
        ax2.text(
            bar.get_x() + bar.get_width() / 2.0,
            val + 0.18,
            f"{val:.1f}",
            ha="center",
            va="bottom",
            fontsize=8,
        )

    fig.tight_layout(w_pad=1.6)
    return fig


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a publication-ready paper figure.")
    parser.add_argument("--outdir", type=Path, default=Path("."), help="Output directory")
    parser.add_argument("--stem", type=str, default="demo_paper_figure", help="Output filename stem")
    parser.add_argument(
        "--venue",
        choices=sorted(VENUE_WIDTHS_IN.keys()),
        default="ieee_double",
        help="Target venue column width",
    )
    args = parser.parse_args()

    apply_paper_style(font_family="serif", base_pt=9.0)
    fig = build_demo_figure(VENUE_WIDTHS_IN[args.venue])
    outputs = save_publication_figure(fig, args.outdir, args.stem)
    plt.close(fig)
    for path in outputs:
        print(f"SAVED: {path.resolve()}")


if __name__ == "__main__":
    main()
