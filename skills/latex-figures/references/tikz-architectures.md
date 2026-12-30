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

## 3. Deep Learning Architecture Patterns (7 Model Families)

Choose the visual grammar matching the model family — **never default to a uniform horizontal box-chain**. All macros below use `\providecommand` and the restrained `ac*` palette from [design-system.md](./design-system.md).

### Family 1: CNN / U-Net / FPN (`\tenslab` Isometric 3D Tensor Slabs)
Use scaled 3D feature slabs where height encodes spatial resolution ($H \times W$) and front width encodes channel depth ($C$). Pair with lightweight input/output thumbnails and horizontal dashed skip connections (see [classic_02_unet.tex](../examples/classics/classic_02_unet.tex)):

```latex
% Isometric 3D Tensor Slab centered vertically at (#2)
% Args: #1=prefix, #2=coord, #3=width(C), #4=height(H), #5=depth, #6=fill, #7=edge
\providecommand{\tenslab}[7]{%
  \begin{scope}[shift={(#2)}]
    \pgfmathsetmacro{\hh}{#4/2}%
    \pgfmathsetmacro{\dx}{#5*0.72}%
    \pgfmathsetmacro{\dy}{#5*0.52}%
    \filldraw[fill=#6, draw=#7, line width=0.55pt] (0,-\hh) rectangle (#3,\hh);
    \filldraw[fill=#6!75!white, draw=#7, line width=0.55pt]
      (0,\hh) -- (\dx,\hh+\dy) -- (#3+\dx,\hh+\dy) -- (#3,\hh) -- cycle;
    \filldraw[fill=#6!78!#7, draw=#7, line width=0.55pt]
      (#3,-\hh) -- (#3+\dx,-\hh+\dy) -- (#3+\dx,\hh+\dy) -- (#3,\hh) -- cycle;
    \coordinate (#1-w) at (0,0);
    \coordinate (#1-e) at (#3+\dx,0);
    \coordinate (#1-n) at (#3/2+\dx/2,\hh+\dy);
    \coordinate (#1-s) at (#3/2,-\hh);
  \end{scope}%
}
```

### Family 2: Graph & Spatio-Temporal (`GNN + RNN / LSTM / GRU`)
Combine 5 domain primitives (see [classic_05_tgcn_spatiotemporal.tex](../examples/classics/classic_05_tgcn_spatiotemporal.tex)):
1. **Stacked Temporal Graph Cards**: Offset 3 cards via `\foreach \i/\col in {2/acSteelFill!40!white, 1/acSteelFill!70!white, 0/acSteelFill}` with staggered time labels ($t{-}2, t{-}1, X_t$) on exposed tabs and an explicit 4-node graph on the front card.
2. **1-Hop vs. 2-Hop Tilted Graph Planes**: Draw input and output graphs on parallel sheared parallelograms (`(0,0.22)--(0.90,1.90)--(2.90,1.90)--(2.00,0.22)--cycle`), tint the 1-hop neighborhood with a rotated ellipse (`acSandFill`), contrast 1-hop colored nodes against white 2-hop outer nodes, and route aggregation rays with `shorten >=3.4pt` so arrowheads never smudge onto the target node rim.
3. **Unrolled Sequence Bus + T-Fork Shared-Weight Bar**: Feed every unrolled step (`t-2, t-1, t`) from a shared bottom unroll bus (`seq_bus -| xt1.south`) and join the tops of all weight-shared cells with a dotted T-fork strictly below the shared-weight caption:
   ```latex
   \draw[densely dotted, line width=0.7pt, draw=acSteelEdge]
     (cell1.north) -- ++(0,0.40) -| (cell3.north);
   \draw[densely dotted, line width=0.7pt, draw=acSteelEdge]
     (cell2.north) -- ++(0,0.40);
   \node[font=\sffamily\tiny\bfseries, text=acSteelEdge] (sh_lbl) at (8.30, 3.36)
     {Shared spatial \& recurrent weights across time};
   ```
4. **Segmented Vector Concatenation Bar** (e.g., multi-node / multi-branch fusion `4×32 → 128`): Show concatenation structurally as colored contiguous segments rather than a bare `Concat` box:
   ```latex
   % Segmented concatenation bar (horizontal):
   % #1=name, #2=left-center coord, #3=seg width, #4=seg height, #5=fill/edge list
   \providecommand{\concatbar}[5]{%
     \begin{scope}[shift={(#2)}]
       \foreach [count=\si from 0] \fcol/\ecol in {#5}{%
         \pgfmathsetmacro{\sx}{\si * #3}%
         \filldraw[fill=\fcol, draw=\ecol, line width=0.55pt]
           (\sx, -#4/2) rectangle (\sx+#3, #4/2);
         \xdef\cbLastCount{\the\numexpr\si+1\relax}%
       }
       \pgfmathsetmacro{\totw}{\cbLastCount * #3}%
       \draw[acInk, line width=0.65pt] (0,-#4/2) rectangle (\totw,#4/2);
       \coordinate (#1-w) at (0,0);
       \coordinate (#1-e) at (\totw,0);
       \coordinate (#1-n) at (\totw/2,#4/2);
       \coordinate (#1-s) at (\totw/2,-#4/2);
     \end{scope}%
   }
   % Example (4x32 -> 128, keep no spaces around commas):
   % \concatbar{cat1}{6.0,0}{0.26}{0.55}{acSteelFill/acSteelEdge,acSageFill/acSageEdge,acLavFill/acLavEdge,acCoralFill/acCoralEdge}
   ```
5. **Dual-Rail Port-Exclusive Gating Circuit**: Separate spatial input rail (`acInk`, e.g., `x = 1.95`) and recurrent state rail (`acSageEdge`, e.g., `x = 2.30`, `>= 3 mm` offset) entering distinct upper/lower west ports of gate boxes (`($(c_u.west)+(0,0.12)$)` vs. `-0.12`), and enforce strict port exclusivity on every `\odot` and `+` operator (`west` and `south` in, `north` or `east` out).

### Family 3: Hierarchical Vision Transformer (`Swin / PVT / ConvNeXt`)
Combine vertical downsampling pills, scaled 3D slabs, shifted-window grids, and paired blocks (see [classic_06_swin_transformer.tex](../examples/classics/classic_06_swin_transformer.tex)):
- **Vertical Downsampling Pills**: Use narrow rotated pills (`vpill` with `\rotatebox{90}{Patch Merging}`) paired with `\tenslab` slabs inside per-stage dashed frames (`stagebox`) drawn **AFTER** the outer panel on `on background layer`. Align stage labels and elevated dimensions on shared `\def\stY` / `\def\dimY` baselines.
- **8×8 Shifted-Window Grid + Bridging Highlight**: Draw fine `8×8` patch grid lines (`acBorder!75`) overlaid by bold `M×M` window boundaries (`acCoralEdge`), fill the central shifted window (`acCoralFill, opacity=0.72`) with a thicker border (`1.25pt`) to visually prove cross-window communication, and pair with a graphic `[□]`/`[■]` swatch legend.
- **Paired `Block l` / `Block l+1` S-Bus**: Connect `Block l` (`W-MSA`) top output to `Block l+1` (`SW-MSA`) bottom input via an S-shaped bus routed cleanly through the central gutter with `\mathbf{z}^l` placed strictly above the horizontal wire.

### Family 4: Standard Transformer & Attention Mechanisms
Pair the full Encoder–Decoder stack `(a)` with side insets `(b)` Scaled Dot-Product Attention and `(c)` parallel Multi-Head Attention (see [classic_03_transformer.tex](../examples/classics/classic_03_transformer.tex)):
- Show sinusoidal positional encoding (`+` with sine badge), explicit `N×` stage brackets, residual skip rails flanking `Add & Norm`, and color-coded `Q, K, V` projections converging cleanly into `MatMul -> Scale -> Mask (opt.) -> SoftMax -> MatMul`.

### Family 5: Multimodal VLM & Frozen/Trainable Bridges (`BLIP-2 / LLaVA`)
Dual-code frozen vs. trainable modules, persistent query token strips, binary attention masks, and mutually exclusive LLM inference lanes (see [classic_07_blip2_multimodal.tex](../examples/classics/classic_07_blip2_multimodal.tex)):

```latex
% Crisp Snowflake Icon at (#1) — place inside clean left/top-left interior, never acute corners
\providecommand{\snowflake}[1]{%
  \begin{scope}[shift={(#1)}]
    \foreach \ang in {0,60,120}{%
      \draw[acFrozenEdge, line width=0.55pt] (\ang:0.12) -- (\ang+180:0.12);
    }
    \fill[white, draw=acFrozenEdge, line width=0.35pt] (0,0) circle (0.032);
  \end{scope}%
}

% Persistent Colored-Square Learned Query Strip at (#1) with compass anchors (#2-w/e/n/s)
\providecommand{\querystrip}[2]{%
  \begin{scope}[shift={(#1)}]
    \filldraw[fill=white, draw=acTrainEdge, line width=0.55pt, rounded corners=2pt]
      (-0.74,-0.14) rectangle (0.74,0.14);
    \filldraw[fill=acCoralFill, draw=acCoralEdge, line width=0.4pt] (-0.62,-0.075) rectangle (-0.45,0.075);
    \filldraw[fill=acTrainFill, draw=acTrainEdge, line width=0.4pt] (-0.38,-0.075) rectangle (-0.21,0.075);
    \node[font=\tiny, text=acMuted] at (0.0,0.0) {$\cdots$};
    \filldraw[fill=acSageFill, draw=acSageEdge, line width=0.4pt]   (0.21,-0.075) rectangle (0.38,0.075);
    \filldraw[fill=acFrozenFill, draw=acFrozenEdge, line width=0.4pt](0.45,-0.075) rectangle (0.62,0.075);
    \coordinate (#2-w) at (-0.74,0); \coordinate (#2-e) at ( 0.74,0);
    \coordinate (#2-n) at ( 0.0, 0.14); \coordinate (#2-s) at ( 0.0,-0.14);
  \end{scope}%
}

% 4x4 Binary Self-Attention Mask Matrix (Q/T quadrants) at (#1), #2: 1=ITC, 2=ITG, 3=ITM
\providecommand{\attnmask}[2]{%
  \begin{scope}[shift={(#1)}]
    \foreach \r in {0,1,2,3}{%
      \foreach \c in {0,1,2,3}{%
        \def\mcol{white}%
        \ifnum#2=1 \ifnum\r<2 \ifnum\c>1 \def\mcol{acInk!55}\fi\fi
                   \ifnum\r>1 \ifnum\c<2 \def\mcol{acInk!55}\fi\fi \fi
        \ifnum#2=2 \ifnum\r<2 \ifnum\c>1 \def\mcol{acInk!55}\fi\fi
                   \ifnum\r=2 \ifnum\c=3 \def\mcol{acInk!55}\fi\fi \fi
        \filldraw[fill=\mcol, draw=acBorder, line width=0.35pt]
          (\c*0.20, 0.60-\r*0.20) rectangle (\c*0.20+0.20, 0.80-\r*0.20);
      }
    }
    \draw[acInk, line width=0.55pt] (0,0) rectangle (0.80,0.80);
    \draw[acCoralEdge, line width=0.45pt] (0.40,0)--(0.40,0.80) (0,0.40)--(0.80,0.40);
    \node[font=\sffamily\tiny, text=acMuted] at (0.20, 0.90) {Q};
    \node[font=\sffamily\tiny, text=acMuted] at (0.60, 0.90) {T};
    \node[font=\sffamily\tiny, text=acMuted] at (-0.12, 0.60) {Q};
    \node[font=\sffamily\tiny, text=acMuted] at (-0.12, 0.20) {T};
  \end{scope}%
}
```
- **3-Mode Self-Attention Bridges**: Between dual Q-Former towers, draw three vertically offset interaction arrows (`+0.39` bi-directional `ITM`, `0` uni-directional causal `ITG`, `-0.35` dashed blocked `×` `ITC`), and wire every output token/representation to its objective (`ITM`, `ITC`, `ITG`) with zero dead ends.
- **Mutually Exclusive Paradigm Lanes**: Separate Decoder-Only (OPT) and Encoder–Decoder (FlanT5) frozen LLM branches with a horizontal dashed divider, showing visual token concatenation `[Soft Prompts] + [Prefix Text]` explicitly.

### Family 6: Diffusion / Generative & Dual-Copy Conditioning (`LDM / ControlNet`)
- **Pixel vs. Latent Space**: Partition the canvas into distinct `Pixel Space` and `Latent Space` containers bridged by converging/expanding VAE encoder/decoder trapezoids ($\mathcal{E}, \mathcal{D}$), show the forward noise schedule $q(z_t|z_0)$ and iterative reverse denoising U-Net loop $\epsilon_\theta(z_t, t, \tau_\theta(y))$, and inject multimodal conditioning via a cross-attention inset (see [classic_04_latent_diffusion.tex](../examples/classics/classic_04_latent_diffusion.tex)).
- **Planar Dual-Copy Injection (Zero Cross-Tower Slicing)**: When a trainable side copy (e.g., ControlNet) clones only the Encoder+Middle of a locked U-Net and injects multi-scale Zero-Conv outputs into the locked Decoder, **NEVER order the columns `[Trainable Copy] | [Locked Enc+Mid] | [Locked Dec]`** (which forces every injection bus to slice through `Locked Enc+Mid`). Instead use a planar layout:
  - **Layout A (Unified U-Net + Right Side Branch)**: Stack Locked SD `Enc -> Mid -> Dec` cleanly on the left with internal U-Net skips on its inner edge, and place `Trainable Copy + Zero Convs` on the right injecting horizontally leftward straight into `Locked Dec` with **0 cross-tower intersections**.
  - **Layout B (Consumer-Centered 3-Column)**: Place `[Locked Enc+Mid] | [Locked Dec] | [Trainable Copy]` (or `[Locked Enc]` top-left, `[Locked Dec]` middle) so U-Net skips enter `Locked Dec` from the left while `Zero Conv` injections enter `Locked Dec` from the right with **0 wire crossings**, and indicate weight cloning (`\Theta_c \leftarrow \Theta`) cleanly via top/bottom or legend-coded markers.

### Family 7: State-Space / Gated Sequence Blocks & Foreground Gutter Callouts
- **Expanding / Contracting Gated Blocks & Selective SSMs (Mamba / Gated MLP)**:
  - Render linear channel expansion (`D → ED`) and contraction (`ED → D`) as explicit **trapezoids** (wider face on the `ED` side), embed a lightweight causal receptive-field strip inside `Causal Conv1D`, and draw a small Swish/SiLU curve glyph on gating activations.
  - **Repeat-Block Residual Closure**: When wrapping a Pre-Norm block `u + Block(RMSNorm(u))` in a dashed `× L` container, place the `+` residual node **inside** the `× L` container so readers immediately see the residual repeats every layer.
  - **Dimensional Operator Precision**: Use `\odot` only for same-shape Hadamard gating (`g \odot y`). For SSM state expansion (`ED -> ED×N`, where each channel independently fans out into `N` latent state tracks) draw explicit `1→N` fan-out lanes or `\otimes` broadcast; for state-to-output projection (`ED×N -> ED`, `y_t = C_t h_t`) use an inner-product / reduction operator (`\langle\cdot,\cdot\rangle` or `\Sigma_N`) rather than `\odot`.
- **Foreground Gutter Zoom-In Callouts & Container Draw Order**:
  When macro panel `(a)` expands a highlighted block into detail inset `(b)` or `(c)`:
  1. **Draw outer panels BEFORE inner frames** inside `on background layer`:
     ```latex
     \begin{scope}[on background layer]
       \node[panel, fit={(...)}] (pa) {};      % 1. Outer panel FIRST
       \node[stagebox, fit={(...)}] (st3) {};  % 2. Inner stage frame SECOND (visible on top!)
     \end{scope}
     ```
  2. **Route zoom callouts on the FOREGROUND layer** (after `\end{scope}`) strictly through empty inter-panel horizontal/vertical gutters so the dotted projection never crosses downstream boxes or panel titles:
     ```latex
     \draw[-{Stealth[length=1.6mm,width=1.1mm]}, densely dotted, line width=0.8pt, draw=acCoralEdge]
       (st3.south) |- (pc.west |- 0,-0.20);
     ```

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
