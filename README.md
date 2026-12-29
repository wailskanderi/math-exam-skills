# math-exam-skills

> مهارات (Skills) لتوليد فروض واختبارات رياضيات عربية (RTL) بـ XeLaTeX: الموضوع، سلّم التنقيط، التصحيح المفصل، عرض HTML، وتقرير PDF مع فحص تلقائي للمتطلبات. متوافقة مع Antigravity وClaude Code وGemini CLI وCodex وCursor وWindsurf وGitHub Copilot وكل وكلاء الذكاء الاصطناعي.

![XeLaTeX](https://img.shields.io/badge/XeLaTeX-Arabic%20RTL-008080?style=flat-square)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-LTS-339933?style=flat-square&logo=node.js&logoColor=white)
![Agent Skills](https://img.shields.io/badge/AI-Agent%20Skills-7C3AED?style=flat-square)

---

## ✨ محتوى المستودع (المهارات الخمس)

| المهارة (Skill) | المجلد الناتج | الوصف |
| :--- | :--- | :--- |
| [`exam`](./exam/SKILL.md) | `<exam_dir>/exam/` | توليد موضوع الفرض أو الاختبار باللغة العربية (RTL) بصيغة XeLaTeX وPDF مع المنحنيات والرسومات |
| [`correction`](./correction/SKILL.md) | `<exam_dir>/corr/` | توليد الإجابة النموذجية وسلّم التنقيط في جدول منظم باستخدام `tabularray` (`longtblr`) |
| [`detailled_correction`](./detailled_correction/SKILL.md) | `<exam_dir>/corr_detailled/` | توليد التصحيح المفصل خطوة بخطوة مع الشروحات والتنقيط الجزئي لكل مرحلة |
| [`presentation`](./presentation/SKILL.md) | `<exam_dir>/presentation/` | توليد عرض تفاعلي HTML (`index.html`) لمناقشة الفرض داخل القسم مع ملف تشغيل مباشر |
| [`presentation_pdf`](./presentation_pdf/SKILL.md) | `<exam_dir>/presentation_pdf/` | توليد تقرير عرض حال قابل للطباعة بصيغة PDF (`*_compte_rendu.tex`) مع سكريبت التجميع |

كل مهارة تحتوي على مجلد `references/` يضم ملفات مرجعية حقيقية (`.tex` و`.html` و`.sh`) مأخوذة من نموذج جاهز لـ **3 تقني رياضي**، حتى يحافظ وكيل الذكاء الاصطناعي على نفس التنسيق، الخطوط العربية، `polyglossia` + `unicode-math`، الجداول، وترويسة الوزارة الجزائرية.

---

## 🤖 الوكلاء المتوافقة

تعمل هذه المهارات بسلاسة مع:
- **Antigravity**
- **Claude Code**
- **Gemini CLI**
- **OpenAI Codex**
- **Cursor**
- **Windsurf**
- **GitHub Copilot**
- جميع وكلاء الذكاء الاصطناعي الأخرى الداعمة لملفات `SKILL.md`

---

## ⚙️ المتطلبات (فحص تلقائي)

قبل أن تبدأ أي مهارة بالعمل، تتحقق تلقائياً من تثبيت الأدوات التالية:

- **Node.js** (`node`)
- **Python 3** (`python3` / `python`)
- **MiKTeX** (`miktex` / `initexmf` / `miktex-console`)
- **XeLaTeX** (`xelatex`)

لتشغيل أداة الفحص مباشرة:

```bash
python3 check_prerequisites.py
```

في حال نقص أي أداة، تتعرف الأداة على نظام التشغيل (**Windows** أو **macOS** أو **Linux**) وتعرض لك روابط التحميل الرسمية مباشرة.

---

## 📁 هيكلة المجلدات الناتجة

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

## 🚀 طريقة الاستخدام السريع

1. استنساخ المستودع:
   ```bash
   git clone https://github.com/wailskanderi/math-exam-skills.git
   ```
2. التحقق من المتطلبات:
   ```bash
   cd math-exam-skills
   python3 check_prerequisites.py
   ```
3. وجّه وكيل الذكاء الاصطناعي إلى إحدى المهارات (`exam`، `correction`، `detailled_correction`، `presentation`، أو `presentation_pdf`) واطلب منه إنشاء ملفات فرضك أو اختبارك.

---

## 👨‍🏫 المؤلف

من إعداد **وائل سكندري** (`@wailskanderi`) — ولاية معسكر (29)، الجزائر.
