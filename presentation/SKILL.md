---
name: presentation
description: Create an interactive HTML presentation webapp folder (matching 3TM/1T_1D_3TM/presentation) with slides, graphs, student common-error images, and a launcher script.
---

# Presentation Skill

Creates the `<exam_dir>/presentation/` folder modeled after `3TM/1T_1D_3TM/presentation/`.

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

Before generating the HTML presentation, read and follow the exact structure and styling from:
- `references/index.html`
- `references/open_presentation.sh`

## Output Folder Structure

```text
<exam_dir>/presentation/
├── index.html                 # Self-contained RTL Arabic slide presentation webapp
├── open_presentation.sh       # Launcher script opening index.html in the default browser
├── *.png                      # Copied graph/curve images from exam/ and corr/
└── faute_*.jpg                # Optional student common-error photos copied from fautes/
```

## Key Guidelines

- Build a clean, responsive, RTL (`dir="rtl" lang="ar"`) single-file `index.html` presentation covering:
  1. Title & exam metadata card (school, teacher, level, academic year, duration).
  2. Learning objectives / competencies targeted.
  3. Statistics overview (if grading data/Excel exists).
  4. Step-by-step correction slides mirroring `corr_detailled/` with clean math rendering.
  5. Common student errors section referencing `faute_*.jpg` images (if available).
  6. Key graphs/figures (`exo1.png`, `graph_part1_gebrai.png`, etc.).
- Include keyboard navigation (`ArrowLeft` / `ArrowRight`), slide counter, and fullscreen toggle.
- Create `open_presentation.sh` (`chmod +x`) to open `index.html` using `xdg-open` / `sensible-browser` / `firefox` / `google-chrome`.
