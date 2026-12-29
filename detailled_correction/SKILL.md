---
name: detailled_correction
description: Create an Arabic RTL detailed step-by-step correction folder (matching 3TM/1T_1D_3TM/corr_detailled) using XeLaTeX with full derivations, explanations, and inline point badges.
---

# Detailed Correction Skill

Creates the `<exam_dir>/corr_detailled/` folder modeled after `3TM/1T_1D_3TM/corr_detailled/`.

## Step 0: Mandatory Prerequisite Check

Before doing anything else, verify that **Node.js**, **Python**, **MiKTeX**, and **XeLaTeX** are installed:

```bash
python3 ../check_prerequisites.py
```

If any required tool is missing, **stop immediately** and present the user with the official public download links for their operating system:

- **Node.js**: https://nodejs.org/en/download
- **Python**: https://www.python.org/downloads/
- **MiKTeX**:
  - Windows / macOS: https://miktex.org/download
  - Linux: https://miktex.org/howto/install-miktex-unx
- **XeLaTeX**: Included with MiKTeX (or TeX Live: https://tug.org/texlive/ / MacTeX: https://tug.org/mactex/)

## Reference Template

Before generating the detailed correction `.tex` file, read and follow the exact layout, preamble, and step-by-step formatting from:
- `references/subject_2026_TM_corr_detailled.tex`

## Output Folder Structure

```text
<exam_dir>/corr_detailled/
├── subject_2026_TM_corr_detailled.tex   # Main XeLaTeX detailed correction
├── subject_2026_TM_corr_detailled.pdf   # Compiled PDF (run xelatex twice)
├── <exam_name>_corr_detailled.tex -> subject_2026_TM_corr_detailled.tex
├── <exam_name>_corr_detailled.pdf -> subject_2026_TM_corr_detailled.pdf
└── *.png                                # Referenced figures/graphs (e.g., exo1.png, graph_part1_gebrai.png)
```

## Key LaTeX Conventions

- Document class: `\documentclass[12pt,a4paper]{article}` with wider readability spacing `\linespread{1.5}`.
- Geometry: `a4paper, left=1cm, right=1cm, top=1cm, bottom=1cm, includehead, includefoot`.
- Uses the same Arabic RTL XeLaTeX setup (`polyglossia`, `unicode-math`, font fallbacks, `operator@font` fix, `\bacMath`, `\points`, `fancyhdr` + `lastpage`).
- Organize by `\section*{\textbf{الجزء ... (\bacMath{...} ن)}}` followed by `enumerate` / `itemize` blocks showing **every intermediate algebraic step**, justification, sign table, variation table, and embedded figures (`\includegraphics`).
- Annotate each sub-step with `\points{0.25}` etc., matching the `corr` grading scale.

## Compilation

Run XeLaTeX twice inside `<exam_dir>/corr_detailled/`:

```bash
xelatex -interaction=nonstopmode subject_2026_TM_corr_detailled.tex
xelatex -interaction=nonstopmode subject_2026_TM_corr_detailled.tex
```
