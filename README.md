# latex-figures-skill

> **Publication-ready LaTeX/TikZ architecture diagrams, flowcharts, and PGFPlots/Matplotlib paper figures for AI coding agents — with automated syntax QA and compile-to-PNG visual inspection.**

[English](README.md) | [繁體中文](README.zh-TW.md)

[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-2E5E94)](skills/latex-figures/SKILL.md)
[![Version](https://img.shields.io/badge/Version-v1.2.0-614E91)](plugin.json)
[![LaTeX / TikZ](https://img.shields.io/badge/LaTeX-TikZ%20%7C%20PGFPlots-2C6E58)](skills/latex-figures/examples/)
[![License: MIT](https://img.shields.io/badge/License-MIT-B55231.svg)](LICENSE)

`latex-figures-skill` turns AI coding agents (**Antigravity**, **Claude Code**, **Cursor**, **Codex**, and any tool supporting the open `SKILL.md` standard) into disciplined academic figure designers for top venues (**CVPR, ICCV, NeurIPS, ICML, IEEE, Nature, and theses**).

Instead of generating cluttered box-and-arrow slides or broken TikZ code with overlapping labels, this skill enforces:
- **4 Drop-In Visual Style Presets (`v1.2.0`)**: Instant zero-rewrite semantic token switching (`ac*`) across **`morandi-academic`** (default restrained 3–4 hues), **`single-accent`** (90% monochrome + 1 focal highlight hue with peer-reservation discipline), **`classic-mono`** (100% print-safe grayscale with 4 luminance tiers + stroke contrast), and **`high-contrast`** (slides & posters).
- **Visual Semantics Blueprint (`Step 1.5`) & 7 Model-Family Visual Primitives (`v1.1.1`)**: Explicitly maps 6 visual semantics — data axes, weight sharing/cloning, temporal/block unrolling, segmented feature concatenation & trapezoid projections, frozen vs. trainable bridges, and **column-order planarity / repeat-scope closure** — onto domain primitives (scaled 3D tensor slabs, tilted 1-hop/2-hop graph planes, dual-rail GRU circuits, shifted-window grids, colored query strips, binary attention masks, gated SSM tracks) while explicitly forbidding uniform horizontal box-chains.
- **15 Top-Venue Layout, Topology & Routing Invariants (`v1.1.1`)**: Enforces fit-everything framing, background-layer container draw order, relative inter-panel corridors, foreground gutter callouts, single-baseline alignment, port-exclusive operators, silent single-sample notation, graphic swatch legends, **zero cross-tower wire slicing (Column-Order Planarity)**, **repeat-block residual closure (`+` inside `×L`)**, and **dimensional operator precision (`\odot` vs. `1→N` `\otimes` vs. `\Sigma_N`)** within native `18–22 cm` double-column geometry.
- **Right Backend for Each Figure**: Pure **TikZ** for architectures/flowcharts, **PGFPlots** for compact native plots, **Matplotlib (`uv run`)** with Type-42 TrueType fonts (`.pdf` + `.png` + `.pgf`) for dense statistical plots, plus `booktabs` tables & `algorithm2e` pseudocode.
- **Automated Syntax QA + 7-Gate Visual Inspection Loop**: Bundled [`latex_figure_qa.py`](skills/latex-figures/scripts/latex_figure_qa.py) checks delimiters, missing TikZ `;` terminators, undeclared `\usetikzlibrary` dependencies, `fit=` / `calc` pitfalls, CJK `xeCJK` requirements, leaked meta-text, cramped exponent fractions, and explicit batch axes — then compiles with local **Tectonic / XeLaTeX / pdfLaTeX** and renders **300 DPI PNGs** verified against 7 visual gates including **Gate 7 (De-Texted Readability & Mechanism Fidelity)**.

---

## Showcase Gallery (7 Classic Architectures: Simple → Complex)

Every figure below is 100% pure LaTeX/TikZ or Python Matplotlib generated and verified through this skill's compile-and-inspect loop. See [`classics_showcase.pdf`](skills/latex-figures/examples/classics/classics_showcase.pdf) for the compiled 4-page PDF gallery covering all 7 architectures.

### Level 1 (Simple): ResNet Basic & Bottleneck Blocks *(He et al., CVPR 2016)*
[`classic_01_resnet.tex`](skills/latex-figures/examples/classics/classic_01_resnet.tex)

<p align="center">
  <img src="assets/classic_01_resnet.png" alt="ResNet Residual & Bottleneck Blocks" width="76%">
</p>

### Level 2 (Medium): U-Net 3D Multi-Scale Encoder–Decoder *(Ronneberger et al., MICCAI 2015)*
[`classic_02_unet.tex`](skills/latex-figures/examples/classics/classic_02_unet.tex)

<p align="center">
  <img src="assets/classic_02_unet.png" alt="U-Net 3D Architecture" width="96%">
</p>

### Level 3 (Medium-Complex): Transformer Architecture + Attention Insets *(Vaswani et al., NeurIPS 2017)*
[`classic_03_transformer.tex`](skills/latex-figures/examples/classics/classic_03_transformer.tex)

<p align="center">
  <img src="assets/classic_03_transformer.png" alt="Transformer Architecture" width="96%">
</p>

### Level 4 (Complex): Latent Diffusion Model *(Rombach et al., CVPR 2022)*
[`classic_04_latent_diffusion.tex`](skills/latex-figures/examples/classics/classic_04_latent_diffusion.tex)

<p align="center">
  <img src="assets/classic_04_latent_diffusion.png" alt="Latent Diffusion Model Architecture" width="98%">
</p>

### Level 5 (Complex — Spatio-Temporal GNN + RNN): T-GCN *(Zhao et al., IEEE T-ITS 2019)*
[`classic_05_tgcn_spatiotemporal.tex`](skills/latex-figures/examples/classics/classic_05_tgcn_spatiotemporal.tex)

<p align="center">
  <img src="assets/classic_05_tgcn_spatiotemporal.png" alt="T-GCN Spatio-Temporal GNN + GRU Architecture" width="98%">
</p>

### Level 6 (Complex — Hierarchical Vision Transformer): Swin Transformer *(Liu et al., ICCV 2021 Best Paper)*
[`classic_06_swin_transformer.tex`](skills/latex-figures/examples/classics/classic_06_swin_transformer.tex)

<p align="center">
  <img src="assets/classic_06_swin_transformer.png" alt="Swin Transformer Hierarchical ViT and Shifted Windows" width="98%">
</p>

### Level 7 (Complex — Multimodal VLM): BLIP-2 *(Li et al., ICML 2023)*
[`classic_07_blip2_multimodal.tex`](skills/latex-figures/examples/classics/classic_07_blip2_multimodal.tex)

<p align="center">
  <img src="assets/classic_07_blip2_multimodal.png" alt="BLIP-2 Frozen ViT, Q-Former, and Frozen LLM Architecture" width="98%">
</p>

### Statistical Data Plots (Matplotlib Type-42 Vector PDF + 300 DPI PNG + PGF)
[`plot_paper_figure.py`](skills/latex-figures/examples/plot_paper_figure.py) & [`ablation_pgfplots.tex`](skills/latex-figures/examples/ablation_pgfplots.tex)

<p align="center">
  <img src="assets/demo_paper_figure.png" alt="Publication Data Plot Demo" width="92%">
</p>

---

## Installation

### Option A — Google Antigravity (Global Skill or Plugin)

**As a Global Skill (works across all workspaces):**
```bash
git clone https://github.com/kk98033/latex-figures-skill.git
# macOS / Linux
mkdir -p ~/.gemini/config/skills
cp -r latex-figures-skill/skills/latex-figures ~/.gemini/config/skills/

# Windows (PowerShell)
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.gemini\config\skills" | Out-Null
Copy-Item -Recurse -Force ".\latex-figures-skill\skills\latex-figures" "$env:USERPROFILE\.gemini\config\skills\"
```

**As an Antigravity Plugin (uses root `plugin.json`):**
```bash
# Copy the whole repo into ~/.gemini/config/plugins/latex-figures-skill/
```

**Project-Scoped (shared with teammates via Git):**
Copy `skills/latex-figures/` into `.agents/skills/latex-figures/` at your project root.

### Option B — Claude Code / Cursor / Codex (Open `SKILL.md` Standard)

```bash
# Claude Code (global)
mkdir -p ~/.claude/skills
cp -r latex-figures-skill/skills/latex-figures ~/.claude/skills/

# Project-scoped (.claude/skills/ or .cursor/skills/)
cp -r latex-figures-skill/skills/latex-figures .claude/skills/
```

---

## Prerequisites & Local Auto-Compile Setup

1. **[`uv`](https://docs.astral.sh/uv/)** (recommended): Automatically provisions isolated Python environments for `latex_figure_qa.py` (`pymupdf`) and Matplotlib plots (`matplotlib`, `numpy`) with zero global pip pollution.
2. **Optional Local TeX Engine (Enables Automatic Visual QA Loop)**:
   - Without a local TeX compiler, `latex_figure_qa.py` still runs full static syntax/library/pitfall QA so your `.tex` compiles cleanly on **Overleaf**.
   - To enable **local `.tex` → `.pdf` → 300 DPI `.png` visual self-inspection**, install lightweight single-binary **[Tectonic](https://tectonic-typesetting.github.io/)** (or TeX Live / MiKTeX):
     - **macOS**: `brew install tectonic`
     - **Linux**: `curl --proto '=https' --tlsv1.2 -fsSL https://drop-sh.fullyjustified.net | sh`
     - **Windows**: Download `tectonic-*-x86_64-pc-windows-msvc.zip` from [Tectonic Releases](https://github.com/tectonic-typesetting/tectonic/releases) and place `tectonic.exe` in `%USERPROFILE%\.local\bin\` (or any directory on `PATH`).

Verify your local setup anytime:
```bash
uv run skills/latex-figures/scripts/latex_figure_qa.py --check-env
```

---

## Example Prompts

Once installed, simply ask your agent in English or Chinese:

- *"Read `models/my_net.py` and generate a CVPR double-column LaTeX/TikZ architecture diagram with 3D feature slabs and a zoom-in inset for the attention block."*
- *"Plot our ablation results in `eval_logs.json` as a 2-panel IEEE-width publication figure (vector PDF + 300 DPI PNG) using the Okabe-Ito palette."*
- *"Convert this end-to-end training & inference pipeline into a publication-grade LaTeX method overview figure with visual progression thumbnails."*
- *"Format our benchmark comparison CSV into a camera-ready `booktabs` LaTeX table with bold best / underlined second-best metrics."*

---

## Repository Structure

```text
latex-figures-skill/
├── plugin.json                                   # Antigravity plugin manifest
├── README.md / README.zh-TW.md                   # Documentation (EN / ZH-TW)
├── LICENSE                                       # MIT License
├── assets/                                       # High-DPI preview PNGs for README
└── skills/
    └── latex-figures/
        ├── SKILL.md                              # Core workflow, Step 1.5 blueprint & 7 visual gates
        ├── references/
        │   ├── design-system.md                  # Venue widths, 4 style presets & 15 layout/topology invariants
        │   ├── tikz-architectures.md             # 7 model-family visual primitives & macros
        │   ├── pgfplots-and-matplotlib.md        # PGFPlots vs. Matplotlib Type-42 PDF/PGF guide
        │   └── latex-tables-and-algorithms.md    # booktabs & algorithm2e standards
        ├── examples/
        │   ├── method_architecture.tex           # Starter: 3D slabs + dual-branch + segmented concat
        │   ├── pipeline_flowchart.tex            # Starter: multi-stage flowchart with fallback
        │   ├── ablation_pgfplots.tex             # Starter: 2-panel pure PGFPlots figure
        │   ├── plot_paper_figure.py              # Starter: uv-runnable Matplotlib paper plot
        │   └── classics/                         # 7 verified classic architectures + 4-page showcase PDF
        └── scripts/
            └── latex_figure_qa.py                # Static QA + TeX compile + PyMuPDF 300 DPI render
```

---

## License

MIT License — free for academic, personal, and commercial use. See [LICENSE](LICENSE).
