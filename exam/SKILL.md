---
name: exam
description: Create an Arabic RTL high-school mathematics exam folder (matching 3TM/1T_1D_3TM/exam) using XeLaTeX with polyglossia, unicode-math, TikZ/pgfplots, tcolorbox headers, and GeoGebra/PNG graph assets.
---

# Exam Skill

Creates the `<exam_dir>/exam/` folder modeled after `3TM/1T_1D_3TM/exam/`.

## Step 0: Mandatory Prerequisite Check

Before doing anything else, verify that **Node.js**, **Python**, **MiKTeX**, and **XeLaTeX** are installed:

```bash
python3 ../check_prerequisites.py
```

(Or from the repo root: `python3 check_prerequisites.py`.)

If any required tool is missing, **stop immediately** and present the user with the official public download links for their operating system:

- **Node.js**: https://nodejs.org/en/download
- **Python**: https://www.python.org/downloads/
- **MiKTeX**:
  - Windows / macOS: https://miktex.org/download
  - Linux: https://miktex.org/howto/install-miktex-unx
- **XeLaTeX**: Included with MiKTeX (or TeX Live: https://tug.org/texlive/ / MacTeX: https://tug.org/mactex/)

Do not proceed until the prerequisites are installed or the user explicitly instructs otherwise.

## Reference Template

Before generating the exam `.tex` file, read and follow the exact layout, preamble, and styling from:
- `references/subject_2026_TM.tex`

## Output Folder Structure

```text
<exam_dir>/exam/
├── subject_2026_TM.tex          # Main XeLaTeX source (or rename per exam metadata)
├── subject_2026_TM.pdf          # Compiled PDF (run xelatex twice for LastPage)
├── <exam_name>.tex -> subject_2026_TM.tex   # Optional symlink
├── <exam_name>.pdf -> subject_2026_TM.pdf   # Optional symlink
└── *.png / *.ggb                # Optional graph/figure assets (e.g., graph_part1_gebrai.png)
```

## Key LaTeX Conventions

- Document class: `\documentclass[12pt,a4paper]{article}` with `\linespread{1.08}`.
- Geometry: `a4paper, left=1cm, right=1cm, top=0.5cm, bottom=0.5cm, includehead, includefoot`.
- Packages: `amsmath` (`fleqn`), `amssymb`, `tikz`, `graphicx`, `pgfplots` (`compat=1.18`), `tabularx`, `array`, `xcolor`, `tcolorbox` (`skins`), `enumitem`, `fancyhdr`, `lastpage`, `unicode-math`, `polyglossia`.
- Language & Fonts:
  - `\setmainlanguage[numerals=maghrib]{arabic}` and `\setotherlanguage{french}`.
  - Math font fallback chain: `Cambria Math` → `TeX Gyre Pagella Math` → `Latin Modern Math`.
  - Arabic font fallback chain: `Arabic Transparent` → `Amiri` → `Noto Sans Arabic`.
  - Fix `polyglossia` operator font override: `\def\operator@font{\mathgroup\symoperators}`.
- Helper macros:
  - `\bacMath{...}` for inline display-style math wrapped in `\mbox{\ensuremath{\displaystyle #1}}`.
  - `\points{...}` for right-aligned point annotations `\hfill \text{(\bacMath{#1} ن)}`.
  - `\partHeader{...}` using an `exobox` (`gray!15`, sharp corners, no border).
- Official header block on page 1 (`\thispagestyle{plain}`): Republic / Ministry centered, then Directorate & High School, Exam Title & Academic Year, Stream & Duration.
- Running header/footer on subsequent pages via `fancyhdr` with `صفحة \thepage\ من \pageref{LastPage}`.

## Compilation

Run XeLaTeX twice inside `<exam_dir>/exam/`:

```bash
xelatex -interaction=nonstopmode subject_2026_TM.tex
xelatex -interaction=nonstopmode subject_2026_TM.tex
```
