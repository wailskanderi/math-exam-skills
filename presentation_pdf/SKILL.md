---
name: presentation_pdf
description: Create a printable Arabic RTL PDF review report folder (matching 3TM/1T_1D_3TM/presentation_pdf) using XeLaTeX with a technical summary card, session timeline, common errors, and compile script.
---

# Presentation PDF Skill

Creates the `<exam_dir>/presentation_pdf/` folder modeled after `3TM/1T_1D_3TM/presentation_pdf/`.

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

## Reference Files

Before generating the review report PDF, read and follow the exact layout, preamble, and compile script from:
- `references/1T_1D_3TM_compte_rendu.tex`
- `references/compile_presentation_pdf.sh`

## Output Folder Structure

```text
<exam_dir>/presentation_pdf/
├── <exam_name>_compte_rendu.tex       # Main XeLaTeX review report source
├── <exam_name>_compte_rendu.pdf       # Compiled PDF (run xelatex twice)
├── <exam_name>_presentation.pdf -> <exam_name>_compte_rendu.pdf   # Symlink
├── compile_presentation_pdf.sh        # Executable compilation helper script
├── *.png                              # Copied graph/curve assets
└── faute_*.jpg                        # Optional common student-error photos
```

## Key LaTeX Conventions

- Document class: `\documentclass[12pt,a4paper]{article}`, `\linespread{1.18}`, `\pagestyle{empty}`.
- Geometry: `a4paper, left=1.2cm, right=1.2cm, top=1cm, bottom=1cm`.
- Arabic RTL setup with `polyglossia` (`numerals=maghrib`), `unicode-math` (`Latin Modern Math`), `Amiri` / `DejaVu Sans` fallback, and `operator@font` fix.
- Header box (`headerbox` via `tcolorbox`, `colback=yellow!12`, `colframe=yellow!40`) repeated at the top of report pages.
- Content sections:
  1. Technical card (`بطاقة تقنية لعرض حال الفرض`) & targeted competencies.
  2. Session timeline table (`tblr` from `tabularray`) with duration, content, and phase.
  3. General remarks & statistics on student performance.
  4. Common errors analysis with embedded `faute_*.jpg` images (if available).
  5. Curves & methodological recommendations.

## Compilation

Make `compile_presentation_pdf.sh` executable (`chmod +x`) and run it:

```bash
./compile_presentation_pdf.sh
```
