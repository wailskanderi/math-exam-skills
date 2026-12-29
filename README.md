<div dir="rtl">

# math-exam-skills

> مهارات (<bdi>Skills</bdi>) لتوليد فروض واختبارات رياضيات عربية (<bdi>RTL</bdi>) بـ <bdi>XeLaTeX</bdi>: الموضوع، سلّم التنقيط، التصحيح المفصل، عرض <bdi>HTML</bdi>، وتقرير <bdi>PDF</bdi> مع فحص تلقائي للمتطلبات. متوافقة مع <bdi>Antigravity</bdi> و<bdi>Claude Code</bdi> و<bdi>Gemini CLI</bdi> و<bdi>Codex</bdi> و<bdi>Cursor</bdi> و<bdi>Windsurf</bdi> و<bdi>GitHub Copilot</bdi> وكل وكلاء الذكاء الاصطناعي.

<p align="center" dir="ltr">
  <img src="https://img.shields.io/badge/XeLaTeX-Arabic%20RTL-008080?style=flat-square" alt="XeLaTeX">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Node.js-LTS-339933?style=flat-square&logo=node.js&logoColor=white" alt="Node.js">
  <img src="https://img.shields.io/badge/AI-Agent%20Skills-7C3AED?style=flat-square" alt="Agent Skills">
</p>

---

## ✨ محتوى المستودع (المهارات الخمس)

| المهارة (<bdi>Skill</bdi>) | المجلد الناتج | الوصف |
| :--- | :--- | :--- |
| <bdi>[`exam`](./exam/SKILL.md)</bdi> | <bdi>`<exam_dir>/exam/`</bdi> | توليد موضوع الفرض أو الاختبار باللغة العربية بصيغة <bdi>XeLaTeX</bdi> و<bdi>PDF</bdi> مع المنحنيات والرسومات |
| <bdi>[`correction`](./correction/SKILL.md)</bdi> | <bdi>`<exam_dir>/corr/`</bdi> | توليد الإجابة النموذجية وسلّم التنقيط في جدول منظم باستخدام <bdi>`tabularray`</bdi> (<bdi>`longtblr`</bdi>) |
| <bdi>[`detailled_correction`](./detailled_correction/SKILL.md)</bdi> | <bdi>`<exam_dir>/corr_detailled/`</bdi> | توليد التصحيح المفصل خطوة بخطوة مع الشروحات والتنقيط الجزئي لكل مرحلة |
| <bdi>[`presentation`](./presentation/SKILL.md)</bdi> | <bdi>`<exam_dir>/presentation/`</bdi> | توليد عرض تفاعلي <bdi>HTML</bdi> (<bdi>`index.html`</bdi>) لمناقشة الفرض داخل القسم مع ملف تشغيل مباشر |
| <bdi>[`presentation_pdf`](./presentation_pdf/SKILL.md)</bdi> | <bdi>`<exam_dir>/presentation_pdf/`</bdi> | توليد تقرير عرض حال قابل للطباعة بصيغة <bdi>PDF</bdi> (<bdi>`*_compte_rendu.tex`</bdi>) مع سكريبت التجميع |

كل مهارة تحتوي على مجلد <bdi>`references/`</bdi> يضم ملفات مرجعية حقيقية (<bdi>`.tex`</bdi> و<bdi>`.html`</bdi> و<bdi>`.sh`</bdi>) مأخوذة من نموذج جاهز لقسم **3 تقني رياضي**، حتى يحافظ وكيل الذكاء الاصطناعي على نفس التنسيق، الخطوط العربية، <bdi>`polyglossia`</bdi> + <bdi>`unicode-math`</bdi>، الجداول، وترويسة الوزارة الجزائرية.

---

## 🤖 الوكلاء المتوافقة

تعمل هذه المهارات بسلاسة مع:
- <bdi>**Antigravity**</bdi>
- <bdi>**Claude Code**</bdi>
- <bdi>**Gemini CLI**</bdi>
- <bdi>**OpenAI Codex**</bdi>
- <bdi>**Cursor**</bdi>
- <bdi>**Windsurf**</bdi>
- <bdi>**GitHub Copilot**</bdi>
- جميع وكلاء الذكاء الاصطناعي الأخرى الداعمة لملفات <bdi>`SKILL.md`</bdi>

---

## ⚙️ المتطلبات (فحص تلقائي)

قبل أن تبدأ أي مهارة بالعمل، تتحقق تلقائياً من تثبيت الأدوات التالية:

- <bdi>**Node.js**</bdi> (<bdi>`node`</bdi>)
- <bdi>**Python 3**</bdi> (<bdi>`python3`</bdi> / <bdi>`python`</bdi>)
- <bdi>**MiKTeX**</bdi> (<bdi>`miktex`</bdi> / <bdi>`initexmf`</bdi> / <bdi>`miktex-console`</bdi>)
- <bdi>**XeLaTeX**</bdi> (<bdi>`xelatex`</bdi>)

لتشغيل أداة الفحص مباشرة:

<div dir="ltr">

```bash
python3 check_prerequisites.py
```

</div>

في حال نقص أي أداة، تتعرف الأداة على نظام التشغيل (**Windows** أو **macOS** أو **Linux**) وتعرض لك روابط التحميل الرسمية مباشرة.

---

## 📁 هيكلة المجلدات الناتجة

<div dir="ltr">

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

</div>

---

## 🚀 طريقة الاستخدام السريع

1. استنساخ المستودع:

<div dir="ltr">

```bash
git clone https://github.com/wailskanderi/math-exam-skills.git
```

</div>

2. التحقق من المتطلبات:

<div dir="ltr">

```bash
cd math-exam-skills
python3 check_prerequisites.py
```

</div>

3. وجّه وكيل الذكاء الاصطناعي إلى إحدى المهارات (<bdi>`exam`</bdi>، <bdi>`correction`</bdi>، <bdi>`detailled_correction`</bdi>، <bdi>`presentation`</bdi>، أو <bdi>`presentation_pdf`</bdi>) واطلب منه إنشاء ملفات فرضك أو اختبارك.

---

## 👨‍🏫 المؤلف

من إعداد وائل سكندري (<bdi>@wailskanderi</bdi>) — استاذ تعليم ثانوي رياضيات ولاية معسكر ، الجزائر.

</div>
