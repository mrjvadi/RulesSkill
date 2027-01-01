# Bot UI and button laws

## LAW-BOTUI-01 — دکمه مسیر اصلی، دستور میانبر حرفه‌ای — Buttons are the main path, commands a pro shortcut
- Keywords: دکمه ربات مسیر اصلی، دستور متنی میانبر | bot buttons main path, text command shortcut
- Scope: Every chat bot and every user level.
- Rule (EN): Buttons are the main path for every user; a beginner reaches the first real result through buttons alone, without knowing any command. Text commands exist only as a shortcut for professional users and never replace a missing button path.
- Explanation: If a capability has no button, most users never find it.
- Exception: None.
- Test: A beginner journey with buttons only reaches the first result; every capability is reachable from a button.

## LAW-BOTUI-02 — متن و دکمه با متخصص و دادگاه — Text and buttons by specialists and court
- Keywords: متن و دکمه ربات دادگاه، متخصص متن دکمه | bot text button court, text button specialists
- Scope: Every bot screen, message and button.
- Rule (EN): Bot texts and buttons are written by text-and-button specialists for beginner, regular and professional users, reviewed by a tester and a defensive hacker, and approved by the bot judge and jury before delivery. Wording is exact and consistent: one name for one thing everywhere, short verb labels on buttons, and no screen ships with placeholder or machine-garbled text.
- Explanation: Wording quality is part of the product, not decoration after code.
- Exception: None.
- Test: Court record for the screens, fa/en text catalog complete, and the full journey read as a user at each level.

## LAW-BOTUI-03 — چیدمان دکمه و برگشت همیشه — Button layout and always a way back
- Keywords: چیدمان دکمه ربات، دکمه برگشت خانه | bot button layout, back home button
- Scope: Every bot screen.
- Rule (EN): Buttons are laid out in clear rows by meaning, related actions side by side, destructive actions separated, and every screen has a working back and home path. No dead-end screen exists, and the current place and next step are always clear from the text.
- Explanation: A user who cannot go back abandons the bot.
- Exception: None.
- Test: Click every button to its destination and back; no dead end and no unclear label.

## LAW-BOTUI-04 — ویرایش پیام یا پیام تازه با قانون — Edit versus new message by rule
- Keywords: ویرایش پیام ربات، پیام تازه یا ویرایش | bot edit message, edit versus new message
- Scope: Every bot navigation and state change.
- Rule (EN): Navigation inside one flow edits the same message so the chat stays clean and the user's place is kept; a new message is sent only for a new result, a notification, or when editing would hide something the user must keep. The choice is recorded per screen, never improvised per handler.
- Explanation: Message spam and lost context both come from unruled edit/new choices.
- Exception: Platform limits on editing old messages, handled by a fresh message with the same content and buttons.
- Test: Full journey shows clean chat history, no duplicate screens and no lost result.

## LAW-BOTUI-05 — دکمه قدیمی بی‌اثر و callback امن — Stale buttons inert, safe callbacks
- Keywords: دکمه قدیمی ربات، callback امن جعل | stale bot button, safe callback forgery
- Scope: Every button and callback.
- Rule (EN): A stale button never acts on fresh state. Callback data carries no secret and no trusted identity; the server re-checks user, session, bot, permission, amount and current state on every press, and a forged, replayed, cross-user or expired callback is rejected with a clear message. Money and destructive actions always ask confirmation showing amount and consequence, with cancel beside confirm.
- Explanation: Old messages live forever in chat history; their buttons must be harmless.
- Exception: None.
- Test: Negative tests press old, forged, replayed and other-user buttons and prove rejection; confirm and cancel both work.

## LAW-BOTUI-06 — چندزبانه و رقم انگلیسی در ربات — Multilingual bots, English digits
- Keywords: ربات چندزبانه، رقم انگلیسی دکمه | multilingual bot, english digits buttons
- Scope: Every bot text, button and number.
- Rule (EN): Every text and button comes from the translation catalog in every supported language, the user chooses language once and can change it, and numbers are always English digits 123 in every language. No hard-coded text in handlers.
- Explanation: One catalog keeps languages identical in meaning and numbers readable everywhere.
- Exception: None.
- Test: Switch language mid-flow; every screen and button follows, digits stay English, no missing key shows.

## LAW-BOTUI-07 — حالت‌ها و خطای روشن در ربات — Clear states and errors in bots
- Keywords: حالت خالی خطا ربات، پیام خطای روشن | bot empty error states, clear error message
- Scope: Every bot flow, queue, payment and long task.
- Rule (EN): Loading, empty, error, offline, permission and success states each have a clear message and a recovery button. A queue or long task shows its state and never expires silently; an error says what happened and what to do next, without exposing internal details or another user's data.
- Explanation: Silence and raw errors are where users give up or leak trust.
- Exception: None.
- Test: Force each state with test data and prove message plus recovery path.

## LAW-BOTUI-08 — سفر کامل ربات قبل از تحویل — Full bot journey before delivery
- Keywords: سفر کامل ربات، تست دکمه ها قبل تحویل | full bot journey, button test before delivery
- Scope: Every bot before delivery or sale.
- Rule (EN): Before delivery the full journey is walked as beginner, regular and professional users with a fake or test bot: every screen, button, back path, language switch, payment confirmation and error state, with screenshots or transcripts as evidence. A passing build alone is not delivery.
- Explanation: Button defects are found by walking, not by compiling.
- Exception: None.
- Test: Journey report per user level with evidence and zero dead buttons.

## LAW-BOTUI-09 — نوشتن خوب و ایموجی یکدست — Good writing and one consistent emoji system
- Keywords: نوشتن خوب ایموجی ربات، ایموجی پریمیوم یکدست، میکروکپی | good bot writing emoji, premium emoji consistent, microcopy
- Scope: Every bot text, button, post and notification.
- Rule (EN): Bot writing is short, warm and exact: title first, one idea per line, the action and its consequence clear, and no filler. Emoji form one consistent system: one custom or premium emoji pack across buttons, texts and posts, the same emoji always meaning the same thing, real custom-emoji ids resolved from the pack and never guessed, and an all-or-nothing fallback to plain emoji or text when the bot is not eligible, so a screen never mixes broken and working icons. Emoji support meaning and scanning; they never replace words, never spam a message, and destructive or money actions stay sober. Current platform behaviour is verified against the official documentation before relying on a capability, and external writing or emoji skills and catalogs are inspiration and lookup only, never copied source.
- Explanation: Good microcopy with one emoji language makes a bot feel like one designed product instead of scattered messages.
- Exception: None.
- Test: Read every screen aloud for tone and length, check emoji meaning is consistent across buttons and texts, prove fallback with eligibility off, and verify ids come from the real pack.
