---
name: latex-figures
description: >-
  Generate publication-ready LaTeX academic figures, flowcharts, system and deep-learning
  architecture diagrams (TikZ), statistical data plots (PGFPlots or Matplotlib .pgf/.pdf),
  and camera-ready LaTeX tables/algorithms with automated syntax QA and visual inspection.
  Use whenever the user asks to create, refine, or convert paper figures, architecture
  diagrams, pipeline flowcharts, ablation plots, TikZ/PGFPlots code, or LaTeX visuals
  (論文圖表、流程圖、架構圖、模型結構圖、消融圖、LaTeX/TikZ/PGFPlots 繪圖).
---

# LaTeX Academic Figures & Diagrams (`latex-figures`)

A unified workflow for producing publication-grade LaTeX figures for top venues (CVPR, ICCV, IEEE, NeurIPS, ICML, Nature, theses) with strict typography alignment, clean layout geometry, and automated validation.

## 1. Choose the Right Output Mode First

Select the tool that matches the figure type — do **not** force every figure into raw TikZ:

| Figure Type | Recommended Mode | Deliverable | Reference |
| :--- | :--- | :--- | :--- |
| **System architecture, ML/DL model diagram, method overview** | **TikZ** (`standalone` `.tex` + includable body) | Clean vector `.tex` + `.pdf`/`.png` preview | [tikz-architectures.md](./references/tikz-architectures.md) |
| **Pipeline / algorithm / research flowchart** | **TikZ** (`positioning` + `fit` + `backgrounds`) | `.tex` with relative anchors (zero overlaps) | [tikz-architectures.md](./references/tikz-architectures.md) |
| **Simple data charts (< 500 pts: ablation bars, curves, Pareto)** | **PGFPlots** (`.tex`) | Native LaTeX fonts & math labels | [pgfplots-and-matplotlib.md](./references/pgfplots-and-matplotlib.md) |
| **Complex / dense data plots (heatmaps, violin, 1k+ pts, image grids)** | **Python Matplotlib** (`uv run`) | Synchronized `.pgf` + vector `.pdf` + 300 DPI `.png` | [pgfplots-and-matplotlib.md](./references/pgfplots-and-matplotlib.md) |
| **Experimental results tables & pseudocode** | **`booktabs`** / **`algorithm2e`** (`.tex`) | Ready-to-`\input` `.tex` snippets | [latex-tables-and-algorithms.md](./references/latex-tables-and-algorithms.md) |

> **Design System**: Before choosing colors, widths, or font sizes, read [design-system.md](./references/design-system.md) for venue column widths and colorblind-safe palettes.

## 2. Standard Execution Workflow

Follow these steps in order for every figure request:

### Step 1: Lock Venue, Language & Geometry
Confirm (or infer cleanly from context):
1. **Target venue width**: e.g., IEEE/CVPR single-column (`3.3 in` / `8.4 cm`), double-column (`7.0 in` / `17.8 cm`), NeurIPS/ICLR (`5.5 in` / `14.0 cm`), or thesis (`15 cm`).
2. **Label language**:
   - English only -> `pdflatex` / `xelatex` / `tectonic` compatible.
   - Contains CJK (Traditional/Simplified Chinese, Japanese) -> **must** use `\usepackage{xeCJK}` (or `ctex`) and note `XeLaTeX` compiler requirement (especially for Overleaf).
3. **Truthfulness**: Never invent experimental metrics, tensor dimensions, or module names. When drawing a model or pipeline from a workspace codebase, read the actual source code (`__init__`, `forward`, config, evaluation logs) first.

### Step 2: Author Clean, Publication-Grade Code
- **Top-Venue Visual Discipline (Anti-Dashboard Rule)**:
  - Avoid uniform box-and-arrow walls of text. Represent CNN/FPN/U-Net feature maps as **scaled 3D tensor slabs** (`\tenslab`), add lightweight vector schematic thumbnails (input image, mask slices, edge/tone maps, 2D FFT spectrum icon), and split complex modules into `(a)` overview + `(b)/(c)` detail insets.
  - Use a restrained academic palette (see [design-system.md](./references/design-system.md)) and keep software implementation details (ports, DB filenames, HTTP routes, file sizes in MB) out of academic diagrams; use clean math notation matching the paper text.
  - Design natively to **`18–22 cm`** width for double-column venues so fonts stay crisp without heavy shrinking.
- **For TikZ / PGFPlots**:
  - Start from the matching template in [examples/](./examples/) rather than writing boilerplate from scratch.
  - Always use **relative positioning** (`positioning` library: `right=of ...`, `below=of ...`), named coordinates, `calc`, and `fit` on the `background` layer for grouping boxes. Avoid hardcoded magic `(x, y)` coordinates except for deliberate grid anchors.
  - Define reusable `\tikzset{...}` styles at the top of the picture and semantic color names (`\definecolor{...}`).
  - Deliver a **`standalone` compilable `.tex`** file (plus clearly marked preamble requirements so the user can also `\input{}` or `\includegraphics` the compiled PDF into their main paper).
- **For Python Matplotlib (`.pgf` + `.pdf` + `.png`)**:
  - Start from [examples/plot_paper_figure.py](./examples/plot_paper_figure.py).
  - Match the exact `figsize` in inches to the target venue column width so fonts remain 8–10 pt with **zero scaling distortion** (`\includegraphics[width=\linewidth]` without shrinkage).
  - Always export `.pdf` (vector), `.png` (300 DPI for immediate visual QA), and optionally `.pgf` (native LaTeX font rendering).

### Step 3: Run Automated QA & Compilation
Always run the bundled helper script [scripts/latex_figure_qa.py](./scripts/latex_figure_qa.py) before presenting the figure (replace `<skill-dir>` with the directory containing this `SKILL.md`):

```bash
# Static QA + auto-compile (if a local TeX engine is installed) + render 300 DPI PNG
uv run <skill-dir>/scripts/latex_figure_qa.py path/to/figure.tex
```

For Matplotlib figures, run the Python script via `uv run` so no global Python packages are required:

```powershell
uv run --with matplotlib --with numpy path\to\plot_script.py
```

The QA script automatically handles **two environments**:
1. **Local TeX engine detected** (`tectonic`, `xelatex`, `pdflatex`, or `lualatex`): runs static lint -> compiles `.tex` to `.pdf` -> renders `.pdf` to 300 DPI `.png` via PyMuPDF (`fitz`).
2. **No local TeX engine (Overleaf workflow)**: runs thorough static QA (environment pairing, brace/bracket balance, missing TikZ `;` terminators, missing `\usetikzlibrary`, undefined node anchors, CJK compiler check, `pgfplots` compat check) and emits an Overleaf-ready checklist + `\input` / `\includegraphics` snippet.

### Step 4: Mandatory Visual Inspection Loop (When PNG Preview Exists)
Whenever a `.png` preview is produced (either from local TeX compilation or Matplotlib):
1. Open the `.png` using `read_file` and inspect it visually.
2. Check all 6 visual gates:
   - **No overlaps**: text never touches borders, arrows never cut through labels.
   - **No clipping**: edges, arrowheads, subscripts, and legends sit inside margins.
   - **Legible typography**: labels stay readable at final print column width (no microscopic text).
   - **Clean alignment**: sibling boxes share baselines/centers; orthogonal edges (`-|`, `|-`) stay crisp.
   - **Visual hierarchy**: clear flow direction (left-to-right or top-to-bottom), muted container fills, high-contrast foreground text.
   - **Grayscale & colorblind safety**: curves/groups stay distinguishable via line style, marker shape, or luminance.
3. If any issue is found, fix the source, re-run QA/render, and re-inspect before delivering.

### Step 5: Deliver Clear Integration Instructions
In the final reply to the user, provide:
- Clickable links to all generated files (`.tex`, `.py`, `.pdf`, `.pgf`, `.png`).
- Exact required `\usepackage{...}` and `\usetikzlibrary{...}` lines (or exact `\includegraphics` / `\input` snippet for their main paper).
- QA summary (static checks passed, compilation status, and visual QA findings if rendered).

## 3. Quick Links to Bundled Assets

- **Design System & Venue Widths**: [references/design-system.md](./references/design-system.md)
- **TikZ Architectures & Flowcharts**: [references/tikz-architectures.md](./references/tikz-architectures.md)
- **PGFPlots & Matplotlib Guide**: [references/pgfplots-and-matplotlib.md](./references/pgfplots-and-matplotlib.md)
- **LaTeX Tables & Algorithms**: [references/latex-tables-and-algorithms.md](./references/latex-tables-and-algorithms.md)
- **Starter Templates**:
  - [examples/method_architecture.tex](./examples/method_architecture.tex)
  - [examples/pipeline_flowchart.tex](./examples/pipeline_flowchart.tex)
  - [examples/ablation_pgfplots.tex](./examples/ablation_pgfplots.tex)
  - [examples/plot_paper_figure.py](./examples/plot_paper_figure.py)
- **Classic Architecture Showcase (`examples/classics/`, Simple → Complex)**:
  - [classic_01_resnet.tex](./examples/classics/classic_01_resnet.tex) (Simple: ResNet Basic & Bottleneck)
  - [classic_02_unet.tex](./examples/classics/classic_02_unet.tex) (Medium: U-Net 3D Multi-Scale Encoder–Decoder)
  - [classic_03_transformer.tex](./examples/classics/classic_03_transformer.tex) (Medium-Complex: Transformer + Attention Insets)
  - [classic_04_latent_diffusion.tex](./examples/classics/classic_04_latent_diffusion.tex) (Complex: Latent Diffusion Model / Stable Diffusion)
  - [classics_showcase.pdf](./examples/classics/classics_showcase.pdf) (2-page compiled showcase gallery)
- **QA & Compile Helper**: [scripts/latex_figure_qa.py](./scripts/latex_figure_qa.py)
