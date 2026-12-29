# Data Plots Reference: PGFPlots vs. Matplotlib (`.pgf` / `.pdf`)

## 1. Decision Guide: Which Backend to Use?

| Scenario | Use **PGFPlots (`.tex`)** | Use **Python Matplotlib (`uv run`)** |
| :--- | :---: | :---: |
| Bar charts, ablation tables-as-bars, grouped bars (< 50 bars) | Best choice | Good |
| Training / Pareto / scaling curves (< 300 points per series) | Best choice | Good |
| Dense curves (> 1,000 points), scatter clouds, KDE / violin plots | Avoid (slow TeX memory) | **Best choice** |
| Heatmaps, confusion matrices, attention maps, visual image grids | Avoid | **Best choice** |
| Complex error bands (`fill_between`), broken axes, multi-panel 2x4 layouts | Possible, verbose | **Best choice** |
| User explicitly wants pure editable `.tex` source for Overleaf | **Best choice** | Export `.pgf` + `.pdf` |

---

## 2. PGFPlots Best Practices (Pure LaTeX)

1. Always declare `\pgfplotsset{compat=1.18}` (or `1.17` if targeting older TeX Live).
2. Use `groupplots` (`\usepgfplotslibrary{groupplots}`) for multi-subplot figures so axes align automatically and share a single top legend.
3. Remove chart junk:
   - `axis lines*=left` (hides top & right spines cleanly)
   - `ymajorgrids=true`, `grid style={dashed, black!12}`
   - `tick align=outside`
4. Keep legends compact above the plot:
   ```latex
   legend style={
     at={(0.5, 1.04)}, anchor=south,
     legend columns=-1,
     draw=none, fill=none,
     /tikz/every even column/.append style={column sep=6pt}
   }
   ```
5. For grouped bar charts, always include `enlarge x limits=0.22`, `bar width=9pt`, and `nodes near coords` with `font=\tiny` only when bars are not crowded.
6. Set `width` and `height` explicitly in `cm` or `in` to match the target venue column width (see [design-system.md](./design-system.md)).

---

## 3. Matplotlib Publication Pipeline (`.pdf` + `.pgf` + 300 DPI `.png`)

When using Python Matplotlib via `uv run --with matplotlib --with numpy`:

### Exact `rcParams` for IEEE / CVPR / NeurIPS Look
```python
import matplotlib as mpl
import matplotlib.pyplot as plt

def apply_paper_style(font_family: str = "serif", base_pt: float = 9.0) -> None:
    mpl.rcParams.update({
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
        "pdf.fonttype": 42,   # Embed TrueType fonts (required by IEEE / ACM PDF checks!)
        "ps.fonttype": 42,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.03,
    })
```

> **Critical IEEE / CVPR Compliance Rule**: Always set `pdf.fonttype = 42` and `ps.fonttype = 42`. Without this, Matplotlib emits Type 3 bitmap fonts that fail IEEE PDF eXpress and ACM submission validators.

### Exporting `.pgf` Safely (Even Without Local TeX Installed)
Matplotlib can write `.pgf` files only if `pdflatex`/`xelatex` is present for measuring text metrics; if no local TeX compiler is installed, `fig.savefig("out.pgf")` raises an error.
Therefore, always wrap `.pgf` export in a graceful fallback:
1. Always save **vector `.pdf`** (universally accepted by Overleaf & LaTeX via `\includegraphics[width=\linewidth]{fig.pdf}`).
2. Always save **300 DPI `.png`** (used for immediate visual QA via `read_file`, plus Word/Slides).
3. Attempt `.pgf` export only when a TeX engine (`pdflatex`/`xelatex`/`lualatex`) is on `PATH`; otherwise log a clear note and deliver the vector `.pdf` + `.png`.

### Common Visual Pitfalls to Check in PNG Preview
- **Truncated y-axis without callout**: Fine for high-accuracy curves (e.g., PSNR 32–38 dB), but **never** truncate bar charts away from 0 unless explicitly marked with a broken-axis symbol.
- **Legend covering data**: Place legend outside top (`bbox_to_anchor=(0.5, 1.15)`) or in a guaranteed empty corner.
- **Overlapping tick labels**: Rotate long category names (`rotation=20, ha="right"`) or abbreviate with definitions in caption.
- **Multiple subplots**: Label panels `(a)`, `(b)`, `(c)` consistently in bold at the same relative anchor.
