# latex-figures-skill

> **專為 AI Coding Agent 打造的頂會論文級 LaTeX / TikZ 架構圖、流程圖與 PGFPlots / Matplotlib 實驗數據圖表 Skill，內建自動化語法 QA 與「編譯→轉圖→肉眼視覺審查」品質閉環。**

[English](README.md) | [繁體中文](README.zh-TW.md)

[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-2E5E94)](skills/latex-figures/SKILL.md)
[![LaTeX / TikZ](https://img.shields.io/badge/LaTeX-TikZ%20%7C%20PGFPlots-2C6E58)](skills/latex-figures/examples/)
[![License: MIT](https://img.shields.io/badge/License-MIT-B55231.svg)](LICENSE)

`latex-figures-skill` 遵循開放的 **`SKILL.md`** 標準，同時相容 **Google Antigravity**、**Claude Code**、**Cursor** 與 **Codex**，讓 AI Agent 直接產出符合 **CVPR / ICCV / NeurIPS / ICML / IEEE / Nature 與碩博論文** 發表水準的向量圖表。

### 為什麼需要這個 Skill？

一般讓 AI 直接寫 TikZ 或畫架構圖，最常出現「滿版千篇一律的圓角文字框（像簡報而不像論文）」、「座標亂撞、箭頭穿字」、「漏分號或漏載 `usetikzlibrary` 編譯失敗」等問題。本 Skill 透過三層機制根治這些痛點：

1. **頂會學術視覺規範（Anti-Dashboard Rules）**：
   - 以**等距 3D 立體張量塊**直觀表達 CNN / FPN / U-Net 的解析度縮放與通道深度。
   - 內嵌輕量向量縮圖（原圖、遮罩切片、線稿／網點、2D FFT 頻譜格網）與 `(a)/(b)/(c)` 模組細節展開子圖。
   - 採用低飽和莫蘭迪學術配色與 Okabe-Ito 色盲／黑白友善色票，嚴格對齊期刊單／雙欄原生寬度（`18–22 cm`），避免過度縮放導致字體過小。
2. **依圖種自動選用最佳引擎**：
   - **架構圖／流程圖**：純 LaTeX **TikZ**（`standalone` 獨立可編譯 `.tex`）。
   - **簡潔統計圖**：純 LaTeX **PGFPlots**（`compat=1.18` + `groupplots`）。
   - **密集數據圖／誤差帶／熱力圖**：Python **Matplotlib**（`uv run` 零污染執行，強制 `pdf.fonttype = 42` 通過 IEEE PDF eXpress 驗證，同步匯出向量 `.pdf`＋300 DPI `.png`＋`.pgf`）。
   - **表格與演算法**：附 `booktabs` 三線表與 `algorithm2e` 偽代碼規範。
3. **靜態 QA ＋ 本機編譯轉圖視覺閉環**：
   - 內建 [`latex_figure_qa.py`](skills/latex-figures/scripts/latex_figure_qa.py) 自動抓出括號不平衡、環境未配對、TikZ 漏分號 `;`、未宣告 `\usetikzlibrary`、`fit=` / `calc` 解析地雷、巢狀 `\tikz` 與中文 `xeCJK` 編譯需求。
   - 若本機有安裝 **Tectonic / XeLaTeX / pdfLaTeX**，腳本會自動編譯成向量 `.pdf` 並透過 `PyMuPDF` 轉成 **300 DPI `.png`**，強制 Agent 親眼看圖檢查有無重疊、壓線或裁切，修到零瑕疵才交付。

---

## 經典模型範例展示（由簡單 → 複雜）

以下範例全部由本 Skill 以純 LaTeX / TikZ 與 Matplotlib 實編產出並通過視覺 QA；可檢視 2 頁合訂向量手冊：[`classics_showcase.pdf`](skills/latex-figures/examples/classics/classics_showcase.pdf)。

### Level 1（簡單）：ResNet 殘差與瓶頸模組 *(He et al., CVPR 2016)*
[`classic_01_resnet.tex`](skills/latex-figures/examples/classics/classic_01_resnet.tex)

<p align="center">
  <img src="assets/classic_01_resnet.png" alt="ResNet 架構範例" width="76%">
</p>

### Level 2（中等）：U-Net 3D 多尺度編解碼架構 *(Ronneberger et al., MICCAI 2015)*
[`classic_02_unet.tex`](skills/latex-figures/examples/classics/classic_02_unet.tex)

<p align="center">
  <img src="assets/classic_02_unet.png" alt="U-Net 3D 架構範例" width="96%">
</p>

### Level 3（中偏複雜）：Transformer 編解碼器＋注意力展開 *(Vaswani et al., NeurIPS 2017)*
[`classic_03_transformer.tex`](skills/latex-figures/examples/classics/classic_03_transformer.tex)

<p align="center">
  <img src="assets/classic_03_transformer.png" alt="Transformer 架構範例" width="96%">
</p>

### Level 4（複雜）：Latent Diffusion Model 多模態擴散架構 *(Rombach et al., CVPR 2022)*
[`classic_04_latent_diffusion.tex`](skills/latex-figures/examples/classics/classic_04_latent_diffusion.tex)

<p align="center">
  <img src="assets/classic_04_latent_diffusion.png" alt="Latent Diffusion 架構範例" width="98%">
</p>

### 期刊數據圖表範例（Matplotlib 向量 PDF ＋ 300 DPI PNG ＋ PGF）
[`plot_paper_figure.py`](skills/latex-figures/examples/plot_paper_figure.py) ｜ [`ablation_pgfplots.tex`](skills/latex-figures/examples/ablation_pgfplots.tex)

<p align="center">
  <img src="assets/demo_paper_figure.png" alt="期刊數據雙子圖範例" width="92%">
</p>

---

## 安裝方式

### 方式一：Google Antigravity（全域所有專案通用）

```powershell
# Windows PowerShell
git clone https://github.com/kk98033/latex-figures-skill.git
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.gemini\config\skills" | Out-Null
Copy-Item -Recurse -Force ".\latex-figures-skill\skills\latex-figures" "$env:USERPROFILE\.gemini\config\skills\"
```

```bash
# macOS / Linux
git clone https://github.com/kk98033/latex-figures-skill.git
mkdir -p ~/.gemini/config/skills
cp -r latex-figures-skill/skills/latex-figures ~/.gemini/config/skills/
```

* 亦支援以 **Antigravity Plugin** 安裝（將整個 Repo 放進 `~/.gemini/config/plugins/latex-figures-skill/`），或放進單一專案的 `.agents/skills/latex-figures/` 與團隊共用。

### 方式二：Claude Code / Cursor / Codex

```bash
# Claude Code 全域安裝
mkdir -p ~/.claude/skills
cp -r latex-figures-skill/skills/latex-figures ~/.claude/skills/
```

---

## 建議環境與本機自動編譯設定

1. **[`uv`](https://docs.astral.sh/uv/)**：腳本採 PEP 723 宣告，執行時會自動隔離安裝 `pymupdf` / `matplotlib`，不污染系統 Python。
2. **選配本機 TeX 編譯器（啟用全自動編譯＋肉眼視覺 QA）**：
   - 未安裝本機 TeX 時，仍可跑完整靜態語法 QA 並直接上傳 **Overleaf** 編譯。
   - 推薦安裝單執行檔、免繁瑣設定的 **[Tectonic](https://tectonic-typesetting.github.io/)**（或 TeX Live / MiKTeX）：
     - **Windows**：至 [Tectonic Releases](https://github.com/tectonic-typesetting/tectonic/releases) 下載 `x86_64-pc-windows-msvc.zip`，將 `tectonic.exe` 放入 `%USERPROFILE%\.local\bin\`。
     - **macOS**：`brew install tectonic`
     - **Linux**：`curl --proto '=https' --tlsv1.2 -fsSL https://drop-sh.fullyjustified.net | sh`

隨時執行環境診斷：
```bash
uv run skills/latex-figures/scripts/latex_figure_qa.py --check-env
```

---

## 使用範例 Prompt

裝好後直接開口就能自動觸發：
* 「幫我讀取 `model.py` 的架構，畫一張 CVPR 雙欄 LaTeX/TikZ 3D 特徵金字塔架構圖並展開核心模組。」
* 「把這份消融實驗數據畫成 IEEE 雙欄雙子圖（向量 PDF＋300 DPI PNG），用色盲友善色票。」
* 「幫我把這個研究系統流程畫成論文 Method Overview 圖，上方附四階段視覺演進縮圖。」
* 「把這張實驗對照表轉成 `booktabs` 期刊三線表，最佳值粗體、次佳值底線。」

---

## 授權條款

本專案採 [MIT License](LICENSE) 開源授權，學術研究、個人與商業用途皆可自由使用與改作。
