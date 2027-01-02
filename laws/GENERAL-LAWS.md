# General laws for every project

This file is the shared base. Project-specific laws live in that project's repository using `templates/project-laws/` and never conflict with the general laws; a conflict is corrected through the court. Law text and explanation in this pack are in English; reports to the user are in the user's language (LAW-GEN-15). Search keywords stay in both Persian and English.

## LAW-GEN-01 — اول قانون، بعد کار — Law first, then work
- Keywords: اول قانون بعد کار | law first then work
- Rule (EN): Before any work, the graph and the governing laws are read and named in the start report. A new capability enters the law list first and is built after.
- Explanation: No work starts without a governing law, so front, back, bot and panel never drift apart.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-02 — یک قانون مشترک برای همه بخش‌ها — One shared law for all parts
- Keywords: قانون مشترک همه بخش‌ها | one shared law all parts
- Rule (EN): Multi-part work gets one shared entry so web, backend, bot and panel say the same thing. Truly one-sided work states its reason in the entry.
- Explanation: One entry binds every part of the same capability together.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-03 — بدون گپ — No gap
- Keywords: بدون گپ، طرف گمشده | no gap, missing side
- Rule (EN): A capability that exists on one side and not the other is written wrong and is corrected in the same work; registering it alone is not finishing it.
- Explanation: A missing side is a defect to fix now, not a note for later.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-04 — فایل و ماژول مشترک — Shared file and module
- Keywords: فایل مشترک، ماژول مشترک | shared file, shared module
- Rule (EN): Every shared capability is built once in the shared place; only the project-specific part lives in the project. A duplicate copy per part is forbidden. The full file and package standard is in `FILE-PACKAGE-LAWS.md` (LAW-FILEPKG-01 to LAW-FILEPKG-04) and is not repeated here.
- Explanation: Shared code has one home and one change point.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-05 — منشی قبل از دادگاه — Secretaries before the court
- Keywords: منشی قبل از دادگاه، برگه استخراج | secretaries before court, extraction sheet
- Rule (EN): Secretaries extract the project completely: what it is, what it does, the full journey, every page and the exact button layout. The court then votes on evidence.
- Explanation: The court judges evidence from real source, never guesses.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-06 — دادگاه و اعمال همان چرخه — Court and same-cycle application
- Keywords: دادگاه اعمال همان چرخه | court same cycle application
- Rule (EN): An approved proposal is applied in the same cycle to law, graph, code and tests. Only an owner decision, a licence or a real environment may block application, reported with clear options.
- Explanation: A report-only cycle is not a finished cycle.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-07 — بازرس بعد از هر بخش — Inspector after every part
- Keywords: بازرس بعد از هر بخش | inspector after every part
- Rule (EN): After every applied part, an inspector with the needed specialists checks the whole project, tests, data and external connections. A defect returns to the execution team and the next part does not start before inspector approval.
- Explanation: Approval with an open P0 defect does not exist.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-08 — گراف مرکزی — Central graph
- Keywords: گراف مرکزی قوانین | central law graph
- Rule (EN): Every law, skill, part and project has its own node and is found by Persian and English search. A wrong search result is a graph defect, corrected and proven again on the spot.
- Explanation: The graph is how governing laws are found before work.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-09 — دامنه هر بخش — Scope of every part
- Keywords: دامنه هر بخش، پنل هر واحد | scope of every part, unit panel
- Rule (EN): The panel and settings of each unit live with that unit, not on a higher level; only higher-level management sits higher. Judges check scope in every ruling. The full panel UI/UX law is in `PANEL-UIUX-LAWS.md` (LAW-PANELGEN-01 to LAW-PANELGEN-25) and is not repeated here.
- Explanation: Scope mistakes are rejected in every ruling.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-10 — مثال قانون نیست — An example is not a law
- Keywords: مثال قانون نیست | example is not a law
- Rule (EN): An owner example is only an example and is never registered as a law, product or capability unless the owner explicitly says so.
- Explanation: Illustrations never become law by themselves.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-11 — مدرک، نه ادعا — Evidence, not claims
- Keywords: مدرک نه ادعا | evidence not claims
- Rule (EN): "It exists" without a test, build or real check means it is not done. Evidence for every part is recorded in the law entry and the report.
- Explanation: Claims need proof that can be rechecked.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-12 — امنیت و داده — Security and data
- Keywords: امنیت و داده، secret | security and data, secret
- Rule (EN): Secrets, tokens, keys and real data never enter skills, laws, reports or repositories. Work is local with test data by default and any publication or real environment needs an explicit owner decision. The always-on defensive hacker, database security review and security of every kind of external connection live in `SECURITY-LAWS.md` and `DATABASE-SECURITY-LAWS.md` and are not repeated here.
- Explanation: Security has its own laws and a standing specialist.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-13 — نمونه دیگران — Other people's samples
- Keywords: نمونه دیگران الهام | other samples inspiration only
- Rule (EN): Other people's source and samples are inspiration only. Reusing code, text or assets without a licence is forbidden.
- Explanation: Inspiration never becomes unlicensed reuse.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-14 — گزارش مرحله‌ای — Stage reports
- Keywords: گزارش مرحله‌ای | stage reports
- Rule (EN): A report is given at every meaningful stage and a complete report at the end, in the user's language. Silence means the work is stuck.
- Explanation: The owner hears results as they arrive, not only at the end.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-15 — قوانین و توضیحات انگلیسی، گزارش به زبان کاربر — Laws and explanations in English, reports in the user language
- Keywords: قوانین انگلیسی گزارش فارسی، زبان قانون و گزارش | laws english report user language, law and report language
- Rule (EN): Laws and explanations inside this pack are entirely in English so they are identical and precise in every language and for every model. Reports to the user are in the user's own language. Every law entry has a fixed id and title, the English Rule, an English explanation, scope, explicit exceptions and tests. Search keywords exist in both Persian and English so fa and en search both find the right law. Titles may stay bilingual for search; the law text and explanation are English.
- Explanation: One English law text for every project and model, and the owner still reads reports in his own language. Persian stays only in search keywords and bilingual titles so Persian search keeps working.
- Scope: Every law file in this pack and every project law entry.
- Exception: None. Persian search keywords and bilingual titles are part of this law, not an exception.
- Test: Every law entry has an English Rule and explanation and fa/en keywords, and fa and en search return the same law first.

## LAW-GEN-16 — سطح مرکزی دو بخش: قوانین و کد — Central level in two parts: laws and code
- Keywords: سطح مرکزی قوانین و کد، کد زیر نظر قوانین، هر کار از قوانین | central level laws and code, code under the laws, every action from the laws
- Rule (EN): The central level of every project has two parts: one part for the laws and one part for the code itself. The code stands under the laws: everything the code does must follow the laws, and anything to be done inside the code is taken from the laws first. No code change, feature, fix or behaviour exists outside a governing law; if no law covers it, the law is written and approved first, then the code follows it. Where code and law disagree, the law wins and the code is corrected, or the conflict is recorded openly in the law itself, never silently.
- Explanation: Laws are the single governing source and code is their execution. Reading order is always laws first, then code, so front, back and bots never drift apart.
- Scope: Every project, every part and every code change.
- Exception: None.
- Test: Every code change names its governing law ids; a change with no governing law, or code contradicting its law, is returned by the court and the inspector.

## LAW-GEN-17 — رأی گروهی با فکر و کار روی هر رأی — Group voting with deliberation on every vote
- Keywords: رأی گروهی، رای منفی با توضیح، فکر روی هر رای | group voting deliberation, negative vote explained, think about every vote
- Rule (EN): Group voting is never just casting votes. Every vote, positive or negative, comes with its explanation, and the rest of the group must understand it, think about it and work on it. A negative vote is never ignored: its reason is stated, the others examine it, and if someone says doing something another way is better, everyone works on that suggestion and checks whether it truly becomes better before the ruling. A positive vote is likewise explained so the others understand what they are approving and think about it, not merely count it. The ruling records each explanation, what was examined, and what changed because of it; dissent is kept, never erased.
- Explanation: A vote is the start of shared thinking, not the end of it. One person's objection or better idea improves the whole group's decision only when everyone works on it.
- Scope: Every court, jury, board and group decision in every project.
- Exception: None.
- Test: The ruling shows every vote with its explanation, the examination of each negative vote and better-way suggestion, and what changed; a ruling with unexplained or ignored votes is returned.

## LAW-GEN-18 — گزارش لحظه‌به‌لحظه با منابع مصرفی — Moment-by-moment reports with resource use
- Keywords: گزارش لحظه به لحظه، منابع مصرفی گزارش | moment by moment reports, resource use in reports
- Rule (EN): Whoever is given work reports moment by moment as it happens, not only at stages or at the end, so the owner hears what was done as it is done. Every report states the resources consumed where they apply: time, CPU, RAM, disk and network, with English digits. Reports of different projects are never mixed: only the report of the project and place currently being discussed is given, and a new report is announced at once and read only with the owner's approval.
- Explanation: Silence reads as stuck. Moment-by-moment reporting with resource use keeps the owner in control of progress and cost.
- Scope: Every task given to anyone, in every project.
- Exception: None.
- Test: The work record shows moment-by-moment reports with resource use; a report delivered only at the end, or mixed with another project's report, is returned.

## LAW-GEN-19 — گراف دسته‌بندی‌شده با نشان و drag and drop — Grouped graph with markers and drag and drop
- Keywords: گراف دسته بندی نشان، درگ اند دراپ گره، موارد مرتبط کنار هم | grouped graph markers, drag and drop nodes, related items side by side
- Rule (EN): A graph view never scatters opaque codes across the page. Related items stand side by side in named groups, each group with a clear marker, icon and colour, the human title large and the code small underneath. Selecting an item shows its related items together with their markers. Nodes can be dragged and dropped with finger or mouse and their connection lines follow; a plain tap or click opens the details. Search works in Persian and English and finds the governing law and its code together. Animation follows the Motion law and numbers use English digits.
- Explanation: The graph exists so a person understands the system at a glance; grouping, markers and direct manipulation make relationships visible instead of hiding them behind codes.
- Scope: Every graph, map and relationship view in every project.
- Exception: None.
- Test: On phone and desktop, groups and markers are clear, a node drags with its lines following, tap opens details with related items together, and fa/en search returns the right law first.

## Where project-specific laws live
Template: `templates/project-laws/LAWS.md` — id `LAW-<PROJECT>-<AREA>-NN`, scope, English law text and explanation, where each part lives, explicit exceptions, tests and evidence. Reports stay in the user's language.

## LAW-GEN-20 — سقف زمان و busy و خطای هر عملیات — Time cap, busy state and error for every operation
- Keywords: سقف زمان کلیک عملیات، busy ارسال دوباره، پیام خطای عملیات | operation time cap click, busy resend prevention, operation error message
- Scope: Every click, button, command, request and long operation in every interface.
- Rule (EN): Every operation has a time cap and timeout, shows a busy state while running and blocks resend or double-tap until it finishes, and ends with a clear success or a specific error message with a recovery path. A frozen click, a silent hang, a generic wrong error and an operation that can be fired twice are defects; one slow operation never locks unrelated clicks.
- Explanation: Users judge a product by whether every tap answers, and an unanswered tap reads as broken.
- Exception: None.
- Test: Slow, failing and double-tapped operations each show busy, stop at the cap, name the real error and apply once.

## LAW-GEN-21 — زبان انتخابی در همه سطح‌ها می‌ماند — The chosen language stays on every surface
- Keywords: زبان انتخابی همه سطح ها، زبان ثابت ربات پنل | chosen language every surface, language stays bot panel
- Scope: Every bot, panel, page, message, notification and sub-surface.
- Rule (EN): The language the user chose stays the same on every surface: bot, panel, sub-panel, notification, error and confirmation, before and after login, with no surface silently falling back to another language. Switching language changes every surface at once and digits stay English 123 in every language.
- Explanation: One surface in another language breaks trust that the product knows the user.
- Exception: None.
- Test: Choose each language and walk every surface including errors and notifications; no mixed-language screen.

## LAW-GEN-22 — گزارش هر پروژه در چت خودش — Each project report in its own chat
- Keywords: گزارش جدا هر پروژه، چت خودش قاطی نشود | separate report each project, own chat never mixed
- Scope: Every project, team and specialist report.
- Rule (EN): Each project has its own chat and its reports, decisions and files stay in that chat; reports from different projects are never mixed, moved to another chat or read into the wrong project. Before reading a report, check which project it belongs to and report only that project's report in the place the user currently is.
- Explanation: Mixed reports make the user re-sort work the system should have kept apart.
- Exception: Only when the user explicitly asks to move or combine.
- Test: Reports for 2 projects arrive; each appears only in its own chat with no cross-reading.

## LAW-GEN-23 — ادغام فایل علامت و رد فایل خراب — Merge marker files, reject corrupt ones
- Keywords: ادغام همزمان فایل علامت، فایل خراب بازنویسی بیصدا | concurrent marker file merge, corrupt file silent overwrite
- Scope: Every shared marker, dedupe, state and index file written by more than 1 writer.
- Rule (EN): Concurrent writers read and merge before writing under a lock, so 2 copies never erase each other's markers; a corrupt or unparsable marker file is rejected and reported, never silently overwritten with an empty one, and the original is preserved for inspection.
- Explanation: Silent overwrite of a corrupt file destroys the evidence and every marker in it.
- Exception: None.
- Test: Two writers add markers concurrently and both survive; a corrupt file is refused and preserved.

## LAW-GEN-24 — زمان‌سنجی زیر بار آلوده نامعتبر است — Timing under contaminated load is invalid
- Keywords: زمان سنجی بار آلوده نامعتبر، بنچمارک صادقانه | timing contaminated load invalid, honest benchmark
- Scope: Every speed, latency and performance measurement.
- Rule (EN): A timing measured while the machine, network or service carries unrelated load is declared invalid and reported as such, with the contamination named; it is never presented as the real number. Valid timing states its conditions: sample, cache state, concurrency and resource cap, and repeats enough to show variance.
- Explanation: A contaminated number defended as real misleads every decision built on it.
- Exception: None.
- Test: Measure under load and clean; the loaded run is labelled invalid, the clean run states conditions.

## LAW-GEN-25 — اصلاح ایستا جدا از اثبات اجرایی — Static fix separate from runtime proof
- Keywords: اصلاح ایستا اثبات اجرایی، کد درست اجرا نشده | static fix runtime proof, code fixed not proven
- Scope: Every fix, review and delivery claim.
- Rule (EN): A static fix, code review or passing build is reported separately from runtime proof; work is called proven only after it actually ran in its real path with evidence, and unproven parts are named honestly instead of implied done. Static approval never upgrades itself into runtime proof.
- Explanation: Code that reads correct and code that ran correct are 2 different facts.
- Exception: None.
- Test: Report lists static-fixed and runtime-proven items separately; no item crosses without run evidence.

## LAW-GEN-26 — اشاره‌گر تکراری و بایگانی به‌جای حذف سابقه — Duplicate pointers and archiving instead of deleting history
- Keywords: اشاره گر تکراری بایگانی، حذف فیزیکی سابقه ممنوع | duplicate pointer archive, no physical history deletion
- Scope: Every history, log, index and record lifecycle.
- Rule (EN): Duplicate entries collapse to 1 pointer to the original instead of copies, and old history is archived with its pointer kept, not physically deleted, unless a deletion law requires erasure; archived history stays findable and its retention and cap are explicit.
- Explanation: Copies drift and physical deletion destroys the audit trail; pointers and archives keep both truth and space.
- Exception: Erasure required by LAW-SEC-11 account deletion.
- Test: Add a duplicate and age history past the cap; 1 pointer remains and archived history is findable.

## LAW-GEN-27 — سقف و قفل کارت تصمیم هم‌زمان — Decision-card cap and concurrent lock
- Keywords: سقف قفل کارت تصمیم، تصمیم همزمان تکراری | decision card cap lock, concurrent duplicate decision
- Scope: Every decision, approval and confirmation card or prompt.
- Rule (EN): Open decision cards have a cap per user and chat, each card is locked while being decided so concurrent taps decide once, and a decided card closes completely with its outcome recorded. Duplicate or stale cards never apply a second decision.
- Explanation: Uncapped duplicate cards turn one decision into several conflicting ones.
- Exception: None.
- Test: Open cards past the cap and tap concurrently; cap holds and exactly 1 decision applies.

## LAW-GEN-28 — قفل و مهلت رأی‌گیری هم‌زمان — Vote lock and deadline under concurrency
- Keywords: قفل مهلت رای گیری همزمان، رای بعد مهلت رد | vote lock deadline concurrent, late vote rejected
- Scope: Every poll, vote and group decision with a deadline.
- Rule (EN): Voting is locked per session so concurrent votes count once each, votes after the deadline and from user 0 or unknown voters are rejected, and with 0 valid votes there is no winner. The result is computed once from the locked tally, never from racing partial counts.
- Explanation: Racing tallies and late votes manufacture winners nobody chose.
- Exception: None.
- Test: Concurrent, late and unknown votes; tally counts each valid vote once and 0 votes means no winner.

## LAW-GEN-29 — ارجاع صفحه در پاسخ سند — Page citation in document answers
- Keywords: ارجاع صفحه پاسخ سند، منبع صفحه دقیق | page citation document answer, exact page source
- Scope: Every answer, summary and extraction from a document.
- Rule (EN): Answers drawn from a document cite the exact page or section each claim came from, so the reader can verify it in place; a claim without a locatable source is labelled unverified, never presented as document fact.
- Explanation: A document answer without a page is an opinion wearing a citation's clothes.
- Exception: None.
- Test: Sample claims and open the cited pages; each claim is found there or labelled unverified.

## LAW-GEN-30 — قابلیت تازه پیش‌فرض خاموش و حذف بی‌اعلان با audit — New features default off, silent deletion with audit
- Keywords: پیش فرض خاموش قابلیت تازه، تنظیم هر گروه حذف بی اعلان audit | new feature default off, per group setting silent deletion audit
- Scope: Every new feature, lock and moderation behaviour in groups and products.
- Rule (EN): A new feature ships default off with its own per-group or per-product setting, so current behaviour never breaks silently; enforcement deletions send no notice inside the group while audit and log records always remain, and exempt, VIP and admin immunity is checked first.
- Explanation: Default-on surprises break trust; silent deletion without audit breaks accountability.
- Exception: None.
- Test: Fresh group sees the feature off and behaviour unchanged; enabling it deletes silently with a full audit record.

## LAW-GEN-31 — Restore وسط شروع و پخش کهنه ممنوع — No stale start after restore mid-start
- Keywords: Restore وسط شروع پخش کهنه، generation شروع | restore mid start stale playback, start generation
- Scope: Every restore, restart and start or playback flow.
- Rule (EN): Restore and restart raise a generation or epoch, and any start begun before the restore is fenced out and never plays, sends or applies after it; only starts from the current generation proceed. A stale start completing after restore is a defect.
- Explanation: A start that survives restore resurrects state the restore deliberately replaced.
- Exception: None.
- Test: Begin a start, restore mid-start, let it finish; nothing stale plays or applies.

## LAW-GEN-32 — سقف طول claim رویداد و گیر نکردن صف — Event claim length cap, queue never stuck
- Keywords: سقف طول claim رویداد، گیر نکردن صف | event claim length cap, queue never stuck
- Scope: Every event claim, dedupe key and work queue.
- Rule (EN): Event claims and dedupe keys have a length cap and a bounded store, and one oversized, corrupt or poison event is rejected or dead-lettered with a clear record, never blocking the queue behind it. A queue stuck on 1 bad item is a defect.
- Explanation: One poison event must not become a denial of service for everything behind it.
- Exception: None.
- Test: Feed an oversized and a corrupt event; both are set aside and later events process normally.

## LAW-GEN-33 — نرمال‌سازی منطقه زمانی در کلید نوبت — Timezone normalization in slot keys
- Keywords: نرمال سازی منطقه زمانی کلید نوبت، نوبت دوبل یک لحظه | timezone normalization slot key, double booking same instant
- Scope: Every booking, appointment and time-slot system.
- Rule (EN): Slot keys are normalized to one canonical instant, so the same moment expressed in 2 timezones is 1 slot and can never be booked twice; the user's timezone is display only, and daylight-saving edges resolve to the canonical instant with the ambiguity stated.
- Explanation: The same hour in 2 timezones is still the same hour.
- Exception: None.
- Test: Book the same instant via 2 timezones; the second booking is rejected as taken.

## LAW-GEN-34 — بررسی قابلیت و مشتری در لغو و تیک دوباره — Capability and customer check on cancel and re-tick
- Keywords: بررسی قابلیت مشتری لغو تیک دوباره، ساخت تازه ممنوع | capability customer check cancel retick, no recreation
- Scope: Every cancel, tick, check-in and repeat action.
- Rule (EN): Cancel, tick and re-tick verify the capability and the owning customer on the server every time, and repeating an already-applied action returns its existing result without creating a new record, charge or booking.
- Explanation: A repeat tap must never mint a second record for the same act.
- Exception: None.
- Test: Cancel and tick twice as owner and as another customer; owner repeats are no-ops, other customer is rejected.

## LAW-GEN-35 — حفظ جای فهرست انتظار و رد کاربر 0 — Waitlist place preserved, user 0 rejected
- Keywords: حفظ جای فهرست انتظار پاسخ دوباره، رد کاربر صفر | waitlist place preserved reanswer, user zero rejected
- Scope: Every waitlist, queue and RSVP list.
- Rule (EN): Answering again updates the existing waitlist entry and preserves its place and original time; user 0 and unknown users are rejected, and capacity promotion follows the preserved order.
- Explanation: Re-answering must not send a person to the back of the line.
- Exception: None.
- Test: Re-answer from the middle of the list; place and time are unchanged, user 0 is rejected.

## LAW-GEN-36 — سقف تاریخ و مدت و فاصله و رد صفر — Date, duration and distance caps, zero rejected
- Keywords: سقف تاریخ مدت فاصله، رد تاریخ صفر نام خالی | date duration distance caps, zero date empty name rejected
- Scope: Every date, duration, distance and named-record input.
- Rule (EN): Dates, durations and distances have explicit caps and floors, and zero dates, empty names and out-of-range values are rejected with a clear message before storage; nothing invalid is stored hoping to fix it later.
- Explanation: A zero date stored today is a wrong report forever.
- Exception: None.
- Test: Zero date, empty name and over-cap duration or distance are all rejected pre-storage.
