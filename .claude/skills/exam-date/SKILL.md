---
name: exam-date
description: Move or add an exam date in the app. Use when an exam is postponed, moved, added or finished.
---
Check the weekday matches the date first; if not, ask. Then change ALL of these:
1. `src/app/subj.js`: SUBJ_INFO (L, S, R, C), SOPT_INFO (Speaking interview / presentation), calEvents (calendar-only exams). JavaScript months start at 0: December = 11.
2. `admin.html`: EXAMS.
3. `lib/exams.js`: list used by the emails.
4. `exams.ics`: DTSTART, DTEND = next day, new DTSTAMP, SEQUENCE + 1, keep the same UID so phones update the event.
5. `CLAUDE.md`: the dates at the top.
6. If it is the LAST exam: move the My-Laoshi switch to the day after. EXAM_END in `src/app/subj.js`, LAO in `src/app/gate.js`, and the dates in CLAUDE.md.

Test with a fake date (`page(browser, dev, time='…+08:00')` in tests/browser/helper.py): today, the day before, exam morning, exam evening, the day after. Look at the subject buttons, plan, calendar and countdown.
Then use the release skill. Tell the owner that students who added the exams to their phone calendar must add them again, and offer a short group message.
