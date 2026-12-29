---
name: correction
description: Create an Arabic RTL official grading scale and concise correction folder (matching 3TM/1T_1D_3TM/corr) using XeLaTeX and tabularray longtblr.
---

# Correction Skill

Creates the `<exam_dir>/corr/` folder modeled after `3TM/1T_1D_3TM/corr/`.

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

Before generating the correction `.tex` file, read and follow the exact layout, preamble, and `longtblr` grading table styling from:
- `references/subject_2026_TM_corr.tex`

## Output Folder Structure

```text
<exam_dir>/corr/
├── subject_2026_TM_corr.tex     # Main XeLaTeX correction & grading scale
├── subject_2026_TM_corr.pdf     # Compiled PDF (run xelatex twice)
├── <exam_name>_corr.tex -> subject_2026_TM_corr.tex   # Optional symlink
├── <exam_name>_corr.pdf -> subject_2026_TM_corr.pdf   # Optional symlink
└── *.png / *.ggb                # Referenced curves/figures (e.g., exo1.png, graph_part1_gebrai.png)
```

## Key LaTeX Conventions

- Shares the same Arabic RTL XeLaTeX preamble as `exam` (`polyglossia` with `numerals=maghrib`, `unicode-math`, font fallback chains, `operator@font` fix, `\bacMath`, `fancyhdr` + `lastpage`).
- Geometry: `a4paper, left=1cm, right=1cm, top=0.8cm, bottom=0.8cm, includehead, includefoot`.
- Additional packages: `tabularray`, `siunitx` (for `\num{0.25}` grading values), `pifont`.
- Suppress default `tabularray` continuation/caption labels using `\DefTblrTemplate{...}{default}{}`.
- Grading table structure using `longtblr`:
  - `colspec = {|[1pt]Q[l, 1.3cm]|X[l]|Q[c, 1.8cm]|Q[c, 1.4cm]|}`
  - Columns: question number (`\RL{1)}`), answer elements (`عناصر الإجابة`), partial score (`مجزأة`), and total score (`المجموع`).
  - Include a `remark{ملاحظة}` such as `تُقبل كل طريقة صحيحة أخرى.`.
- Ensure partial scores sum accurately to the total score of each part and the exam (e.g. `20/20`).

## Compilation

Run XeLaTeX twice inside `<exam_dir>/corr/`:

```bash
xelatex -interaction=nonstopmode subject_2026_TM_corr.tex
xelatex -interaction=nonstopmode subject_2026_TM_corr.tex
```
