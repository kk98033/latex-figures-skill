# /// script
# requires-python = ">=3.10"
# dependencies = [
#   "pymupdf>=1.24",
# ]
# ///
"""Static QA, compilation, and PNG visual preview renderer for LaTeX figures.

Usage:
    uv run latex_figure_qa.py path/to/figure.tex
    uv run latex_figure_qa.py path/to/figure.tex --lint-only
    uv run latex_figure_qa.py --check-env
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class QAResult:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    info: list[str] = field(default_factory=list)
    has_cjk: bool = False
    packages: list[str] = field(default_factory=list)
    tikz_libs: list[str] = field(default_factory=list)
    pgf_libs: list[str] = field(default_factory=list)


TIKZ_CMD_RE = re.compile(
    r"^\s*\\(node|draw|path|fill|filldraw|coordinate|shade|shadedraw|clip|matrix|pic)\b"
)
ENV_RE = re.compile(r"\\(begin|end)\{([^}]+)\}")
CJK_RE = re.compile(r"[\u4e00-\u9fff\u3400-\u4dbf\u3040-\u30ff\uac00-\ud7af]")


def strip_comments(line: str) -> str:
    """Remove unescaped TeX comments (%) from a single line."""
    out: list[str] = []
    escaped = False
    for ch in line:
        if ch == "%" and not escaped:
            break
        out.append(ch)
        if ch == "\\" and not escaped:
            escaped = True
        else:
            escaped = False
    return "".join(out)


def check_delimiters(clean_lines: list[str], qa: QAResult) -> None:
    pairs = {"{": "}", "[": "]"}
    closing = {"}": "{", "]": "["}
    stack: list[tuple[str, int]] = []

    for lineno, line in enumerate(clean_lines, start=1):
        i = 0
        while i < len(line):
            ch = line[i]
            if ch == "\\":
                i += 2  # skip escaped brace/bracket like \{ or \[
                continue
            if ch in pairs:
                stack.append((ch, lineno))
            elif ch in closing:
                if not stack:
                    qa.errors.append(f"Line {lineno}: unmatched closing '{ch}'.")
                else:
                    top, open_line = stack[-1]
                    if top == closing[ch]:
                        stack.pop()
                    else:
                        qa.errors.append(
                            f"Line {lineno}: mismatched '{ch}' (expected closing for '{top}' from line {open_line})."
                        )
            i += 1

    for open_ch, open_line in stack:
        qa.errors.append(f"Line {open_line}: unclosed '{open_ch}'.")


def check_environments(clean_lines: list[str], qa: QAResult) -> None:
    stack: list[tuple[str, int]] = []
    for lineno, line in enumerate(clean_lines, start=1):
        for match in ENV_RE.finditer(line):
            kind, env = match.group(1), match.group(2).strip()
            if kind == "begin":
                stack.append((env, lineno))
            else:
                if not stack:
                    qa.errors.append(f"Line {lineno}: '\\end{{{env}}}' without matching '\\begin{{{env}}}'.")
                else:
                    top_env, open_line = stack.pop()
                    if top_env != env:
                        qa.errors.append(
                            f"Line {lineno}: '\\end{{{env}}}' closes '\\begin{{{top_env}}}' opened at line {open_line}."
                        )
    for env, open_line in stack:
        qa.errors.append(f"Line {open_line}: unclosed environment '\\begin{{{env}}}'.")


def check_tikz_semicolons(clean_lines: list[str], qa: QAResult) -> None:
    """Verify every TikZ path/node statement terminates with a semicolon."""
    in_tikz = 0
    in_axis = 0
    active_stmt_start: int | None = None
    active_cmd: str = ""

    for lineno, line in enumerate(clean_lines, start=1):
        stripped = line.strip()
        if not stripped:
            continue

        if re.search(r"\\begin\{tikzpicture\}", stripped):
            in_tikz += 1
            continue
        if re.search(r"\\end\{tikzpicture\}", stripped):
            if active_stmt_start is not None:
                qa.errors.append(
                    f"Line {active_stmt_start}: TikZ statement '\\{active_cmd}' appears to miss a trailing ';'."
                )
                active_stmt_start = None
            in_tikz = max(0, in_tikz - 1)
            continue

        if re.search(r"\\begin\{(axis|groupplot|loglogaxis|semilogxaxis|semilogyaxis)\}", stripped):
            in_axis += 1
            continue
        if re.search(r"\\end\{(axis|groupplot|loglogaxis|semilogxaxis|semilogyaxis)\}", stripped):
            in_axis = max(0, in_axis - 1)
            continue

        if in_tikz == 0 or in_axis > 0:
            continue

        cmd_match = TIKZ_CMD_RE.match(line)
        if cmd_match:
            if active_stmt_start is not None:
                qa.errors.append(
                    f"Line {active_stmt_start}: TikZ statement '\\{active_cmd}' appears to miss a trailing ';' before line {lineno}."
                )
            active_stmt_start = lineno
            active_cmd = cmd_match.group(1)

        if active_stmt_start is not None:
            # A statement can finish with ';' on the same or a later line
            if stripped.endswith(";"):
                active_stmt_start = None
            elif re.match(r"^\\(end|begin|foreach|tikzset|definecolor)\b", stripped):
                qa.errors.append(
                    f"Line {active_stmt_start}: TikZ statement '\\{active_cmd}' appears to miss a trailing ';' before line {lineno}."
                )
                active_stmt_start = None


def run_static_qa(tex_path: Path) -> QAResult:
    qa = QAResult()
    raw = tex_path.read_text(encoding="utf-8")
    raw_lines = raw.splitlines()
    clean_lines = [strip_comments(line) for line in raw_lines]
    clean_text = "\n".join(clean_lines)

    check_delimiters(clean_lines, qa)
    check_environments(clean_lines, qa)
    check_tikz_semicolons(clean_lines, qa)

    # Extract declared packages and libraries
    for m in re.finditer(r"\\usepackage(?:\[[^\]]*\])?\{([^}]+)\}", clean_text):
        for pkg in m.group(1).split(","):
            pkg = pkg.strip()
            if pkg and pkg not in qa.packages:
                qa.packages.append(pkg)

    for m in re.finditer(r"\\usetikzlibrary\{([^}]+)\}", clean_text):
        for lib in m.group(1).split(","):
            lib = lib.strip()
            if lib and lib not in qa.tikz_libs:
                qa.tikz_libs.append(lib)

    for m in re.finditer(r"\\usepgfplotslibrary\{([^}]+)\}", clean_text):
        for lib in m.group(1).split(","):
            lib = lib.strip()
            if lib and lib not in qa.pgf_libs:
                qa.pgf_libs.append(lib)

    declared_tikz = set(qa.tikz_libs)
    declared_pkgs = set(qa.packages)
    declared_pgf = set(qa.pgf_libs)

    # Library dependency checks
    lib_checks = [
        (r"\b(Stealth|Latex)\b", "arrows.meta", "arrow tip Stealth/Latex"),
        (r"\b(right|left|above|below)(?:\s+(?:right|left))?=[^,\]]*\bof\b", "positioning", "relative positioning ('...=of')"),
        (r"\(\$", "calc", "coordinate calculation '($...$)'"),
        (r"\bfit\s*=", "fit", "'fit=' grouping box"),
        (r"on background layer", "backgrounds", "'on background layer' scope"),
        (r"\b(diamond|cylinder|trapezium|regular polygon)\b", "shapes.geometric", "geometric node shape"),
        (r"decoration\s*=", "decorations.pathreplacing", "path decoration"),
    ]
    for pattern, required_lib, desc in lib_checks:
        if re.search(pattern, clean_text) and required_lib not in declared_tikz:
            # Allow decorations.markings as alternative for decoration=
            if required_lib == "decorations.pathreplacing" and "decorations.markings" in declared_tikz:
                continue
            qa.errors.append(f"Uses {desc} without declaring '\\usetikzlibrary{{{required_lib}}}'.")

    # PGFPlots checks
    uses_pgfplots = bool(re.search(r"\\begin\{(axis|groupplot|loglogaxis|semilogxaxis|semilogyaxis)\}", clean_text))
    if uses_pgfplots:
        if "pgfplots" not in declared_pkgs:
            qa.errors.append("Uses PGFPlots axis environment without '\\usepackage{pgfplots}'.")
        if not re.search(r"\\pgfplotsset\{[^}]*compat\s*=", clean_text):
            qa.warnings.append("Missing '\\pgfplotsset{compat=1.18}' (recommended for consistent axis label spacing).")
    if r"\begin{groupplot}" in clean_text and "groupplots" not in declared_pgf:
        qa.errors.append("Uses 'groupplot' environment without '\\usepgfplotslibrary{groupplots}'.")

    # CJK compiler awareness
    if CJK_RE.search(clean_text):
        qa.has_cjk = True
        if not ({"xeCJK", "ctex", "CJKutf8"} & declared_pkgs) and "ctex" not in clean_text:
            qa.warnings.append(
                "Detected CJK text without '\\usepackage{xeCJK}' (or 'ctex'). Compile with XeLaTeX and load xeCJK."
            )
        else:
            qa.info.append("CJK text detected: compile with XeLaTeX or Tectonic (Overleaf Menu -> Compiler -> XeLaTeX).")

    # Node reference sanity check inside tikzpicture
    defined_nodes = set(re.findall(r"\\(?:node|coordinate)\b[^;]*?\(([A-Za-z0-9_:-]+)\)", clean_text))
    defined_nodes.update(re.findall(r"name\s*=\s*([A-Za-z0-9_:-]+)", clean_text))
    # Also allow \newcommand / \providecommand macro parameters (#1) to avoid false positives
    if defined_nodes and r"\newcommand" not in clean_text and r"\providecommand" not in clean_text:
        referenced_of = re.findall(r"\bof\s+([A-Za-z][A-Za-z0-9_:-]*)", clean_text)
        for ref in referenced_of:
            base = ref.split(".")[0]
            if base not in defined_nodes and base not in {"the", "a", "an", "all"}:
                qa.warnings.append(f"Relative positioning references 'of {ref}', but node '({base})' was not found.")

    # Design & TikZ parser guardrail checks
    if re.search(r"\bof\s+\$\(", clean_text):
        qa.errors.append(
            "Unbraced calc coordinate after 'of' (e.g. 'right=of $(...)$'): define a \\coordinate first or wrap in '{($...$)}'."
        )
    if re.search(r"\bfit\s*=\s*(?:\([^)]*\))*\([^)]*,", clean_text):
        qa.errors.append(
            "Unbraced coordinate tuple with comma inside 'fit=': wrap the fit list in braces, e.g. 'fit={(a)(0,1)}'."
        )
    if re.search(r"\\begin\{tikzpicture\}.*\\tikz\b", clean_text, flags=re.DOTALL):
        qa.warnings.append(
            "Detected nested '\\tikz' inside 'tikzpicture': draw legend lines with coordinates inside the main picture instead."
        )
    if re.search(r"fit\s*=.*label\s*=\s*\{[^}]*above\s+left\s*:", clean_text, flags=re.DOTALL):
        qa.warnings.append(
            "Group box label uses 'above left:'; prefer 'anchor=south west]north west:' so the title aligns inside the left margin."
        )
    if r"\resizebox" in clean_text:
        qa.warnings.append(
            "Found '\\resizebox': prefer designing directly to the venue column width so fonts remain uniform."
        )

    # v1.1.0 Top-Venue Hygiene Checks
    if re.search(r"batch\s+axis\s+omitted", clean_text, flags=re.IGNORECASE):
        qa.warnings.append(
            "Found leaked meta-rule text ('batch axis omitted'): omit the batch axis silently without printing the rule in the figure."
        )
    if re.search(r"[\^_]\{[^}]*\\frac\b", clean_text):
        qa.warnings.append(
            "Found '\\frac' inside a superscript/subscript: prefer compact inline slash notation (e.g., '^{-1/2}') for crisp legibility."
        )
    tikz_bodies = re.findall(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", clean_text, flags=re.DOTALL)
    if any(re.search(r"\bB\s*(?:\{\\times\}|\\times)", body) for body in tikz_bodies):
        qa.warnings.append(
            "Found explicit batch axis 'B \\times' inside tikzpicture: omit batch dimension 'B' for single-sample academic notation."
        )

    if r"\documentclass" not in clean_text:
        qa.info.append("Snippet mode detected (no \\documentclass): ready for \\input{} inside a main LaTeX document.")

    return qa


def detect_tex_engine(prefer_unicode: bool) -> tuple[str, str] | None:
    order = ["tectonic", "xelatex", "lualatex", "pdflatex"] if prefer_unicode else ["tectonic", "pdflatex", "xelatex", "lualatex"]
    for name in order:
        path = shutil.which(name)
        if path:
            return name, path
    return None


def compile_tex(tex_path: Path, engine_name: str, engine_path: str, pdf_out: Path) -> tuple[bool, str]:
    with tempfile.TemporaryDirectory(prefix="latex_fig_") as tmp:
        tmp_dir = Path(tmp)
        work_tex = tmp_dir / tex_path.name
        shutil.copy2(tex_path, work_tex)

        if engine_name == "tectonic":
            cmd = [engine_path, "--outdir", str(tmp_dir), str(work_tex)]
        else:
            cmd = [engine_path, "-interaction=nonstopmode", "-halt-on-error", f"-output-directory={tmp_dir}", str(work_tex)]

        proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        built_pdf = tmp_dir / f"{tex_path.stem}.pdf"
        if proc.returncode != 0 or not built_pdf.exists():
            log_tail = "\n".join((proc.stdout + "\n" + proc.stderr).splitlines()[-30:])
            return False, log_tail

        pdf_out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(built_pdf, pdf_out)
        return True, f"Compiled cleanly with {engine_name} -> {pdf_out}"


def render_pdf_to_png(pdf_path: Path, png_out: Path, dpi: int = 300) -> tuple[bool, str]:
    try:
        import pymupdf

        doc = pymupdf.open(pdf_path)
        page = doc[0]
        zoom = dpi / 72.0
        pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), alpha=False)
        png_out.parent.mkdir(parents=True, exist_ok=True)
        pix.save(png_out)
        width_pt, height_pt = page.rect.width, page.rect.height
        width_cm = width_pt / 72.0 * 2.54
        height_cm = height_pt / 72.0 * 2.54
        doc.close()
        return (
            True,
            f"Rendered {png_out} ({pix.width}x{pix.height} px @ {dpi} DPI | print size {width_cm:.2f} x {height_cm:.2f} cm)",
        )
    except Exception as exc:
        pdftoppm = shutil.which("pdftoppm")
        if pdftoppm:
            proc = subprocess.run(
                [pdftoppm, "-png", "-r", str(dpi), "-singlefile", str(pdf_path), str(png_out.with_suffix(""))],
                capture_output=True,
                text=True,
            )
            if proc.returncode == 0 and png_out.exists():
                return True, f"Rendered {png_out} via pdftoppm @ {dpi} DPI"
        return False, f"Could not render PNG preview ({exc})."


def print_environment_report() -> None:
    print("=== LaTeX Figures Environment Check ===")
    for tool in ("tectonic", "xelatex", "pdflatex", "lualatex", "latexmk", "pdftoppm", "pdf2svg"):
        found = shutil.which(tool)
        print(f"  {tool:10s}: {found if found else 'NOT INSTALLED'}")
    try:
        import pymupdf  # noqa: F401

        print("  pymupdf   : OK (PDF -> PNG visual QA ready)")
    except Exception:
        print("  pymupdf   : NOT AVAILABLE (run via `uv run` to auto-provision)")
    if not any(shutil.which(t) for t in ("tectonic", "xelatex", "pdflatex", "lualatex")):
        print(
            "\nTip: No local TeX compiler detected. Static QA + Overleaf workflow works right away.\n"
            "     To enable local auto-compile + visual PNG QA, install Tectonic (single binary):\n"
            "     https://github.com/tectonic-typesetting/tectonic/releases (place tectonic.exe in ~/.local/bin)\n"
            "     or install MiKTeX / TeX Live."
        )


def main() -> int:
    parser = argparse.ArgumentParser(description="Static QA, compile, and PNG render helper for LaTeX figures.")
    parser.add_argument("tex_file", nargs="?", type=Path, help="Path to standalone .tex figure")
    parser.add_argument("--lint-only", action="store_true", help="Run static QA checks without compiling")
    parser.add_argument("--dpi", type=int, default=300, help="PNG preview resolution (default: 300)")
    parser.add_argument("--check-env", action="store_true", help="Inspect available local TeX/render tools")
    args = parser.parse_args()

    if args.check_env:
        print_environment_report()
        return 0

    if not args.tex_file:
        parser.error("Provide a .tex file path or use --check-env.")

    tex_path = args.tex_file.resolve()
    if not tex_path.exists():
        print(f"[ERROR] File not found: {tex_path}", file=sys.stderr)
        return 2

    qa = run_static_qa(tex_path)
    print(f"=== Static QA: {tex_path.name} ===")
    if qa.packages:
        print(f"  Packages    : {', '.join(qa.packages)}")
    if qa.tikz_libs:
        print(f"  TikZ Libs   : {', '.join(qa.tikz_libs)}")
    if qa.pgf_libs:
        print(f"  PGFPlotsLib : {', '.join(qa.pgf_libs)}")

    for msg in qa.info:
        print(f"  [INFO] {msg}")
    for msg in qa.warnings:
        print(f"  [WARN] {msg}")
    for msg in qa.errors:
        print(f"  [ERR ] {msg}")

    if qa.errors:
        print(f"\nSTATIC QA FAILED ({len(qa.errors)} error(s), {len(qa.warnings)} warning(s)).")
        return 1

    print(f"STATIC QA PASSED (0 errors, {len(qa.warnings)} warning(s)).")

    if args.lint_only or r"\documentclass" not in tex_path.read_text(encoding="utf-8"):
        return 0

    engine = detect_tex_engine(prefer_unicode=qa.has_cjk)
    if not engine:
        print(
            "\n[COMPILE SKIPPED] No local TeX engine found (tectonic/xelatex/pdflatex/lualatex).\n"
            "  -> File passed static QA and is ready for Overleaf.\n"
            f"  -> Main paper include snippet:\n"
            f"     \\includegraphics[width=\\linewidth]{{{tex_path.stem}.pdf}}"
        )
        return 0

    engine_name, engine_path = engine
    pdf_out = tex_path.with_suffix(".pdf")
    png_out = tex_path.with_suffix(".png")

    ok, msg = compile_tex(tex_path, engine_name, engine_path, pdf_out)
    if not ok:
        print(f"\n[COMPILE FAILED] ({engine_name})\n{msg}", file=sys.stderr)
        return 1
    print(f"\n[COMPILE OK] {msg}")

    rok, rmsg = render_pdf_to_png(pdf_out, png_out, dpi=args.dpi)
    if rok:
        print(f"[PREVIEW OK] {rmsg}")
        print("  -> Next: inspect the PNG preview visually (check overlaps, clipping, legibility).")
    else:
        print(f"[PREVIEW WARN] {rmsg}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
