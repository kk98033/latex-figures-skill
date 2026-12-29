# TikZ Reference: Architectures, Deep Learning Models & Flowcharts

Patterns that eliminate the two biggest failure modes of LLM-written TikZ: **coordinate collisions** and **spaghetti arrows**.

---

## 1. Essential TikZ Libraries

Include only what you actually use, and make sure every library referenced in the body is declared:

```latex
\usetikzlibrary{
  arrows.meta,   % Crisp Stealth / Latex arrowheads
  positioning,   % right=of, below=of, above left=of
  calc,          % ($(a)!0.5!(b)$) midpoints and offsets
  fit,           % Auto-sized grouping boxes around multiple nodes
  backgrounds,   % \begin{scope}[on background layer] for group boxes
  shapes.geometric, % diamond (decision), cylinder (database), trapezium
  decorations.pathreplacing % curly braces for stage brackets
}
```

---

## 2. Layout Discipline (Zero-Overlap Rules)

### Rule 1: Relative Positioning Over Magic Coordinates
```latex
% GOOD: Grid-aligned, reflows cleanly when one box widens
\begin{tikzpicture}[node distance=7mm and 10mm]
  \node[io] (in) {Input Image\\[-1pt]\scriptsize $3{\times}H{\times}W$};
  \node[enc, right=of in] (e1) {Stem Conv\\[-1pt]\scriptsize $64{\times}H/2$};
  \node[core, right=of e1] (ffc) {FFC Block\\[-1pt]\scriptsize Local + Spectral};
\end{tikzpicture}
```
Avoid `\node at (2.3, 4.1)` unless anchoring parallel branches to a shared column (`at (e1 |- branch2)`).

### Rule 2: Orthogonal Projections (`|-` and `-|`) for Alignment & Clean Routing
- Align a node horizontally with `A` and vertically with `B`:
  ```latex
  \node[core] (fusion) at (mid -| dec) {Feature Fusion};
  ```
- Route a residual / skip connection cleanly **above** intermediate nodes:
  ```latex
  \draw[skip] (e1.north) -- ++(0, 6mm) -| (dec1.north)
    node[pos=0.25, above, lbl] {Skip ($C{=}64$)};
  ```
- Route parallel branches cleanly from a split point:
  ```latex
  \coordinate[right=5mm of stem] (split);
  \draw[flow] (stem) -- (split);
  \draw[flow] (split) |- (local_branch);
  \draw[flow] (split) |- (spectral_branch);
  ```

### Rule 3: Group Boxes Always Go on the Background Layer with `fit`
Never draw a rectangle first and guess whether inner nodes will fit. Place all inner nodes first, then wrap them:
```latex
\begin{scope}[on background layer]
  \node[groupbox, fit=(local)(spectral)(merge),
        label={[grouplbl]above:Fast Fourier Convolution (FFC) Stage}] (ffc_grp) {};
\end{scope}
```
When a label sits inside the top of a group box instead of above it, add extra top padding using an invisible helper coordinate or `inner ysep=10pt` + a title node placed via `anchor=north west` at `([xshift=4pt, yshift=-3pt]grp.north west)`.

### Rule 4: Standard Operators (`+`, `x`, Concat)
Use compact circular operator nodes so residual sums and concatenations look publication-grade:
```latex
op/.style={
  circle, draw=cInk, fill=white, line width=0.75pt,
  inner sep=1.2pt, minimum size=4.6mm, font=\scriptsize\bfseries
}
% Usage:
\node[op, right=7mm of ffc] (add) {$+$};      % Element-wise sum
\node[op, right=7mm of a]   (mul) {$\odot$};  % Hadamard product
\node[op, right=7mm of b]   (cat) {$\oplus$}; % Concatenation (define in caption)
```

---

## 3. Deep Learning Architecture Patterns

### Pattern A: Encoder–Bottleneck–Decoder (U-Net / Inpainting / Segmentation)
- Place encoder stages top-to-bottom on the left (or left-to-right on top), bottleneck in the center/bottom, decoder mirrored on the right.
- Use horizontal dashed skip connections (`\draw[skip] (enc1) -- (dec1);`) with channel annotations centered above the arrow.
- For multi-scale feature blocks, vary `minimum height` slightly (`14mm`, `11mm`, `8.5mm`) to convey spatial downsampling visually without distorting text.

### Pattern B: Pseudo-3D Feature Tensor Blocks (Lightweight Alternative to PlotNeuralNet)
When you want crisp 3D convolutional feature-map slabs directly in pure TikZ without external dependencies:
```latex
% Draw a 3D slab centered visually via front face + extruded top & right faces
\newcommand{\tensorblock}[6]{%
  % #1=name, #2=at coord, #3=width, #4=height, #5=depth, #6=fill color
  \begin{scope}[shift={(#2)}]
    \coordinate (#1-front-sw) at (0,0);
    \coordinate (#1-front-ne) at (#3,#4);
    \filldraw[fill=#6, draw=cInk!80, line width=0.6pt]
      (0,0) rectangle (#3,#4);
    \filldraw[fill=#6!80!black!20!#6, draw=cInk!80, line width=0.6pt]
      (0,#4) -- ++(#5,#5) -- ++(#3,0) -- (#3,#4) -- cycle;
    \filldraw[fill=#6!85!black, draw=cInk!80, line width=0.6pt]
      (#3,0) -- ++(#5,#5) -- ++(0,#4) -- (#3,#4) -- cycle;
    \coordinate (#1-west) at (0, #4/2);
    \coordinate (#1-east) at (#3+#5, #4/2+#5/2);
    \coordinate (#1-north) at (#3/2+#5/2, #4+#5);
    \coordinate (#1-south) at (#3/2, 0);
  \end{scope}
}
```
Prefer **clean 2D layered schematics** for dense transformer/hybrid architectures (easier to read formulas and tensor shapes), and use **3D slabs** selectively when conveying spatial resolution ($H \times W \times C$) changes in CNN/U-Net backbones.

### Pattern C: Zoom-in Callout Box (Detail Expansion)
Top CVPR/NeurIPS diagrams often show the macro pipeline on top and zoom into 1–2 novel blocks below:
1. Draw the macro pipeline on row 1 with a highlighted block `(novel)`.
2. Draw the detailed internal subgraph inside a dashed `fit` box `(detail)` below.
3. Connect with two thin dotted projection lines from `(novel.south west) -- (detail.north west)` and `(novel.south east) -- (detail.north east)`.

---

## 4. Flowchart Specifics

- **Decision diamonds**: keep text ultra-short (e.g., `IoU $\ge \tau$?`) and set `aspect=2.2, inner sep=1.5pt` so diamonds don't blow up vertically.
- **Yes/No branch labels**: always place with `pos=0.35, above` or `right` and `font=\scriptsize\sffamily`, never directly on top of the diamond vertex.
- **Feedback loops**: route along the bottom or top outside margin with a clear label (`Iterative refinement ($t \leftarrow t{+}1$)`).
- **Phase swimlanes**: use vertical or horizontal `backgrounds` strips with muted labels (`Stage 1: Preprocessing`, `Stage 2: Training`, `Stage 3: Inference`) so reviewers scan the flow in 3 seconds.

---

## 5. Dual-Delivery Convention (Standalone + Paper Include)

Every `.tex` diagram should be immediately compilable as `standalone`, and cleanly structured so the user can either:
1. Compile standalone PDF and insert via `\includegraphics[width=\linewidth]{figures/arch.pdf}` (recommended for fast main-paper builds), **or**
2. Extract the `\begin{tikzpicture}...\end{tikzpicture}` block via `\input{figures/arch_body.tex}` after copying the listed `\usetikzlibrary` and `\definecolor` declarations into the paper preamble.
