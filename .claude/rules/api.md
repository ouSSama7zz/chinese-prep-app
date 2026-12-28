---
paths:
  - "api/**"
  - "lib/**"
  - "supabase/**"
  - "admin.html"
  - "vercel.json"
  - "tests/server/**"
---

# Backend: api/, lib/, supabase/, admin.html

## Rules

- This is the live backend with real student data. There is no staging copy: test locally first (see below).
- Every new endpoint: check the method and the input, use the rate limits and helpers of `lib/db.js`, answer with short errors that show no internal details. Admin endpoints check `ADMIN_KEY` first.
- Never log or return a token, key, email or WeChat ID that the caller does not need. Tokens are stored only as sha256.
- Database changes: edit `supabase/schema.sql` and keep it safe to run again (`create or replace`, `if not exists`). Then tell the owner to run it himself in the Supabase SQL Editor. The app must still work before he does (NO_SCHEMA fallback).
- `lib/exams.js` has exam dates: change them only with the exam-date skill.
- `admin.html` is written by hand (not generated). A new section name in the app's time tracking also needs a label in its `SEC` map, and a new page must be in `VIEWS` of `api/track.js` (or it is counted as "plan").

## Backend (Vercel + Supabase)

- Env vars (Vercel → Settings → Environment Variables): `SUPABASE_URL`, `SUPABASE_SECRET_KEY` (from the Vercel–Supabase integration), `ADMIN_KEY` (admin password, ≥12 chars),
  for emails: `BREVO_API_KEY`, `MAIL_FROM` (sender verified in Brevo), `CRON_SECRET` (≥16 chars; also signs unsubscribe links).
  Env var changes only apply after a new deployment (push a commit).
- Database: private schema `app` (students, tokens (sha256 only), events, rate_limits, progress, feedback), RLS on; only SECURITY DEFINER functions `app_*`
  callable by service_role. Change `supabase/schema.sql` and re-run it in the Supabase SQL Editor (it is idempotent).
- Students: sign up with name + WeChat ID + email (+ consent), log in with WeChat ID + email; token valid 365 days. No passwords by design.

## Test the backend locally

Postgres with `supabase/schema.sql` loaded into a database `t2` (user postgres / pw), then `cd tests/server && npm install && node mock.js` and `node app2.js` → http://127.0.0.1:8080 (admin key `test-admin-key-123`).

## Reminder emails: on/off — currently OFF (paused by the owner, 24 Dec 2026; turn on only when he asks)

To turn on: `MAIL_ON = true` in lib/mail.js, `MAILON=true` in src/app/gate.js, and add to vercel.json
`"functions":{"api/cron.js":{"maxDuration":60}},"crons":[{"path":"/api/cron","schedule":"0 0 * * *"}]`; then build and push.
Needs the latest schema.sql and BREVO_API_KEY, MAIL_FROM, CRON_SECRET. Students who sign up while it is off did NOT agree to reminder emails
(the consent text is different): ask them before sending. The email field at sign-up / log-in, the reminder card and exams.ics stay on.

## Admin page

- Admin: per student time in app (w15-app), last opening + last 20 openings (events 'open'), next exam with days left (uses w15-sopt), Details row,
  opening-hours chart (D.hours). Needs the latest supabase/schema.sql (app_admin_stats returns app, sopt, savedAt, opensAt, hours).
