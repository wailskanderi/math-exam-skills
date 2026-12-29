#!/bin/bash
set -e
export PATH="$HOME/bin:$PATH"
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"

echo "Compiling 1T_1D_3TM_compte_rendu.tex..."
xelatex -interaction=nonstopmode 1T_1D_3TM_compte_rendu.tex
xelatex -interaction=nonstopmode 1T_1D_3TM_compte_rendu.tex
ln -sf 1T_1D_3TM_compte_rendu.pdf 1T_1D_3TM_presentation.pdf
echo "Presentation PDF compiled successfully: 1T_1D_3TM_presentation.pdf"
