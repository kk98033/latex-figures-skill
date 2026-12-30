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
% Frozen vs. Trainable semantic tokens (Multimodal / Foundation Models)
\definecolor{acFrozenFill}{HTML}{D8E7F6} \definecolor{acFrozenEdge}{HTML}{2B5C8F}  % Cool ice-blue = Frozen backbone (+ snowflake icon)
\definecolor{acTrainFill}{HTML}{FAF1DA}  \definecolor{acTrainEdge}{HTML}{B27B22}   % Warm cream = Trainable bridge / adapter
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

---

## 5. Layout, Geometry & Routing Invariants (Benchmarked Against Top-Venue Papers)

Enforce these 15 engineering invariants on every TikZ architecture diagram to guarantee zero visual regressions and topological accuracy at camera-ready resolution:

1. **Fit-Everything Rule**: Name every floating dimension tag, equation line, and sub-caption node (`(dim0)`, `(gcn_eq)`, `(unroll_lbl)`) and explicitly list it inside `fit={(...)}` so container frames never slice through annotations.
2. **Background-Layer Draw Order**: Inside `\begin{scope}[on background layer]`, ALWAYS draw outer `panel` / `inset` containers **BEFORE** inner dashed stage or block frames (`stbox1..4`, `blk_l`, `msk_card`). Otherwise the outer container's `fill=acPaper` paints over and erases inner borders.
3. **Relative Inter-Panel Corridors**: Position global legends and vertically stacked stages relative to existing panel anchors (`$(p1.north west)+(0, 0.72)$` or `below=... of p1.south`), never brittle hardcoded `y` coordinates that collide when panel titles or content expand.
4. **Narrow-Gap Dimension Rule (`< 1.8 cm`)**: When horizontal spacing between adjacent modules is narrower than `1.8 cm`, NEVER squeeze wide multi-factor dimensions (e.g., `\frac{H}{4}\times\frac{W}{4}\times 48`) directly on the short connecting arrow. Elevate them onto a shared top baseline with thin vertical leader lines (`draw=acBorder`).
5. **Foreground Gutter Callouts**: Route dotted zoom-in callout lines on the **foreground layer** through empty inter-panel horizontal/vertical corridors (`(stbox3.south) |- (pc.west |- 0,-0.20)`), never behind downstream boxes or straight through a panel's title text.
6. **Single-Baseline Row Alignment**: Align repeated stage titles (`Stage 1..4`) and tensor-dimension rows across a horizontal pipeline using shared vertical constants (`\def\stY{0.72}`, `\def\dimY{3.22}`) so labels form crisp, optically level bands.
7. **Silent Batch Omission & Zero Meta-Text Leakage**: Omit the batch dimension `B` in architecture figures (use single-sample notation: $H{\times}W{\times}3$, $N{\times}P$, $32{\times}768$). Apply this rule **silently** — never print `(Batch axis omitted)` or internal experiment tags (`V3.1`, `Draft 2`) inside the rendered figure.
8. **Compact Inline Exponents & Line Leading**: Write compact inline fractions in exponents/subscripts (`\tilde{D}^{-1/2}` instead of `\tilde{D}^{-\frac{1}{2}}`) to prevent cramped vertical collisions. Avoid negative row spacing (`\\[-1pt]`) between lines containing tall superscripts or subscripts; use `\\[1pt]`–`\\[2pt]` instead.
9. **Strict Port Exclusivity & Dual-Rail Bus**: On circular operator nodes (`\odot`, `+`), assign distinct compass ports (e.g., `west` and `south` inputs, `north` or `east` output) so two arrows never merge at the same point. In GRU/LSTM gating circuits, offset parallel signal rails by `>= 3 mm` with distinct semantic colors (`acInk` vs. `acSageEdge`), and audit every equation term to verify all incoming wires exist.
10. **Wire-Label Offset Rule**: Place edge annotations relative to the path segment (`node[midway, above=1.5pt]`) instead of fragile hardcoded `(x, y)` coordinates, preventing labels from drifting onto wires when spacing is tuned.
11. **Zero Dead-End Outputs & Visual Token Concatenation**: Wire every produced representation to its downstream loss, objective (`ITM`, `ITC`, `ITG`), or head — never leave dangling outputs. Depict multimodal/prompt token concatenation visually as adjacent strips (`[Query Strip] + [Prefix]`), not merely text prose.
12. **Dual-Coded Frozen/Trainable & Graphic Swatch Legends**: Dual-code frozen backbones with cool ice-blue (`acFrozenFill`/`acFrozenEdge`) **and** a crisp `\snowflake` icon placed cleanly inside the left or top-left interior (never crammed into an acute trapezoid corner). Pair binary attention masks and shifted-window grids with explicit `[□]`/`[■]` graphic swatch legends, and separate mutually exclusive inference paradigms (e.g., Decoder-Only vs. Encoder–Decoder LLM) with a dashed divider.
13. **Column-Order Planarity Law (Zero Cross-Tower Slicing)**: Before placing multi-tower or multi-branch architectures, trace producer→consumer adjacency and order columns so shared consumers sit directly adjacent to **all** producers (e.g., `[Locked Enc] | [Locked Dec] | [Trainable Copy]` or `[Unified Locked U-Net] | [Side Branch]`), NEVER sandwiching an unrelated tower between a branch and its target consumer where multi-scale skip/injection lines would slice through it.
14. **Repeat-Block Residual Closure (`×N` / `×L` Scope)**: Whenever a Pre-Norm or Post-Norm layer repeats `L` times (`y = x + F(Norm(x))`), the dashed `×L` / `×N` container MUST enclose the entire repeatable unit including its residual `+` junction — never leave `+` floating outside the dashed repeat box.
15. **Tensor Operator Dimensional Precision**: Reserve `\odot` strictly for same-shape element-wise Hadamard multiplication. Distinguish channel-wise broadcast/state expansion (`\otimes` or explicit `1→N` fan-out tracks) from inner-product/axis contraction (`\langle\cdot,\cdot\rangle` or `\Sigma_N`), and avoid over-broad macro wire labels when sub-layers route differently (e.g., label `Q,K (self) / Q (cross)` rather than just `Q,K`).
