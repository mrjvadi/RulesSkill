# General security and defensive hacker laws

These laws cover every project and all its parts and depend on no specific project. Project-specific laws live in that project's repository and never conflict with these laws; a conflict is corrected through the court. Law text and explanation are in English; reports are in the user's language (LAW-GEN-15). Keywords stay in Persian and English.

## LAW-SEC-01 — هکر دفاعی همیشه حاضر — Always-on defensive hacker
- Keywords: هکر دفاعی همیشه حاضر، متخصص امنیتی ثابت | always-on defensive hacker, standing security specialist
- Scope: All parts; extraction, court, execution and inspection of every part.
- Rule (EN): A standing defensive hacker, separate from the author, is present in extraction, court, execution and inspection of every part, maps the attack surface from the start, and works only locally on our own system with test data.
- Explanation: The defensive hacker only works on our own system, locally, with test data; external attacks and touching real tokens, servers and keys are forbidden.
- Exception: None.
- Test: Defensive hacker role name and attack surface in the secretary sheet, court ruling and inspector report of every part.

## LAW-SEC-02 — تست منفی امنیتی و دروازه P0 — Security negative tests and the P0 gate
- Keywords: تست منفی امنیتی، دروازه P0، dissent امنیتی | security negative tests, P0 gate, security dissent
- Scope: All parts, including database, panel, bot, backend and support.
- Rule (EN): The defensive hacker runs local negative tests for forgery, replay, cross-tenant access, confirmation and quota bypass, stale callback and buttons, injection, SSRF, traversal, secret and data leakage, money, deletion and broadcast abuse, and data extraction through support or agents; a P0 finding closes delivery and the next part, and security dissent is recorded and never deleted.
- Explanation: Security dissent stays recorded even when the court rules against it.
- Exception: None.
- Test: Negative test list per part with results, evidence, finding status and recorded dissent.

## LAW-EXTCONN-01 — امنیت اتصال خارجی، هر گونه بدون استثنا — External connection security, every kind without exception
- Keywords: امنیت اتصال خارجی، هر اتصال شبکه‌ای | external connection security, every network connection
- Scope: Every kind of external connection in all parts.
- Rule (EN): Every kind of external connection without exception is under the security law; owner, purpose and data in and out are registered, only necessary data and least privilege are sent, and an unregistered connection is a defect.
- Explanation: API, webhook, websocket, messenger, payment, email, file, CDN, download, upload, AI service and every other network connection are all covered.
- Exception: None.
- Test: Complete external connection list with owner, purpose and data in and out, and no unregistered connection in code or network.

## LAW-EXTCONN-02 — وب‌هوک و SSRF و احراز اتصال — Webhook SSRF and connection authentication
- Keywords: وب‌هوک و SSRF، امضای پیام و replay | webhook SSRF, message signature replay
- Scope: Every inbound and outbound external connection.
- Rule (EN): Every external connection has authentication, message signature, replay and time checks, TLS, destination and redirect validation, and SSRF, traversal and DNS rebinding closed; input shape, size and file type are validated and secrets stay out of code and logs with a clear key rotation rule.
- Explanation: Internal and private destinations are unreachable through an external connection.
- Exception: None.
- Test: Negative tests for forged messages, replay, internal destinations, private redirects and invalid file type and size, with test data locally.

## LAW-EXTCONN-03 — قطع و خطا و سقف اتصال خارجی — External connection failure and limits
- Keywords: قطع سرویس خارجی، timeout retry idempotency، سقف هزینه اتصال | external service outage, timeout retry idempotency, connection cost cap
- Scope: Every external connection.
- Rule (EN): Every external connection has timeout, bounded retry, idempotency, rate limit, cost cap and quota; failure is fail-closed for money and access, a broken external response is never valid data, and the standing defensive hacker reviews every new or changed connection before delivery.
- Explanation: Connection logs and audit carry no sensitive data or secrets.
- Exception: None.
- Test: Negative tests for broken responses, service outage, repeated retry and cost and quota caps, with test data locally.

## LAW-SEC-03 — تصمیم تنبیهی بدون داده لازم ممنوع — No punitive decision without the required data
- Keywords: تصمیم تنبیهی fail-closed، داده لازم حکم | punitive decision fail-closed, required decision data
- Scope: Every ban, mute, delete, penalty, charge and access decision.
- Rule (EN): When the data required for a punitive or money decision is missing, unknown or unverified, the decision is fail-closed: no punitive action, no stored verdict and disposition unknown, with a clear log of what was missing. A fallback score or default never substitutes for the required evidence, and exempt, admin and VIP protections are checked before any action.
- Explanation: Punishing on missing evidence harms the innocent and cannot be undone cleanly.
- Exception: None.
- Test: Negative tests remove each required input and prove 0 punitive actions and 0 stored verdicts.

## LAW-SEC-04 — ارجاع تک‌مصرف کوتاه‌عمر برای استریم — Single-use short-lived stream references
- Keywords: ارجاع تک مصرف استریم، لینک کوتاه عمر | single-use stream reference, short-lived link
- Scope: Every stream, download, playback and file-delivery reference.
- Rule (EN): Access to a stream or file is granted through a single-use, short-lived reference bound to the user, the item and the purpose, stored only as a hash, expiring in minutes and burned on first use. A reusable or guessable link, and identity or price trusted from the link itself, are defects; reuse, expiry and cross-user use are rejected.
- Explanation: A leaked permanent link is permanent access for everyone.
- Exception: None.
- Test: Reuse, expired, forged and other-user references are rejected; first valid use succeeds once.

## LAW-SEC-05 — هویت فقط از پاکت امضاشده — Identity only from the signed envelope
- Keywords: هویت پاکت امضاشده، بدنه درخواست هویت نیست | signed envelope identity, request body is not identity
- Scope: Every service message, event and internal request.
- Rule (EN): Identity, tenant and instance come only from the authenticated credential or signed envelope, never from fields inside the request body. A body that claims another user, tenant, instance, price or permission is ignored for identity and rejected when it conflicts; unsigned, forged and replayed envelopes never execute.
- Explanation: Anything inside the body is attacker-controlled until the envelope proves who sent it.
- Exception: None.
- Test: Forged body identity, unsigned and replayed envelopes are rejected; signed identity wins over body claims.

## LAW-SEC-06 — instance_id در همه رکوردها — instance_id on every record
- Keywords: instance_id همه رکوردها، تست دسترسی نمونه دیگر | instance_id every record, cross-instance negative test
- Scope: Every multi-instance record, table, cache key, file and log line.
- Rule (EN): Every record carries its instance_id, set from the credential and enforced on read, write and delete with row-level security or a proven equivalent. A record without instance_id is a defect, and access from another instance is rejected on the server even when an id is guessed or leaked.
- Explanation: Isolation that depends on the interface hiding rows is not isolation.
- Exception: Truly global reference data, named explicitly in the law registry with no user data.
- Test: Two-instance negative tests prove cross-instance read, write and delete all fail.

## LAW-SEC-07 — رضایت 2 طرف برای اتصال دوباره و اشتراک عمومی — Two-sided consent for reconnection and public sharing
- Keywords: رضایت دو طرف اتصال دوباره، اشتراک عمومی رضایت | two-sided consent reconnection, public sharing consent
- Scope: Every reconnection, continuation, undo of an ending and public sharing between 2 people.
- Rule (EN): Reconnecting 2 people, continuing after an ending, undoing an ending and sharing anything publicly require the explicit consent of both sides, requested and accepted separately; one side can never reconnect, continue or publish alone, silence is not consent, and block, report and exit stay free and immediate. Consent defaults off and can be withdrawn.
- Explanation: One-sided reconnection and publishing turn a private interaction into exposure the other side never chose.
- Exception: None.
- Test: One-sided, silent and withdrawn-consent attempts all fail; both-sided acceptance succeeds once.

## LAW-SEC-08 — hash و انقضا و سقف به جای متن خام — Hash, expiry and cap instead of raw text
- Keywords: hash انقضا سقف داده نگهداری، متن خام ممنوع | retained data hash expiry cap, no raw text
- Scope: Every retained code, link, token, dedupe key and sensitive value.
- Rule (EN): Retained sensitive values are stored only as a hash, never as raw text, with an expiry and a size or count cap enforced by the system; expired entries are deleted by rule, not by hand. A store that keeps raw codes, links or tokens, or grows without expiry and cap, is a defect.
- Explanation: What is not stored raw cannot leak raw, and unbounded retention turns a helper table into a liability.
- Exception: None.
- Test: Inspect storage for raw values, prove expiry deletion and cap enforcement at the limit.

## LAW-SEC-09 — idempotency رویداد و ارسال تکراری — Event and send idempotency
- Keywords: idempotency رویداد ارسال تکراری، دوباره اجرا نشود | event send idempotency, never apply twice
- Scope: Every event, message send, charge, grant and state change that can be retried or replayed.
- Rule (EN): Every event and send carries a stable idempotency key; retries, replays and duplicate deliveries return the first result and never apply, charge, grant or send twice. The key is enforced by a uniqueness constraint, not by timing or memory.
- Explanation: Networks retry; without idempotency every retry is a second real action.
- Exception: None.
- Test: Duplicate and concurrent deliveries produce exactly 1 effect and the same result.

## LAW-SEC-10 — حافظه گروه و پیوی جدا — Group and private memory stay separate
- Keywords: حافظه گروه پیوی جدا، کلید حافظه چت | group private memory separate, memory key includes chat
- Scope: Every agent, bot and assistant memory across group and private chats.
- Rule (EN): Memory is keyed by chat as well as user: what is said in a group never enters private memory and private facts never surface in a group, even for the same user. Cross-chat recall happens only when the user explicitly asks in that chat, and the boundary is enforced in the memory key, not in the prompt.
- Explanation: A shared memory key leaks private context into public rooms by design.
- Exception: None.
- Test: Say a fact in private, ask in group and prove it is absent; and the reverse.

## LAW-SEC-11 — حذف کامل حساب بدون ردیف یتیم — Complete account deletion, no orphan rows
- Keywords: حذف کامل حساب ردیف یتیم، پاک کردن داده کاربر | complete account deletion orphan rows, erase user data
- Scope: Every account, user and instance deletion.
- Rule (EN): Deleting an account removes or irreversibly anonymizes every row, file, cache entry, queue item and reference belonging to it, in one verified sweep with 0 orphan rows left; deletion is confirmed with its consequence first, is idempotent, and a partial deletion that leaves reachable data is a defect.
- Explanation: Orphan rows are deleted users whose data still lives and can still leak.
- Exception: Records the law requires keeping, named explicitly, anonymized and access-logged.
- Test: Delete a seeded account and scan every store for its id; result is 0 reachable rows.

## LAW-SEC-12 — AAD و امضای داده ذخیره‌شده — AAD and signatures on stored data
- Keywords: AAD امضای داده ذخیره، فایل دستکاری شده رد | stored data AAD signature, tampered file rejected
- Scope: Every encrypted or stored file, state blob and backup.
- Rule (EN): Stored sensitive data is encrypted with authenticated encryption whose additional authenticated data binds it to its owner, instance and purpose, and backups and state files carry a signature and hash; a tampered, swapped or wrong-owner file is rejected before use, never partially applied.
- Explanation: Encryption without binding lets an attacker swap one valid blob for another.
- Exception: None.
- Test: Flip bytes, swap owners and truncate; every tampered file is rejected and nothing applies.

## LAW-SEC-13 — قفل و fencing چند replica — Locking and fencing across replicas
- Keywords: قفل fencing چند replica، دو نسخه فعال ممنوع | replica lock fencing, never two active copies
- Scope: Every service that can run more than 1 replica or copy.
- Rule (EN): Where only 1 copy may act, replicas take a lease with a fencing token or epoch and every write carries it; a stale holder whose lease expired is fenced out and its writes are rejected, so 2 active copies can never both apply. Lock loss stops the work, it never continues unlocked.
- Explanation: A lock without fencing fails exactly when a paused holder wakes up late.
- Exception: Truly stateless read-only replicas, named explicitly.
- Test: Pause the holder past expiry, hand over, resume it; its writes are rejected and only 1 copy applied.

## LAW-SEC-14 — هدر پروکسی فقط از پروکسی مورد اعتماد — Proxy headers only from a trusted proxy
- Keywords: هدر پروکسی مورد اعتماد، IP واقعی جعلی | trusted proxy headers, spoofed real IP
- Scope: Every server behind a proxy, CDN or load balancer.
- Rule (EN): Forwarded headers such as real IP, protocol and host are trusted only when the direct peer is a named trusted proxy; from any other peer they are ignored, so a client can never spoof its IP, scheme or host. Rate limits, audit and access decisions use the verified peer or the trusted-proxy value, never a raw client header.
- Explanation: Trusting forwarded headers from everyone makes every IP-based control forgeable.
- Exception: None.
- Test: Send forged forwarded headers directly and through the trusted proxy; only the proxied value counts.

## LAW-SEC-15 — سقف زمان و هدر و بدنه سرور — Server time, header and body caps
- Keywords: سقف زمان هدر بدنه سرور، درخواست بزرگ رد | server timeout header body cap, oversized request rejected
- Scope: Every HTTP and API server.
- Rule (EN): Every server sets read, write and idle timeouts and caps on header size, body size and connection count; oversized or slow requests are rejected early with a clear error, before they consume memory, workers or quota. No endpoint reads an unbounded body into memory.
- Explanation: Uncapped input is a denial-of-service invitation written into the server.
- Exception: A named streaming endpoint with its own chunked cap and timeout.
- Test: Oversized header, oversized body and slow-loris requests are rejected at the cap; normal traffic passes.

## LAW-SEC-16 — انتخاب خودکار فقط با حجم معلوم زیر سقف — Automatic choice only with known size under the cap
- Keywords: انتخاب خودکار حجم معلوم سقف، کیفیت خودکار حجم | automatic choice known size cap, auto quality size
- Scope: Every automatic quality, format or variant selection.
- Rule (EN): An automatic choice is made only when the resulting size is known before committing and is under the stated cap; unknown size means ask the user or pick the safe small option, never gamble on an oversized result. The chosen size and cap are shown when they affect cost or traffic.
- Explanation: Automatic must never mean surprising the user with a huge download or bill.
- Exception: None.
- Test: Known-under-cap auto-selects, unknown or over-cap asks or falls back small.

## LAW-SEC-17 — خطای ذخیره علامت جدا از شکست ارسال — Marker-save error separate from send failure
- Keywords: خطای ذخیره علامت ارسال موفق، شکست ارسال جدا | marker save error after send, send failure separate
- Scope: Every send-then-mark, dedupe and delivery flow.
- Rule (EN): When a send succeeds but saving its marker, receipt or dedupe record fails, that is reported as its own error class, never as a send failure, and the message is not resent blindly; the flow reconciles the marker first so the user never receives a duplicate because bookkeeping failed.
- Explanation: Calling a bookkeeping failure a send failure manufactures duplicates.
- Exception: None.
- Test: Fail the marker save after a successful send; 1 message delivered, error class is marker-save, no blind resend.

## LAW-SEC-18 — claim پایدار پیش از اثر — Durable claim before the effect
- Keywords: claim dedup پایدار پیش اثر، replay بعد restart | durable claim before effect, replay after restart
- Scope: Every event, update and one-time action that must apply exactly once.
- Rule (EN): The claim or dedupe record is written durably before the effect is applied, in the same transaction or an atomic step, so a crash or restart between claim and effect never replays the action. In-memory dedupe alone is a defect; a duplicate delivered after restart returns the first result with 0 new effects.
- Explanation: Dedupe that dies with the process protects nothing across the restart that matters.
- Exception: None.
- Test: Apply, restart, redeliver the same event; effect count stays 1.

## LAW-SEC-19 — رد symlink و فایل با دسترسی باز — Reject symlinks and openly accessible stored files
- Keywords: رد symlink فایل ذخیره، دسترسی باز فایل ممنوع | reject symlink stored file, open file access forbidden
- Scope: Every stored state, secret, backup and data file.
- Rule (EN): Stored sensitive files are opened without following symlinks, live in directories only the owner can enter, and are rejected or refused at startup when permissions are open to group or others. A symlinked or world-readable state or secret file is a defect, never silently used.
- Explanation: A symlink swap or open permission turns the data file into someone else's file.
- Exception: Truly public assets, named explicitly.
- Test: Symlink the file and chmod it open; startup refuses both.

## LAW-SEC-20 — انحصار اجاره بین instanceها — Lease exclusivity across instances
- Keywords: انحصار اجاره instance، یک مالک اجاره | lease exclusivity instances, one lease owner
- Scope: Every lease, session ownership and single-owner resource across instances.
- Rule (EN): A lease has exactly 1 owner instance at a time, taken atomically with expiry and heartbeat; another instance sees and writes nothing of the leased resource until expiry or release, and takeover after expiry is explicit and audited. Two instances believing they both own the lease is a defect.
- Explanation: Shared ownership belief is how 2 copies corrupt the same state politely.
- Exception: None.
- Test: Two instances race for the lease; 1 wins, the other reads and writes nothing until expiry.

## LAW-SEC-21 — سقف هم‌زمانی آپلود و خطای روشن — Upload concurrency cap and clear errors
- Keywords: سقف همزمانی آپلود، خطای روشن پاسخ بریده | upload concurrency cap, clear error truncated response
- Scope: Every upload, import and heavy transfer endpoint.
- Rule (EN): Uploads have a concurrency cap per user and globally; over-cap uploads get a clear retryable error, never a truncated, half-written or silently dropped response. A partial upload is discarded or resumed by rule, never stored as complete.
- Explanation: A truncated response teaches clients to retry blindly and multiplies the load.
- Exception: None.
- Test: Exceed the cap; excess gets a clear error, stored files are only complete ones.

## LAW-SEC-22 — رد مرجع خالی پیش از ارسال — Reject empty references before sending
- Keywords: مرجع stream خالی رد، ارسال خالی ممنوع | empty stream reference rejected, no empty send
- Scope: Every stream, file, media and delivery send.
- Rule (EN): An empty, zero-size or missing stream, file or media reference is rejected before sending with a clear error; nothing empty is ever sent as if it were content, and the failure names the missing reference instead of a generic send error.
- Explanation: An empty send wastes the user's tap and hides the real missing-data defect.
- Exception: None.
- Test: Empty and zero-size references are rejected pre-send; valid content sends once.

## LAW-SEC-23 — کنترل و ابطال و انقضای روشن لینک اشتراک — Share-link control, revocation and clear expiry
- Keywords: کنترل ابطال لینک اشتراک، انقضای روشن لینک | share link revoke control, clear link expiry
- Scope: Every share, invite and public link.
- Rule (EN): Every share link is scoped to exactly 1 item and purpose, shows its expiry clearly to owner and recipient, and can be revoked by the owner at any time with immediate effect; an expired or revoked link answers with a clear message and grants nothing. A link that opens a whole account, folder or archive is a defect.
- Explanation: A share link without revocation and visible expiry is permanent public access by accident.
- Exception: None.
- Test: Revoke and expire a link; both stop access immediately with a clear message.

## LAW-SEC-24 — پیام خلاصه بسته به همان چت — Summary messages bound to the same chat
- Keywords: پیام خلاصه همان چت، نشت گروه دیگر ممنوع | summary bound same chat, no other group leak
- Scope: Every group summary, digest and cross-chat report.
- Rule (EN): A summary is typed and bound to the exact chat it summarizes; messages from another group or chat never enter it, and the summary is delivered only to that chat or its owner. Cross-chat content in a summary is a leak defect, tested negatively.
- Explanation: A summary that mixes chats publishes one room's words into another.
- Exception: None.
- Test: Seed 2 groups, summarize 1; 0 content from the other appears.

## LAW-SEC-25 — نرمال‌سازی یونیکد در غربال — Unicode normalization in screening
- Keywords: نرمال سازی یونیکد غربال، نویسه نامرئی دور زدن | unicode normalization screening, invisible character bypass
- Scope: Every content, link, name and input screening.
- Rule (EN): Screening normalizes Unicode first: compatibility forms, homoglyphs, zero-width and invisible characters, extra spacing and mixed scripts are folded before matching, so a blocked word or link cannot pass by disguise. The original text is preserved for display; only the screened form is normalized.
- Explanation: A filter that matches raw bytes is bypassed by the first invisible character.
- Exception: None.
- Test: Disguised blocked content with zero-width, homoglyph and spacing variants is still caught.

## LAW-SEC-26 — پاک‌سازی راز روی همه جواب‌ها — Secret scrubbing on every response
- Keywords: پاک سازی راز همه جواب ها، توکن در خروجی ممنوع | secret scrubbing every response, no token in output
- Scope: Every response, error, log, report and notification.
- Rule (EN): Every outgoing response, error message, log line and report is scrubbed for secrets: tokens, keys, passwords, codes and credential-shaped strings are removed or masked before leaving, on success and failure paths alike. A secret in any output is a defect even when the request itself failed.
- Explanation: Errors are where secrets leak most, because nobody scrubbed the failure path.
- Exception: None.
- Test: Plant secret-shaped values in success and error paths; none appears in output or logs.

## LAW-SEC-27 — نرمال‌سازی لینک و رد راز داخل آن — Link normalization and rejecting secrets in links
- Keywords: نرمال سازی لینک ضدتکراری، راز داخل لینک رد | link normalization dedupe, secret in link rejected
- Scope: Every stored, deduped and shared link.
- Rule (EN): Links are normalized before dedupe and storage: host case, trailing slash, tracking parameters and http/https variants of the same target collapse to 1 entry, while a link carrying a password, token or secret in it is rejected outright and never stored or forwarded.
- Explanation: Unnormalized links duplicate work, and a secret inside a link leaks everywhere the link goes.
- Exception: None.
- Test: Variants of one link dedupe to 1; a link with embedded credentials is rejected.

## LAW-SEC-28 — تسویه یک‌بارمصرف و رد سهم منفی — One-time settlement and rejecting negative shares
- Keywords: تسویه یکبار مصرف سهم منفی رد، دفتر هزینه | one-time settlement negative share rejected, expense ledger
- Scope: Every settlement, split, payout and expense ledger.
- Rule (EN): A settlement applies exactly once under its idempotency key, negative shares and a zero or unknown payer are rejected, and shares sum to the settled total with rounding stated. A replayed settlement returns the first result and moves no money again.
- Explanation: Negative shares and replayed settlements are how ledgers quietly create money.
- Exception: None.
- Test: Negative share, zero payer and replayed settlement are rejected or return the first result once.

## LAW-SEC-29 — چک مجوز پیش از انتشار evidence — Permission check before publishing evidence
- Keywords: چک مجوز پیش انتشار evidence، ترتیب بررسی tier | permission check before evidence publish, tier check order
- Scope: Every evidence, report, media and sensitive publish path.
- Rule (EN): Authorization and tier checks run before any evidence or sensitive content is published, stored or announced, never after; a failed check means nothing was published, and the order is proven by a negative test that would catch publish-first.
- Explanation: Publishing first and checking later leaks exactly what the check exists to protect.
- Exception: None.
- Test: Unauthorized publish attempt leaves 0 published evidence and 0 announcements.

## LAW-SEC-30 — رد کلید تکراری JSON — Reject duplicate JSON keys
- Keywords: رد کلید تکراری JSON، payload مبهم | duplicate JSON keys rejected, ambiguous payload
- Scope: Every JSON request, event and config parser.
- Rule (EN): JSON with duplicate keys is rejected, not parsed last-wins, because 2 readers can disagree on the value; the same applies to duplicate fields in other structured formats. Ambiguous payloads never reach business logic.
- Explanation: Duplicate keys let an attacker show one value to the checker and another to the executor.
- Exception: None.
- Test: Duplicate-key payloads are rejected on every parser path.

## LAW-SEC-31 — فهرست کامل نگهبان و ضد ماسک — Complete guard inventory, anti-masking
- Keywords: فهرست کامل نگهبان ماسک، جدول بیرون فهرست | complete guard inventory masking, table outside inventory
- Scope: Every security guard, RLS check and policy inventory.
- Rule (EN): A guard's inventory covers every table, resource and path it claims to protect, generated from the real schema rather than hand-listed, and masking forms that make the guard report green while unprotected are negative-tested. A resource outside the inventory is a defect, not an oversight.
- Explanation: A guard that does not know a table exists protects it not at all, while reporting green.
- Exception: None.
- Test: Add a table and a masking form; the guard fails until the table is inventoried and protected.

## LAW-SEC-32 — کمترین دسترسی ساخت stream هر هویت — Least-privilege stream creation per identity
- Keywords: کمترین دسترسی ساخت stream هویت، ACL هر هویت | least privilege stream creation identity, per identity ACL
- Scope: Every message-bus, queue and stream identity.
- Rule (EN): Each identity can create only the streams, subjects and consumers its own role needs; broad create access for every identity and a handler with access to all consumers are defects. ACLs are per identity, exact and negative-tested.
- Explanation: If every identity can create everything, identity separation is decoration.
- Exception: None.
- Test: Each identity attempts out-of-role stream creation and consumption; all are denied.

## LAW-SEC-33 — fencing نسخه مشترک و رد نویسنده کهنه — Shared-version fencing, stale writer rejected
- Keywords: fencing نسخه مشترک نویسنده کهنه، پاک شدن داده پروسه دیگر | shared version fencing stale writer, other process data erased
- Scope: Every shared store written by 2 or more parts or processes.
- Rule (EN): Shared state carries 1 common version or epoch across all its parts, and every write presents the version it read; a stale writer whose version is behind is rejected and re-reads, never overwriting or erasing another process's newer data. Per-part versions that let one part roll back the whole are a defect.
- Explanation: Without a shared version, the slowest writer wins and deletes everyone else's work.
- Exception: None.
- Test: Two writers race from the same version; the stale write is rejected and newer data survives.

## LAW-SEC-34 — رساندن lease به نشست ورکر و آزاد شدن قفل — Lease reaches the worker session, lock released on failed join
- Keywords: رساندن lease نشست ورکر، آزاد شدن قفل Join ناموفق | lease worker session, lock released failed join
- Scope: Every worker, session and join flow under a lease or lock.
- Rule (EN): A lease or lock taken for work is bound into the worker session that does the work, so the session itself is fenced when the lease ends; a failed join or start releases every lock it took, leaving no stuck group or resource lock behind.
- Explanation: A lease that never reaches the session fences nothing, and a leaked lock blocks the group forever.
- Exception: None.
- Test: Expire the lease mid-session and fail a join; the session stops and no lock remains held.
