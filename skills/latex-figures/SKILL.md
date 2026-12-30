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

### Step 1: Lock Venue, Language, Style Preset & Geometry
Confirm (or infer cleanly from context):
1. **Target venue width**: e.g., IEEE/CVPR single-column (`3.3 in` / `8.4 cm`), double-column (`7.0 in` / `17.8 cm`), NeurIPS/ICLR (`5.5 in` / `14.0 cm`), or thesis (`15 cm`).
2. **Label language**:
   - English only -> `pdflatex` / `xelatex` / `tectonic` compatible.
   - Contains CJK (Traditional/Simplified Chinese, Japanese) -> **must** use `\usepackage{xeCJK}` (or `ctex`) and note `XeLaTeX` compiler requirement (especially for Overleaf).
3. **Visual Style Preset** (drop-in semantic token swap — see [design-system.md](./references/design-system.md) Section 2A):
   - **`morandi-academic` (Default)**: Restrained 3–4 muted Morandi hues (CVPR / NeurIPS / ICML digital PDFs).
   - **`single-accent`**: 90% neutral black/white/slate + **1 refined accent hue** (crimson or navy) strictly for the novel/highlighted component (classic Swin / ControlNet / IEEE Trans look — use when the user asks for 「少一點顏色／傳統一點／單重點色／簡潔經典」).
   - **`classic-mono`**: 100% pure grayscale / black-and-white using 4 luminance tiers + stroke weight/dash styles (print-first IEEE, Springer, traditional theses — use when the user asks for 「黑白／單色／純灰階／傳統黑白論文風」).
   - **`high-contrast`**: Crisper saturated semantic hues (Beamer slides, posters, or dense multimodal diagrams).
4. **Truthfulness**: Never invent experimental metrics, tensor dimensions, or module names. When drawing a model or pipeline from a workspace codebase, read the actual source code (`__init__`, `forward`, config, evaluation logs) first.

### Step 1.5: Visual Semantics Blueprint (Before Writing Any TikZ)
Before authoring any architecture diagram, explicitly map the model's core mechanisms onto **6 visual semantics** (pick all that apply):
1. **Data Axes**: Map spatial grids (`H×W`), graph topologies (`G=(V,E)`), temporal sequences (`t-k ... t`), channel depth, or multimodal streams onto distinct geometric primitives rather than identical rectangles.
2. **Weight Sharing & Cloning**: Show shared or cloned parameters with an explicit visual indicator (e.g., a T-fork dotted bracket across unrolled steps, stacked identical cards, or dotted `Clone` arrows bridging locked and trainable copies), never prose alone.
3. **Unrolling vs. Stacking**: Unroll recurrent steps (`RNN` / `LSTM` / `GRU` / `T-GCN`) or paired blocks (`Block l`, `Block l+1` for `W-MSA` + `SW-MSA`) whenever cross-step or cross-layer interaction is central to the method.
4. **Tensor Reshaping, Concatenation & Token Bridging**: Depict feature/node concatenation as **segmented bars** (e.g., `4×32 → 128`), spatial downsampling as **scaled 3D tensor slabs** (`\tenslab`), linear channel expansion/contraction as **trapezoids** (`D → ED → D`), and multimodal/prompt tokens as persistent colored **query strips** (`[Queries] + [Prefix]`).
5. **Frozen vs. Trainable & Paradigm Lanes**: Dual-code frozen backbones (cool ice-blue `acFrozenFill` + `\snowflake` icon) against trainable bridges (warm cream `acTrainFill`), and separate mutually exclusive inference paradigms into labeled lanes divided by a dashed rule.
6. **Column-Order Planarity & Repeat-Scope Closure**: Before assigning left-to-right column positions for multi-tower or multi-branch architectures, check producer→consumer adjacency so **shared consumers sit adjacent to both producers** (e.g., `[Locked Enc] | [Locked Dec] | [Condition Copy]` or `[Unified U-Net] | [Side Branch]`) with **zero cross-tower wire slicing** through unrelated towers. For any repeated block (`×N` / `×L`), ensure the dashed repeat container encloses its internal residual `+` and normalization layers.

### Step 2: Author Clean, Publication-Grade Code
- **Top-Venue Visual Discipline (Anti-Dashboard & No Uniform Box-Chain Rule)**:
  - **NEVER fall back to a uniform horizontal box-chain** (`[Box A] -> [Box B] -> [Box C] -> [Box D]`) for neural architectures. Select domain-specific visual primitives from the **7 model families** in [references/tikz-architectures.md](./references/tikz-architectures.md) and verified references in [examples/classics/](./examples/classics/).
  - Represent CNN/FPN/U-Net/Hierarchical-ViT feature maps as **scaled 3D tensor slabs** (`\tenslab`), add lightweight vector schematic thumbnails (input image, patch grid, graph snapshots, attention masks), and split complex modules into `(a)` macro overview + `(b)/(c)` mechanism insets.
  - **Silent Batch-Axis Omission & Zero Meta-Text Leakage**: Omit the batch axis `B` in architecture figures (standard single-sample paper notation: e.g., $C{\times}H{\times}W$ or $N{\times}P$, never $B{\times}C{\times}H{\times}W$). Apply this convention **silently** — NEVER print `(Batch axis omitted)` or internal draft/experiment tags (`V3.1`, `V3.2`) inside the figure.
  - Use a restrained academic palette and enforce all **15 layout, geometry & routing invariants** in [design-system.md](./references/design-system.md). Keep software implementation details (ports, DB filenames, HTTP routes, file sizes in MB) out of academic diagrams; use clean math notation matching the paper text.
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
2. Check all **7 visual gates**:
   - **Gate 1 — No overlaps**: text never touches borders, arrows never cut through labels or panel titles.
   - **Gate 2 — No clipping**: edges, arrowheads, subscripts, equations, and legends sit cleanly inside `fit` frames and page margins.
   - **Gate 3 — Legible typography**: labels stay readable at final print column width (no microscopic text, no stacked `\frac` inside superscripts, no leaked meta-notes).
   - **Gate 4 — Clean alignment**: sibling boxes, stages, and dimension rows share baselines/centers; orthogonal edges (`-|`, `|-`) and port-exclusive circuits stay crisp.
   - **Gate 5 — Visual hierarchy**: clear flow direction (left-to-right or top-to-bottom), muted container fills rendered before inner frames, high-contrast foreground text.
   - **Gate 6 — Grayscale & colorblind safety**: curves/groups and frozen/trainable states stay distinguishable via icons, line styles, marker shapes, or luminance.
   - **Gate 7 — De-Texted Readability & Mechanism Fidelity**: mentally hide all text labels — if only uniform rectangles and arrows remain, **FAIL** and redesign using domain visual primitives (3D slabs, graph planes, shifted windows, segmented bars, query strips, binary masks, expanding/contracting trapezoids). Also verify:
     - **Zero dead-end outputs** and **wire-by-wire equation completeness** (every term in displayed gate/attention equations has an explicit incoming wire).
     - **Zero cross-tower wire slicing** (no multi-scale skip or injection bus cuts straight across an unrelated middle tower).
     - **Repeat-block residual closure** (any repeated `×N`/`×L` Pre-Norm/Post-Norm container encloses its `+` residual junction inside it).
     - **Operator dimensional precision** (`\odot` reserved for same-shape element-wise product; distinguish broadcast/fan-out `\otimes` or `1→N` lanes from state/axis contraction `\langle\cdot,\cdot\rangle` / `\Sigma_N`).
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
- **Classic Architecture Showcase (`examples/classics/`, 7 Models: Simple → Complex)**:
  - [classic_01_resnet.tex](./examples/classics/classic_01_resnet.tex) (Level 1 — Simple: ResNet Basic & Bottleneck Blocks)
  - [classic_02_unet.tex](./examples/classics/classic_02_unet.tex) (Level 2 — Medium: U-Net 3D Multi-Scale Encoder–Decoder)
  - [classic_03_transformer.tex](./examples/classics/classic_03_transformer.tex) (Level 3 — Medium-Complex: Transformer + Attention Insets)
  - [classic_04_latent_diffusion.tex](./examples/classics/classic_04_latent_diffusion.tex) (Level 4 — Complex: Latent Diffusion Model / Stable Diffusion)
  - [classic_05_tgcn_spatiotemporal.tex](./examples/classics/classic_05_tgcn_spatiotemporal.tex) (Level 5 — Complex Spatio-Temporal: T-GCN Unrolled GNN + GRU Circuit)
  - [classic_06_swin_transformer.tex](./examples/classics/classic_06_swin_transformer.tex) (Level 6 — Complex Hierarchical ViT: Swin Transformer + Shifted Windows)
  - [classic_07_blip2_multimodal.tex](./examples/classics/classic_07_blip2_multimodal.tex) (Level 7 — Complex Multimodal VLM: BLIP-2 Frozen ViT + Q-Former + Frozen LLMs)
  - [classics_showcase.pdf](./examples/classics/classics_showcase.pdf) (4-page compiled showcase gallery of all 7 architectures)
- **QA & Compile Helper**: [scripts/latex_figure_qa.py](./scripts/latex_figure_qa.py)
