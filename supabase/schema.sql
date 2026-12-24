-- 中文 Exam prep — Supabase schema
-- Run once in Supabase: SQL Editor → New query → paste this whole file → Run.
-- Safe to run again (it only creates what is missing and replaces the functions).
--
-- Design:
--   * Tables live in a private schema "app" that the public API cannot see.
--   * The website's server calls only the functions below, using the secret key.
--   * The functions cannot be called with the public (anon / publishable) key.

create schema if not exists app;
revoke all on schema app from public;
do $$ begin
  if exists (select 1 from pg_roles where rolname = 'anon') then execute 'revoke all on schema app from anon, authenticated'; end if;
end $$;

create table if not exists app.students (
  id          bigint generated always as identity primary key,
  name        text not null check (char_length(name) between 2 and 40),
  wechat      text not null check (wechat ~ '^[A-Za-z0-9_.+-]{3,40}$'),
  device      text,
  created_at  timestamptz not null default now(),
  last_seen   timestamptz not null default now(),
  opens       integer not null default 0
);
create unique index if not exists students_wechat_key on app.students (lower(wechat));

create table if not exists app.tokens (
  token_hash  text primary key,                       -- sha-256 of the phone's token; the token itself is never stored
  student_id  bigint not null references app.students(id) on delete cascade,
  created_at  timestamptz not null default now(),
  expires_at  timestamptz not null default now() + interval '365 days'
);
create index if not exists tokens_student_idx on app.tokens (student_id);

create table if not exists app.events (
  id          bigint generated always as identity primary key,
  student_id  bigint not null references app.students(id) on delete cascade,
  ev          text not null check (ev in ('open', 'view')),
  section     text not null,
  subject     text not null,
  at          timestamptz not null default now()
);
create index if not exists events_at_idx on app.events (at);
create index if not exists events_student_at_idx on app.events (student_id, at);

create table if not exists app.rate_limits (
  key          text primary key,
  window_start timestamptz not null,
  hits         integer not null
);

create table if not exists app.progress (
  student_id  bigint primary key references app.students(id) on delete cascade,
  data        jsonb not null,            -- the app's saved progress (words written, checks, mocks, settings)
  saved_at    bigint not null,           -- when the phone last changed it (ms); the newest copy wins
  updated_at  timestamptz not null default now()
);
alter table app.progress enable row level security;

create table if not exists app.feedback (
  id          bigint generated always as identity primary key,
  student_id  bigint not null references app.students(id) on delete cascade,
  subject     text not null,
  ctx         text not null,                 -- which part, e.g. "L:lc:3" or "C:mock:full"
  label       text not null,                 -- readable name of the part
  rating      smallint not null check (rating between 1 and 5),
  tags        text[] not null default '{}',
  comment     text not null default '' check (char_length(comment) <= 500),
  created_at  timestamptz not null default now()
);
create index if not exists feedback_created_idx on app.feedback (created_at);
alter table app.feedback enable row level security;

-- Email for reminders (Gmail or Outlook). mail_off = the student stopped the reminder emails.
alter table app.students add column if not exists email text
  check (email is null or email ~ '^[a-z0-9._%+-]{1,64}@(gmail|outlook)\.com$');
alter table app.students add column if not exists mail_off boolean not null default false;

create table if not exists app.mail_log (
  student_id  bigint not null references app.students(id) on delete cascade,
  kind        text not null,                 -- e.g. "exam4:R:2026-12-30", "exam1:R:2026-12-30", "plan:2026-12-26"
  sent_at     timestamptz not null default now(),
  primary key (student_id, kind)             -- the same reminder is never sent twice
);
alter table app.mail_log enable row level security;

-- ---------- functions (called by the website's server only) ----------

-- Count one hit for a key; returns true when the key is over its limit in the current window.
create or replace function public.app_rate_hit(p_key text, p_max int, p_seconds int)
returns boolean language plpgsql security definer set search_path = '' as $$
declare n int;
begin
  insert into app.rate_limits as r (key, window_start, hits) values (p_key, now(), 1)
  on conflict (key) do update set
    hits = case when r.window_start < now() - make_interval(secs => p_seconds) then 1 else r.hits + 1 end,
    window_start = case when r.window_start < now() - make_interval(secs => p_seconds) then now() else r.window_start end
  returning hits into n;
  if random() < 0.01 then delete from app.rate_limits where window_start < now() - interval '1 day'; end if;
  return n > p_max;
end $$;

-- Hits for a key in its current window (0 if the window has expired).
create or replace function public.app_rate_count(p_key text, p_seconds int)
returns int language sql security definer set search_path = '' as $$
  select coalesce((select hits from app.rate_limits
                   where key = p_key and window_start >= now() - make_interval(secs => p_seconds)), 0);
$$;

-- Sign up (or sign up again with the same WeChat ID: same account, name updated). Returns {id, name}.
create or replace function public.app_register(p_name text, p_wechat text, p_device text, p_token_hash text)
returns json language plpgsql security definer set search_path = '' as $$
declare v_id bigint; v_name text;
begin
  insert into app.students (name, wechat, device) values (p_name, p_wechat, p_device)
  on conflict ((lower(wechat))) do update set name = excluded.name, device = excluded.device, last_seen = now()
  returning id, name into v_id, v_name;
  insert into app.tokens (token_hash, student_id) values (p_token_hash, v_id);
  return json_build_object('id', v_id, 'name', v_name);
end $$;

-- Log in with a WeChat ID. Returns {id, name} or null when no such student.
create or replace function public.app_login(p_wechat text, p_token_hash text)
returns json language plpgsql security definer set search_path = '' as $$
declare v_id bigint; v_name text;
begin
  select id, name into v_id, v_name from app.students where lower(wechat) = lower(p_wechat);
  if v_id is null then return null; end if;
  insert into app.tokens (token_hash, student_id) values (p_token_hash, v_id);
  update app.students set last_seen = now() where id = v_id;
  return json_build_object('id', v_id, 'name', v_name);
end $$;

-- Sign up with an email. An existing account keeps its email: a different one returns {err:'mail'}.
create or replace function public.app_register_mail(p_name text, p_wechat text, p_device text, p_token_hash text, p_email text)
returns json language plpgsql security definer set search_path = '' as $$
declare v_id bigint; v_mail text; v_name text;
begin
  select id, email into v_id, v_mail from app.students where lower(wechat) = lower(p_wechat);
  if v_id is not null and v_mail is not null and v_mail <> p_email then return json_build_object('err', 'mail'); end if;
  insert into app.students (name, wechat, device, email) values (p_name, p_wechat, p_device, p_email)
  on conflict ((lower(wechat))) do update set name = excluded.name, device = excluded.device, last_seen = now(),
    email = coalesce(app.students.email, excluded.email)
  returning id, name into v_id, v_name;
  insert into app.tokens (token_hash, student_id) values (p_token_hash, v_id);
  return json_build_object('id', v_id, 'name', v_name);
end $$;

-- Log in with WeChat ID + email. null = no such student, {err:'mail'} = wrong email. An account without an email gets this one.
create or replace function public.app_login_mail(p_wechat text, p_token_hash text, p_email text)
returns json language plpgsql security definer set search_path = '' as $$
declare v_id bigint; v_mail text; v_name text;
begin
  select id, email, name into v_id, v_mail, v_name from app.students where lower(wechat) = lower(p_wechat);
  if v_id is null then return null; end if;
  if v_mail is not null and v_mail <> p_email then return json_build_object('err', 'mail'); end if;
  insert into app.tokens (token_hash, student_id) values (p_token_hash, v_id);
  update app.students set last_seen = now(), email = coalesce(email, p_email) where id = v_id;
  return json_build_object('id', v_id, 'name', v_name);
end $$;

create or replace function public.app_mail_state(p_token_hash text)
returns json language sql security definer set search_path = '' as $$
  select coalesce((select json_build_object('ok', true, 'email', s.email, 'off', s.mail_off)
    from app.tokens t join app.students s on s.id = t.student_id where t.token_hash = p_token_hash and t.expires_at > now()), json_build_object('ok', false));
$$;

create or replace function public.app_set_email(p_token_hash text, p_email text)
returns boolean language sql security definer set search_path = '' as $$
  with u as (update app.students s set email = p_email from app.tokens t
    where t.token_hash = p_token_hash and t.expires_at > now() and s.id = t.student_id returning 1) select exists (select 1 from u);
$$;

create or replace function public.app_mail_off(p_token_hash text, p_off boolean)
returns boolean language sql security definer set search_path = '' as $$
  with u as (update app.students s set mail_off = p_off from app.tokens t
    where t.token_hash = p_token_hash and t.expires_at > now() and s.id = t.student_id returning 1) select exists (select 1 from u);
$$;

create or replace function public.app_mail_off_id(p_id bigint)
returns boolean language sql security definer set search_path = '' as $$
  with u as (update app.students set mail_off = true where id = p_id returning 1) select exists (select 1 from u);
$$;

-- Students who can get reminders today: active = opened the app yesterday or today (China time), sent = reminders already sent.
create or replace function public.app_mail_due(p_today date)
returns json language sql security definer set search_path = '' as $$
  select coalesce(json_agg(json_build_object('id', s.id, 'name', s.name, 'email', s.email,
    'active', (s.last_seen at time zone 'Asia/Shanghai')::date >= p_today - 1,
    'sent', (select coalesce(json_agg(m.kind), '[]') from app.mail_log m where m.student_id = s.id))), '[]')
  from app.students s where s.email is not null and not s.mail_off
    -- at most one email a day, also when the job runs twice
    and not exists (select 1 from app.mail_log m where m.student_id = s.id and (m.sent_at at time zone 'Asia/Shanghai')::date = p_today);
$$;

-- Mark reminders as sent before sending. Returns false when any of them was already sent.
create or replace function public.app_mail_claim(p_id bigint, p_kinds text[])
returns boolean language plpgsql security definer set search_path = '' as $$
begin
  insert into app.mail_log (student_id, kind) select p_id, k from unnest(p_kinds) k;
  return true;
exception when unique_violation then return false;
end $$;

create or replace function public.app_mail_unclaim(p_id bigint, p_kinds text[])
returns void language sql security definer set search_path = '' as $$
  delete from app.mail_log where student_id = p_id and kind = any (p_kinds);
$$;

create or replace function public.app_admin_clear_email(p_id bigint)
returns boolean language sql security definer set search_path = '' as $$
  with u as (update app.students set email = null where id = p_id returning 1) select exists (select 1 from u);
$$;

-- Record one usage event. Returns false when the token is unknown or expired (the phone must log in again).
create or replace function public.app_track(p_token_hash text, p_ev text, p_section text, p_subject text)
returns boolean language plpgsql security definer set search_path = '' as $$
declare v_id bigint;
begin
  select student_id into v_id from app.tokens where token_hash = p_token_hash and expires_at > now();
  if v_id is null then return false; end if;
  -- quietly ignore floods (more than 600 events an hour from one student)
  if (select count(*) from app.events where student_id = v_id and at > now() - interval '1 hour') >= 600 then return true; end if;
  insert into app.events (student_id, ev, section, subject) values (v_id, p_ev, p_section, p_subject);
  update app.students set last_seen = now(), opens = opens + (p_ev = 'open')::int where id = v_id;
  return true;
end $$;

-- Everything the admin dashboard shows. Days are counted in China time.
create or replace function public.app_admin_stats(p_days int default 30)
returns json language sql security definer set search_path = '' as $$
  with today as (select (now() at time zone 'Asia/Shanghai')::date as d),
  days as (select generate_series((select d from today) - (p_days - 1), (select d from today), interval '1 day')::date as day),
  e as (select student_id, ev, section, subject, (at at time zone 'Asia/Shanghai')::date as day
        from app.events where at >= now() - make_interval(days => p_days + 1)),
  daily as (select days.day, count(distinct e.student_id) as active,
                   count(e.ev) filter (where e.ev = 'open') as opens, count(e.ev) filter (where e.ev = 'view') as views
            from days left join e on e.day = days.day group by days.day),
  ed as (select e.* from e join days on days.day = e.day)
  select json_build_object(
    'now', (extract(epoch from now()) * 1000)::bigint,
    'today', (select d from today),
    'total', json_build_object('opens', (select coalesce(sum(opens), 0) from app.students)),
    'daily', (select coalesce(json_agg(json_build_object('d', day, 'active', active, 'opens', opens, 'views', views) order by day), '[]') from daily),
    'sections', (select coalesce(json_object_agg(section, n), '{}') from (select section, count(*) as n from ed group by section) x),
    'subjects', (select coalesce(json_object_agg(subject, n), '{}') from (select subject, count(*) as n from ed group by subject) x),
    'hours', (select coalesce(json_object_agg(h, n), '{}') from (
               select extract(hour from (ev4.at at time zone 'Asia/Shanghai'))::int as h, count(*) as n
               from app.events ev4 where ev4.ev = 'open' and ev4.at >= now() - make_interval(days => p_days) group by 1) x),
    'users', (select coalesce(json_agg(json_build_object(
                 'id', s.id, 'name', s.name, 'wechat', s.wechat, 'device', s.device,
                 'created', (extract(epoch from s.created_at) * 1000)::bigint,
                 'lastSeen', (extract(epoch from s.last_seen) * 1000)::bigint,
                 'opens', s.opens, 'email', s.email, 'mailOff', s.mail_off,
                 'mails', (select count(*) from app.mail_log m where m.student_id = s.id),
                 'lastMail', (select (extract(epoch from max(m.sent_at)) * 1000)::bigint from app.mail_log m where m.student_id = s.id),
                 'stats', (select p.data->>'w15-stats' from app.progress p where p.student_id = s.id),
                 'tday', (select p.data->>'w15-tday' from app.progress p where p.student_id = s.id),
                 'app', (select p.data->>'w15-app' from app.progress p where p.student_id = s.id),
                 'sopt', (select p.data->>'w15-sopt' from app.progress p where p.student_id = s.id),
                 'savedAt', (select p.saved_at from app.progress p where p.student_id = s.id),
                 'opensAt', (select coalesce(json_agg(t order by t desc), '[]') from (
                              select (extract(epoch from ev3.at) * 1000)::bigint as t from app.events ev3
                              where ev3.student_id = s.id and ev3.ev = 'open' order by ev3.at desc limit 20) o),
                 'top', (select ev2.subject || ':' || ev2.section from app.events ev2 where ev2.student_id = s.id
                         group by ev2.subject, ev2.section order by count(*) desc limit 1)
               ) order by s.last_seen desc), '[]') from app.students s),
    'feedback', (select coalesce(json_agg(x order by x.at desc), '[]') from (
                 select f.id, s.name, f.subject, f.ctx, f.label, f.rating, f.tags, f.comment,
                        (extract(epoch from f.created_at) * 1000)::bigint as at
                 from app.feedback f join app.students s on s.id = f.student_id
                 order by f.created_at desc limit 500) x)
  );
$$;

-- Delete one student and all their data (tokens and events go with them).
create or replace function public.app_delete_student(p_id bigint)
returns boolean language sql security definer set search_path = '' as $$
  with d as (delete from app.students where id = p_id returning 1) select exists (select 1 from d);
$$;

-- Save a student's progress. Older copies never overwrite newer ones. Returns false when the token is invalid.
create or replace function public.app_save_progress(p_token_hash text, p_data jsonb, p_saved_at bigint)
returns boolean language plpgsql security definer set search_path = '' as $$
declare v_id bigint;
begin
  select student_id into v_id from app.tokens where token_hash = p_token_hash and expires_at > now();
  if v_id is null then return false; end if;
  if octet_length(p_data::text) > 2000000 then raise exception 'progress too large'; end if;
  insert into app.progress (student_id, data, saved_at) values (v_id, p_data, p_saved_at)
  on conflict (student_id) do update set data = excluded.data, saved_at = excluded.saved_at, updated_at = now()
  where app.progress.saved_at <= excluded.saved_at;
  return true;
end $$;

-- Load a student's progress: {ok, data, savedAt}; ok=false when the token is invalid.
create or replace function public.app_load_progress(p_token_hash text)
returns json language plpgsql security definer set search_path = '' as $$
declare v_id bigint; r record;
begin
  select student_id into v_id from app.tokens where token_hash = p_token_hash and expires_at > now();
  if v_id is null then return json_build_object('ok', false); end if;
  select data, saved_at into r from app.progress where student_id = v_id;
  return json_build_object('ok', true, 'data', r.data, 'savedAt', coalesce(r.saved_at, 0));
end $$;

-- A student's rating + comment for one part. Returns false when the token is invalid.
create or replace function public.app_feedback(p_token_hash text, p_subject text, p_ctx text, p_label text,
                                               p_rating int, p_tags text[], p_comment text)
returns boolean language plpgsql security definer set search_path = '' as $$
declare v_id bigint;
begin
  select student_id into v_id from app.tokens where token_hash = p_token_hash and expires_at > now();
  if v_id is null then return false; end if;
  insert into app.feedback (student_id, subject, ctx, label, rating, tags, comment)
  values (v_id, p_subject, p_ctx, p_label, p_rating, coalesce(p_tags, '{}'), coalesce(p_comment, ''));
  return true;
end $$;

-- Only the server (secret / service_role key) may call these functions.
do $$
declare f text;
begin
  foreach f in array array[
    'public.app_rate_hit(text,int,int)', 'public.app_rate_count(text,int)',
    'public.app_register(text,text,text,text)', 'public.app_login(text,text)',
    'public.app_track(text,text,text,text)', 'public.app_admin_stats(int)', 'public.app_delete_student(bigint)',
    'public.app_save_progress(text,jsonb,bigint)', 'public.app_load_progress(text)',
    'public.app_feedback(text,text,text,text,int,text[],text)',
    'public.app_register_mail(text,text,text,text,text)', 'public.app_login_mail(text,text,text)', 'public.app_mail_state(text)',
    'public.app_set_email(text,text)', 'public.app_mail_off(text,boolean)', 'public.app_mail_off_id(bigint)', 'public.app_mail_due(date)',
    'public.app_mail_claim(bigint,text[])', 'public.app_mail_unclaim(bigint,text[])', 'public.app_admin_clear_email(bigint)'
  ] loop
    execute 'revoke all on function ' || f || ' from public';
    if exists (select 1 from pg_roles where rolname = 'anon') then
      execute 'revoke all on function ' || f || ' from anon, authenticated';
    end if;
    if exists (select 1 from pg_roles where rolname = 'service_role') then
      execute 'grant execute on function ' || f || ' to service_role';
    end if;
  end loop;
end $$;
