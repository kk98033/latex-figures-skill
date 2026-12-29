# LaTeX Tables (`booktabs`) & Algorithms (`algorithm2e`)

Papers almost always pair figures with quantitative tables and algorithm blocks. Follow these conventions when the user requests them alongside figures.

---

## 1. Publication-Grade Tables (`booktabs`)

### Required Packages
```latex
\usepackage{booktabs}   % \toprule, \midrule, \bottomrule (NEVER use vertical rules |)
\usepackage{multirow}
\usepackage{xcolor}
\usepackage{colortbl}   % For subtle highlight row (\rowcolor)
```

### Design Rules
1. **Zero vertical lines (`|`)** and no double horizontal lines (`\hline\hline`).
2. **Align numbers cleanly**: right-align numeric columns (`r`) or use `siunitx` (`S`) so decimal points line up.
3. **Direction arrows** in headers: explicitly show `$\uparrow$` (higher is better, e.g., PSNR, SSIM) or `$\downarrow$` (lower is better, e.g., LPIPS, FID, Latency).
4. **Best / Second-Best convention**: **bold** for best (`\textbf{38.42}`), underline for second-best (`\underline{37.91}`), and state this convention in the caption.
5. **Highlight our method row** subtly with `\rowcolor{blue!6}` (keep it faint so printed grayscale stays clean).

### Template (Ablation / Benchmark Table)
```latex
\begin{table}[t]
\centering
\caption{Quantitative comparison on the test benchmark. \textbf{Bold} indicates the best result and \underline{underline} indicates the second best.}
\label{tab:main_results}
\small
\setlength{\tabcolsep}{5.5pt}
\begin{tabular}{@{}lcccc@{}}
\toprule
Method & Params (M) $\downarrow$ & Latency (ms) $\downarrow$ & PSNR (dB) $\uparrow$ & LPIPS $\downarrow$ \\
\midrule
Baseline A~\cite{refA} & 51.2 & 42.5 & 34.12 & 0.084 \\
Baseline B~\cite{refB} & \underline{27.8} & \underline{19.3} & \underline{36.45} & \underline{0.052} \\
\midrule
\rowcolor{blue!6}
\textbf{Ours}          & \textbf{18.4} & \textbf{11.7} & \textbf{38.20} & \textbf{0.031} \\
\bottomrule
\end{tabular}
\end{table}
```

---

## 2. Publication-Grade Pseudocode (`algorithm2e`)

### Required Packages
```latex
\usepackage[ruled,vlined,linesnumbered]{algorithm2e}
\SetKwInput{KwIn}{Input}
\SetKwInput{KwOut}{Output}
\SetKwComment{Comment}{$\triangleright$\ }{}
```

### Template
```latex
\begin{algorithm}[t]
\caption{Iterative Mask-Guided Refinement}
\label{alg:refinement}
\KwIn{Image $I$, binary mask $M$, max iterations $T$, threshold $\tau$}
\KwOut{Clean reconstruction $\hat{I}$}
Initialize $\hat{I}^{(0)} \leftarrow I \odot (1 - M)$\;
\For{$t \leftarrow 1$ \KwTo $T$}{
  $F^{(t)} \leftarrow \mathrm{Encoder}(\hat{I}^{(t-1)}, M)$ \Comment*{Extract local + spectral features}
  $\tilde{I}^{(t)} \leftarrow \mathrm{Decoder}(F^{(t)})$\;
  $\hat{I}^{(t)} \leftarrow I \odot (1 - M) + \tilde{I}^{(t)} \odot M$ \Comment*{Preserve unmasked region}
  \If{$\|\hat{I}^{(t)} - \hat{I}^{(t-1)}\|_1 < \tau$}{
    \textbf{break}\;
  }
}
\Return $\hat{I}^{(t)}$\;
\end{algorithm}
```

### Quick Checklist
- Every statement in `algorithm2e` ends with `\;` (except block headers `\For`, `\If`, `\While`).
- Keep notation 100% consistent with the accompanying TikZ architecture diagram and main text equations.
