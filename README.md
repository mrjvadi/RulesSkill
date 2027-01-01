# RulesSkill — بسته کلی قوانین و اسکیل‌ها برای هر پروژه

این بسته جدا از هر برنامه و پروژه مشخص است: قوانین کلی پلتفرم، روش گراف، منشی‌ها، دادگاه، هیئت مدیره، متخصص‌ها و بازرس، تا برای پروژه بعدی هم بدون توضیح از اول استفاده شود.

قانون خاص هر پروژه داخل مخزن همان پروژه ثبت می‌شود، نه اینجا. این بسته فقط بیس مشترک و قالب ثبت قانون خاص را می‌دهد.

## ساختار

- `laws/GENERAL-LAWS.md` — قوانین کلی همه پروژه‌ها
- `laws/PANEL-UIUX-LAWS.md` — قوانین عمومی سخت UI/UX هر پنل (LAW-PANELGEN-01 تا LAW-PANELGEN-25)
- `laws/FILE-PACKAGE-LAWS.md` — استاندارد فایل و package هر پروژه (LAW-FILEPKG-01 تا LAW-FILEPKG-04)
- `laws/DATABASE-SECURITY-LAWS.md` — بررسی امنیتی SQL و دیتابیس (LAW-DBSEC-01 تا LAW-DBSEC-06)
- `laws/SECURITY-LAWS.md` — هکر دفاعی همیشه‌حاضر و امنیت هر گونه اتصال خارجی (LAW-SEC-01 تا LAW-SEC-02 و LAW-EXTCONN-01 تا LAW-EXTCONN-03)
- `skills/pack-rules/` — قوانین، ترتیب خواندن، ثبت قانون تازه، no-gap
- `skills/pack-graph/` — گراف و روش جست‌وجو و اثبات ثبت
- `skills/pack-secretaries/` — منشی‌های تحقیق و برگه استخراج کامل
- `skills/pack-court/` — دادگاه، قاضی‌ها، هیئت، رای و اعمال همان چرخه
- `skills/pack-board/` — هیئت مدیره هر بخش و حدود اختیار
- `skills/pack-specialists/` — متخصص‌ها چطور بالا می‌آیند
- `skills/pack-inspector/` — بازرس بعد از هر بخش، تا تایید
- `skills/pack-project-onboarding/` — گرفتن پروژه تازه با این بسته
- `skills/pack-models/` — مدل ربات، وب/پنل، بک‌اند و پروژه کامل
- `skills/pack-panel-uiux/` — ساخت هر پنل وب/موبایل/داشبورد/کنسول مشتری با قوانین سخت UI/UX
- `skills/pack-bot-ui/` — ساخت UI و دکمه هر ربات چت با قوانین متن و دکمه
- `skills/pack-database-security/` — بررسی امنیتی SQL و دیتابیس با متخصص امنیت و متخصص دیتابیس
- `templates/project-laws/` — قالب خالی رجیستری قوانین و گراف هر پروژه
- `templates/reports/` — قالب گزارش منشی، دادگاه، بازرس و تصمیم مالک
- `tools/graph_build.py` — سازنده گراف از رجیستری قوانین و اسکیل‌ها
- `tools/test_graph_build.py` — تست جستجوی fa/en و سلامت بسته

## ترتیب خواندن

1. `laws/GENERAL-LAWS.md` و `laws/FILE-PACKAGE-LAWS.md` و `laws/SECURITY-LAWS.md` و برای پنل `laws/PANEL-UIUX-LAWS.md` و برای دیتابیس `laws/DATABASE-SECURITY-LAWS.md`
2. `skills/pack-rules/SKILL.md` و `skills/pack-graph/SKILL.md`
3. مدل پروژه از `skills/pack-models/SKILL.md` و برای پنل `skills/pack-panel-uiux/SKILL.md` و برای ربات `skills/pack-bot-ui/SKILL.md` و برای دیتابیس `skills/pack-database-security/SKILL.md`
4. منشی‌ها، دادگاه، هیئت مدیره، متخصص‌ها و بازرس به ترتیب کار

## ساخت گراف قالب

```bash
python3 tools/graph_build.py --project templates/project-laws
```

برای پروژه واقعی، پوشه `templates/project-laws/` در مخزن همان پروژه کپی و قانون‌های خاص همان پروژه داخلش ثبت می‌شود، بعد سازنده گراف روی همان پوشه اجرا می‌شود.

جست‌وجوی گراف با عنوان و کلیدواژه فارسی و انگلیسی:

```bash
python3 tools/graph_build.py --project templates/project-laws --search "بریدگی برچسب پنل"
python3 tools/graph_build.py --project templates/project-laws --search "panel label truncation"
python3 tools/graph_build.py --check
```

## نسخه‌بندی و به‌روزرسانی

- نسخه فعلی بسته در `VERSION` است. هر پروژه مصرف‌کننده نسخه و کامیت بسته‌ای را که گرفته در پروفایل قوانین خودش ثبت می‌کند.
- شناسه قانون هرگز دوباره استفاده نمی‌شود؛ قانون کناررفته `superseded` می‌شود و جانشینش نام برده می‌شود.
- به‌روزرسانی بسته در پروژه مصرف‌کننده از راه دادگاه همان پروژه می‌رود: تفاوت نسخه‌ها خوانده، تعارض با قانون خاص اصلاح و گراف و جست‌وجوی fa/en دوباره اثبات می‌شود. به‌روزرسانی بی‌صدا ممنوع است.
- این بسته سطح UI اجرایی ندارد؛ سازنده گراف فقط فایل می‌سازد. هر نمایش گراف آینده تابع `laws/PANEL-UIUX-LAWS.md` و اسکیل `skills/pack-panel-uiux/` است.

## قاعده‌ها

- مثال مالک قانون نیست.
- secret، توکن، کلید و داده واقعی در این بسته و گزارش‌ها نمی‌آید.
- نمونه دیگران فقط الهام است؛ بازاستفاده بدون مجوز ممنوع.
- گزارش مرحله‌ای در هر مرحله معنادار و گزارش کامل در پایان.
