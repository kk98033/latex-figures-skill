# Publication Design System for LaTeX Figures

Use these exact physical dimensions, palettes, and typography standards so figures match top academic venues without post-hoc shrinking.

---

## 1. Standard Venue Dimensions

Never draw an oversized canvas and rely on `\resizebox{\linewidth}{!}` — that shrinks fonts unevenly across figures. Design directly to the target print width:

| Venue / Format | Single Column Width | Full / Double Column Width | Target Figure Font Size |
| :--- | :--- | :--- | :--- |
| **CVPR / ICCV / ECCV / IEEE Trans** | `3.25 in` (`8.25 cm`) | `6.875 in` (`17.46 cm`) | `8 pt` – `9 pt` (`\footnotesize` / `\small`) |
| **NeurIPS / ICLR** | — (single-column layout) | `5.5 in` (`13.97 cm`) | `9 pt` – `10 pt` |
| **ICML / AAAI / ACL** | `3.25 in` (`8.25 cm`) | `6.75 in` (`17.15 cm`) | `8 pt` – `9 pt` |
| **Nature / Science** | `89 mm` (`3.50 in`) | `183 mm` (`7.20 in`) | `7 pt` – `8 pt` (sans-serif) |
| **Master's / PhD Thesis (A4)** | — | `15.0 cm` (`5.90 in`) | `9 pt` – `10 pt` |
| **Beamer Slide (16:9)** | — | `14.5 cm` (`5.70 in`) | `10 pt` – `12 pt` |

---

## 2. Color Palettes (Colorblind-Safe & Grayscale-Safe)

### A. Top-Venue Restrained Academic Palette (CVPR / NeurIPS / TPAMI)
Avoid garish 6-color Tailwind dashboard cards. Use a calm neutral paper canvas (`#F7F8FA` containers, `#2B3440` charcoal ink, `0.6pt` fine strokes) and **at most 3–4 muted semantic hues**:

```latex
% Restrained publication palette (muted fill + refined darker stroke)
\definecolor{acInk}{HTML}{232B35}        % Primary dark charcoal text & strokes
\definecolor{acMuted}{HTML}{5A6577}      % Secondary labels & tensor dimensions
\definecolor{acPaper}{HTML}{F7F8FA}      % Subtle outer stage / inset fill
\definecolor{acBorder}{HTML}{AEB7C4}     % Dashed container border
\definecolor{acSteelFill}{HTML}{E6EFF8}  \definecolor{acSteelEdge}{HTML}{336599}   % Primary proposed / core
\definecolor{acSageFill}{HTML}{E7F3EE}   \definecolor{acSageEdge}{HTML}{2F735E}    % Auxiliary / structure / backbone
\definecolor{acCoralFill}{HTML}{FBECE6}  \definecolor{acCoralEdge}{HTML}{B85432}   % Highlight / novel gate / guard
\definecolor{acLavFill}{HTML}{EFEBF8}    \definecolor{acLavEdge}{HTML}{655296}     % Spectral / attention / DAG
\definecolor{acSandFill}{HTML}{FAF4E4}   \definecolor{acSandEdge}{HTML}{9E7628}    % Training-only / supervision
```

**Anti-Dashboard Academic Rules**:
1. **No box-and-arrow walls of text**: Represent CNN/FPN/U-Net feature maps as **scaled 3D tensor slabs** (`height` encodes spatial resolution, `thickness` encodes channel depth), and include small schematic thumbnails (input image, mask slices, edge/tone maps, 2D FFT spectrum icon) so reviewers understand the method in 2 seconds.
2. **Pure mathematical & methodological labels**: Keep software engineering details (ports, database filenames, HTTP routes, file sizes in MB, licenses) out of architecture figures — those belong in Implementation Details / Tables. Use consistent math symbols ($\mathbf{I}, \mathbf{M}_w, \mathbf{P}_2{\dots}\mathbf{P}_5, \mathcal{F}_{2\text{D}}, \mathcal{L}_{\text{FFL}}$).
3. **Native figure width (`18–22 cm` for double-column)**: Never let a standalone diagram sprawl to `35+ cm` wide, or fonts shrink below 5 pt when scaled to `\textwidth`.
4. **Structured sub-panels**: Label main architecture `(a)` and zoom-in module mechanics `(b)`, `(c)`.

### B. Okabe-Ito Palette for Data Plots (PGFPlots & Matplotlib)
Standard colorblind-safe palette for curves, bars, and scatter groups:

| Role | Name | Hex | Suggested Line / Marker Pairing |
| :--- | :--- | :--- | :--- |
| **Ours (primary)** | Vermilion / Blue | `#0072B2` (Blue) or `#D55E00` (Vermilion) | Solid (`-`), Circle (`o`) / Star (`*`), bold width `1.8pt` |
| **Baseline 1** | Orange | `#E69F00` | Dashed (`--`), Square (`s`) |
| **Baseline 2** | Bluish Green | `#009E73` | Dash-dot (`-.`), Triangle (`^`) |
| **Baseline 3** | Reddish Purple | `#CC79A7` | Dotted (`:`), Diamond (`d`) |
| **Baseline 4** | Sky Blue | `#56B4E9` | Loosely dashed, Inverted triangle (`v`) |
| **Reference / GT** | Charcoal Gray | `#4D4D4D` | Thin dashed (`0.9pt`), no marker |

> Always pair color with **marker shape or line dash pattern** so figures remain legible in monochrome PDF prints.

---

## 3. Line Weights, Corners & Spacing Rules

| Element | TikZ Value | Matplotlib Value |
| :--- | :--- | :--- |
| **Primary dataflow arrow** | `line width=0.9pt, -{Stealth[length=2.2mm, width=1.5mm]}` | `lw=1.5` |
| **Skip / residual / auxiliary edge** | `line width=0.75pt, densely dashed, color=cSlateEdge` | `lw=1.1, ls='--'` |
| **Module box border** | `line width=0.75pt, rounded corners=2.5pt` | `lw=0.8` |
| **Outer stage container** | `line width=0.65pt, dashed, rounded corners=4pt, inner sep=7pt` | — |
| **Plot gridlines** | `major grid style={draw=black!10, line width=0.4pt}` | `alpha=0.25, lw=0.5` |
| **Axis frame / spines** | `axis line style={draw=black!75, line width=0.6pt}` | top & right spines OFF, left/bottom `0.7pt` |

---

## 4. Typography & Anti-Clutter Rules

1. **Font consistency**:
   - In TikZ/PGFPlots, use `\sffamily` inside architecture diagrams for crisp block labels, while keeping math expressions in standard `$...$` mode (`$x \in \mathbb{R}^{H\times W\times 3}$`).
   - In Matplotlib, match the paper font (`Times New Roman` / `STIX` for IEEE/CVPR, or `DejaVu Sans` / `Helvetica` for Nature) or export `.pgf` to inherit LaTeX fonts directly.
2. **Information density**:
   - Keep node text to **1–3 short lines** (`align=center`). Put verbose prose in the figure caption, not inside boxes.
   - Show tensor shapes in muted smaller text (`\scriptsize\textcolor{cSlateEdge}{$C{\times}H{\times}W$}`) on arrows or below module titles.
3. **Never let arrows cross boxes**:
   - Route skip connections cleanly above or below using explicit orthogonal waypoints: `(a.north) -- ++(0, 0.55) -| (b.north)`.
4. **White space**:
   - Maintain consistent `node distance=8mm and 11mm` (vertical and horizontal) so rows and columns align on an invisible grid.
5. **CJK Support**:
   - Whenever any label contains Chinese/Japanese/Korean characters, add `\usepackage{xeCJK}` and choose a clean system font (e.g., `\setCJKmainfont{Noto Sans CJK TC}` or `Microsoft JhengHei` on Windows; Overleaf supports `Noto Sans CJK TC` / `FandolSong` under XeLaTeX).
