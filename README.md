# math-exam-skills

> مهارات (Skills) لتوليد فروض واختبارات رياضيات عربية (RTL) بـ XeLaTeX: الموضوع، سلّم التنقيط، التصحيح المفصل، عرض HTML، وتقرير PDF مع فحص تلقائي للمتطلبات. متوافقة مع Antigravity وClaude Code وGemini CLI وCodex وCursor وWindsurf وGitHub Copilot وكل وكلاء الذكاء الاصطناعي.

![XeLaTeX](https://img.shields.io/badge/XeLaTeX-Arabic%20RTL-008080?style=flat-square)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-LTS-339933?style=flat-square&logo=node.js&logoColor=white)
![Agent Skills](https://img.shields.io/badge/AI-Agent%20Skills-7C3AED?style=flat-square)

---

## ✨ What's Included

| Skill | Output Folder | Description |
| :--- | :--- | :--- |
| [`exam`](./exam/SKILL.md) | `<exam_dir>/exam/` | Arabic RTL XeLaTeX exam subject (`subject_2026_TM.tex` + PDF + graph assets) |
| [`correction`](./correction/SKILL.md) | `<exam_dir>/corr/` | Official grading scale & concise correction table using `tabularray` (`longtblr`) |
| [`detailled_correction`](./detailled_correction/SKILL.md) | `<exam_dir>/corr_detailled/` | Step-by-step detailed correction with full derivations & inline point badges |
| [`presentation`](./presentation/SKILL.md) | `<exam_dir>/presentation/` | Self-contained interactive RTL HTML slide presentation (`index.html`) + launcher |
| [`presentation_pdf`](./presentation_pdf/SKILL.md) | `<exam_dir>/presentation_pdf/` | Printable XeLaTeX PDF review report (`*_compte_rendu.tex` + PDF + compile script) |

Each skill includes its own `references/` folder with real, working `.tex` / `.html` / `.sh` reference files so AI agents preserve exact RTL layouts, font fallback chains, `polyglossia` + `unicode-math` fixes, `tabularray` borders, and `tcolorbox` headers.

---

## 🤖 Compatible AI Agents

Works seamlessly with:
- **Antigravity**
- **Claude Code**
- **Gemini CLI**
- **OpenAI Codex**
- **Cursor**
- **Windsurf**
- **GitHub Copilot**
- Any other agentic AI that supports `SKILL.md` skills

---

## ⚙️ Prerequisites (Automatic Check)

Before any skill executes, it checks that the following tools are installed:

- **Node.js** (`node`)
- **Python 3** (`python3` / `python`)
- **MiKTeX** (`miktex` / `initexmf` / `miktex-console`)
- **XeLaTeX** (`xelatex`)

Run the included OS-aware checker:

```bash
python3 check_prerequisites.py
```

If anything is missing, it detects your OS (`Linux`, `macOS`, or `Windows`) and prints the official public download links automatically.

---

## 📁 Typical Generated Output

```text
<exam_dir>/
├── exam/
│   ├── subject_2026_TM.tex
│   ├── subject_2026_TM.pdf
│   └── graph_part1_gebrai.png
├── corr/
│   ├── subject_2026_TM_corr.tex
│   ├── subject_2026_TM_corr.pdf
│   └── ...
├── corr_detailled/
│   ├── subject_2026_TM_corr_detailled.tex
│   ├── subject_2026_TM_corr_detailled.pdf
│   └── ...
├── presentation/
│   ├── index.html
│   ├── open_presentation.sh
│   └── ...
└── presentation_pdf/
    ├── <exam_name>_compte_rendu.tex
    ├── <exam_name>_compte_rendu.pdf
    ├── <exam_name>_presentation.pdf -> <exam_name>_compte_rendu.pdf
    └── compile_presentation_pdf.sh
```

---

## 🚀 Quick Start

1. Clone this repository:
   ```bash
   git clone https://github.com/wailskanderi/math-exam-skills.git
   ```
2. Verify prerequisites:
   ```bash
   cd math-exam-skills
   python3 check_prerequisites.py
   ```
3. Point your AI agent to any skill folder (`exam`, `correction`, `detailled_correction`, `presentation`, or `presentation_pdf`) and ask it to generate your exam package!

---

## 📜 Author

Created by **Wail Skanderi** (`@wailskanderi`) — Wilaya 29 (Mascara), Algeria.
