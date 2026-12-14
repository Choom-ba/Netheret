# Project notes – handoff between sessions

Read this at the start of every session. The user switches between a Windows PC and a MacBook, and chats don't carry over, so everything Claude needs to carry on goes here.

**Start of session:** read this file, run `git log --oneline -10` and `git status`, then carry on from "Where we're up to".
**After every step (standing instruction from the user, 01/12/2026):** write it down in `log-notes.md` straight away – a C entry (what changed, why, sources), a T row for every test (including fails) and a B row for every bug. Don't wait to be asked.
**End of session (when the user says "update the handoff"):** update "Where we're up to", check log-notes.md is complete, then remind the user to commit and push in GitHub Desktop.

---

## How to work with the user

- They're a beginner learning Flask, HTML, CSS and JavaScript for coursework, and they write the code themselves. **Guide them, don't write their code.** Explain one small step at a time, then they write it.
- When they say "done" or "check", read the file and give feedback. Point out each mistake, say why it breaks, and give a hint or a shape with blanks, not the finished line.
- If they say "done" and the file hasn't changed, it's almost always **not saved**. Tell them to save (Ctrl + S on Windows, Cmd + S on Mac).
- Explain new terms in plain words with a tiny example. Use tables for property lists. Keep the English simple and British ("colour").
- Only write code for them if they clearly ask ("just fix it", "do it for me"). They have asked Claude to run tests and write them up itself.
- **Never put real passwords in notes, code comments or replies.** Only hashes go in the code.

---

## The coursework (from the Task 2 Project Pack, 30/11/2026)

The full pack (brief, requirements, design, example code) is a Claude Docs document: https://claude.ai/artifact/BufzcZ6jDXdy1zNYehBV96. A Markdown copy was read on 01/12/2026. The summary below is what matters day to day.

**Task 2 = 48 marks.** Activity A: build a functional prototype (30 marks). Activity B: document the development (18 marks).
Activity A must: cover front end and back end; use **at least two programming languages** (Python + JavaScript; HTML/CSS don't count); gather extra assets; use AI code from Task 1 appropriately; be maintainable by a third party; give a high-quality UX; follow legal and regulatory guidelines.
Activity B: the Change and Source Log and the Test Log (Word templates, submitted as PDFs). Must record how content and code from others, **including AI**, was used; how testing showed the requirements were met; and changes/improvements from testing and debugging.

**Log template columns** (log-notes.md must have enough detail to fill these in)
| Template | Columns |
|---|---|
| Change Log | Date · Summary of change · Filename and version |
| Source Log | Source (with URL) · Original content · Further information (where used, how adapted, legal considerations) |
| Test Log | Description of test (purpose, tools used, test data) · Expected outcome · Actual outcome · Comments and intended actions |

**Submission:** working prototype (source + requirements.txt + setup instructions), copies of key versions, a screencast of front end and back end, `Task2_ChangeSource_log_[Reg no]_Rogalewicz_M.pdf`, `Task2_TestLog_[Reg no]_Rogalewicz_M.pdf`.

**Assessment criteria:** 2.1 legal/regulatory/ethical · 6.1 languages · 6.2 UI and UX principles · 6.3 connecting code to data sources · 6.4 deployment methods.

### Requirements (from the Task 1 proposal)

Roles: Customer, Tier 1, Tier 2, Tier 3, Manager, Admin.

| Priority | Functional requirements |
|---|---|
| High | FR01 secure log in (the 6-digit MFA code is **left out** of the prototype) · FR02 role-based access control · FR03 log a support request (ticket reference) · FR04 ticket queue and assignment · FR05 track and update ticket status · FR06 escalate between tiers · FR07 knowledge base search · FR08 guided diagnosis · FR09 schedule on-site jobs · FR10 customised work schedules and job briefs · FR11 digital job sheet · FR12 accessibility settings |
| Medium | FR13 performance dashboard · FR14 customer self-service portal · FR15 KB article editor and approval · FR16 email/SMS notifications · FR17 audit log · FR18 report export |
| Low | FR19 satisfaction survey · FR20 map and route view · FR21 AI chatbot (future phase) |

Key acceptance points: after log in, the user goes to their **role-specific home page** (FR01); a user without the right role who opens a page by URL gets a **403 page** ("You don't have permission to view this page") and it's recorded (FR02/FR17); 5 wrong passwords lock the account for 15 minutes; a customer can log a request in 3 clicks or fewer.
Non-functional (High): HTTPS, hashed passwords (design said bcrypt – scrypt used, see C12), parameterised queries, CSRF protection · WCAG 2.2 AA · pages under 2 seconds · UK GDPR / Data Protection Act 2018 · consistent navigation. Medium: responsive (desktop, tablet, phone), PEP 8, comments, Git.
Left out of the prototype: the MFA code and the offline engineer app.

### Data design (from the Task 1 Design Document, pages 20–22 – read 14/12/2026)

Six tables (ERD, crow's-foot). snake_case names, every PK is `<table>_id`, FKs use the same name as the key they link to.

| Table | Fields (type) |
|---|---|
| customers | customer_id INT PK · company_name VARCHAR(100) · contact_email VARCHAR(254) · contact_phone VARCHAR(20) · billing_email VARCHAR(254) optional · site_address VARCHAR(255) · support_plan VARCHAR(20) (Essential, Business, Business Plus) |
| users | user_id INT PK · customer_id INT FK (empty for staff) · full_name VARCHAR(100) · email VARCHAR(254) unique · password_hash VARCHAR(60) · role VARCHAR(10) (customer, tier1, tier2, tier3, manager) · failed_logins TINYINT (0–5) · high_contrast BOOLEAN |
| tickets | ticket_id INT PK · ticket_ref VARCHAR(9) (NET-00000) · customer_id FK · assigned_to FK → users · related_ticket_id FK → tickets (optional) · title VARCHAR(80) · description TEXT · category VARCHAR(20) · priority VARCHAR(6) · status VARCHAR(20) (New, In progress, Scheduled, Resolved, Closed) · tier TINYINT · sla_due_at, created_at, resolved_at DATETIME |
| ticket_updates | update_id PK · ticket_id FK · user_id FK · message TEXT · is_internal BOOLEAN |
| kb_articles | article_id PK · author_id FK → users · title VARCHAR(120) · steps TEXT · approved BOOLEAN |
| jobs | job_id PK · ticket_id FK · engineer_id FK → users · start_time, end_time DATETIME · work_done TEXT · parts_used VARCHAR(255) · signature_file VARCHAR(255) · completed BOOLEAN |

**Differences to record in the Change Log when building:** password_hash must be VARCHAR(255) – Werkzeug scrypt hashes are ~160 characters, not bcrypt's 60. The prototype has an `admin` role, which isn't in the role list – role needs at least VARCHAR(10) still (fits). Sample refs NH-1001 / JB-201 should become the design's NET-00000 format. The design's other screens (Scheduler with annual leave, ticket details timeline, guided KB Yes/No) are noted for later.
**Database name:** use `servicehub` – the existing `netheret` database in XAMPP belongs to the PHP practice project; don't touch it.

### Plan (8-week centre plan)

| Week | Focus |
|---|---|
| 1 | Planning – done except tutor design sign-off and the week 1 Change Log row |
| 2 | Front end: core screens, input handling, validation |
| 3 | Back end: MySQL (XAMPP) from the ERD, server-side logic, replace sample data with queries |
| 4 | Connect forms to the database; record any AI-generated code in the Source Log |
| 5 | Refactor; finish UX and accessibility; peer code review |
| 6 | Error handling, account lock-out, GDPR and legal checklist |
| 7 | Manual and automated testing (pytest); complete the Test Log |
| 8 | Final logs, screencast, packaging, mock submission |

**Week 2 task list:** Tasks 1–6 done (C1–C16). Task 7 "log in, log out and role checks with sessions" is half done (roles saved in C17; checks not yet). Still to do: customer screens (My tickets, Log a new request); staff screens (Ticket queue, Knowledge base, Scheduler, Dashboard); engineer job brief screen; accessibility settings screen; test each screen; Change/Source Log rows.

### Design to follow

- **Languages and tools:** Python/Flask back end (Flask-Login and Flask-WTF possibly later), JavaScript front end, Jinja2 HTML + CSS, MySQL via XAMPP from week 3, Chart.js for charts (MIT), Git/GitHub.
- **Colours:** primary green #1F5C4C · dark green #143D33 (staff sidebar) · amber #F2A900 (highlights, keyboard focus) · text #1E2420 · light grey #F4F6F5 (page) · white boxes · input border #7A858D · red #FEE4E2 / #912018 (high priority, errors) · pale amber #FEF0C7 / #7A2E0E (medium, warnings) · pale green #DCFAE6 / #085D3A (low, resolved). Priority is never shown by colour alone – always a word and a symbol too.
- **Font:** Lexend, body 15px, nothing smaller than 13px.
- **Logo:** white "N" on a green rounded square next to the name (placeholder). **Icons:** Tabler Icons (MIT).
- **Layout:** customers get a top menu bar (they only use three pages); staff get a menu down the left. On phones the menu becomes a hamburger and tables become cards. One filled green button per screen for the main action.
- **Accessibility:** text size up to 200%, high contrast, dyslexia-friendly font, reduced motion; everything keyboard-reachable with a clear amber/green outline; error messages say how to fix the problem.
- **Validation rules** (check in JS **and** on the server):

| Field | Rule | Error message |
|---|---|---|
| Email | Contains @ and a domain, max 254 | "Enter an email address like name@company.co.uk" |
| Password | At least 12 characters | "Your password must be at least 12 characters" |
| Ticket title | 5–80 characters | "Give your request a short title" |
| Description | 20–2000 characters | "Please add a little more detail (at least 20 characters)" |
| Phone | UK number, 10–11 digits | "Enter a UK phone number, like 0161 555 0198" |
| Attachments | JPG, PNG or PDF, 10 MB max | "This file is too big – the limit is 10 MB" |
| Booking time | End after start, no clash | "This clashes with another job – next free slot is 14:00" |

- **When things go wrong:** server/database down → keep the form and show "Something went wrong – please try again or call 0161 555 0142"; wrong role → "You don't have permission to view this page", recorded for security.
- **Example code in the pack:** Claude built an example log in page on 17/11/2026 and removed it so the user could build their own. It's for reference only, not to copy. Anything taken from it must go in the Source Log.

---

## The project now

GitHub: Choom-ba/Netheret. The user commits and pushes in **GitHub Desktop**.

**Run it**
- Windows: `venv\Scripts\python app.py`
- Mac: `python3 app.py` (or `venv/bin/python app.py` if a venv exists there)
- Then open http://127.0.0.1:5000

**Files**
| File | What it is |
|---|---|
| app.py | Routes: `/`, `/login`, `/logout`, `/dashboard`, `/my-tickets`, `/new-request`, `/queue`, `/knowledge-base`, 403 handler. `USERS` (one test user per role, `TEST_HASH`), `TICKETS` and `ARTICLES` sample lists. |
| templates/base.html | Shared layout: header with "Logged in as … (role)", nav (changes when logged in), main, footer, loads validation.js |
| templates/home.html, login.html, dashboard.html | Pages that extend base.html |
| templates/customer/ | my_tickets.html, new_request.html |
| templates/staff/ | queue.html, knowledge_base.html |
| templates/403.html | Access denied page |
| static/css/style.css | All styles. Colour variables in `:root` |
| static/js/validation.js | Show/hide password button and browser-side log in validation |
| static/fonts/Lexend/ | Folder for self-hosting the font (still loaded from Google Fonts) |
| evidence/ | Test screenshots (T30–T107 so far) |
| log-notes.md | **The one notes file. Committed.** Summary table, Change and Source Log (C1–C25), Test Log (T1–T109) and Bugs table (B1–B102). Add to it after every step. No passwords. |

**Patterns already used:** label for/id, `role="alert"`, `aria-describedby` for field errors, `aria-current="page"` in the nav, `aria-pressed` on the show/hide button, `:focus-visible` outlines (amber on the green header). Only email and role go in the session, never the hash.

**Testing tool:** browser tests can be automated with Playwright + Chromium in a scratch venv (not in the project venv). For a correct log in, give the test accounts a temporary password in memory in the test script – never change app.py or ask for the real password.

---

## Where we're up to

_Last updated: 08/12/2026 (Windows PC)_

**Finished and committed:** C1–C24 (see log-notes.md). C23 "Log a new request" (form, server + JS validation, flash confirmation) and C24 "Ticket queue" (table, priority badges, staff land on the queue) are done. Latest commit: 4608c37.
**In progress:** C25 Knowledge base (FR07). Step 1 (route for tier1–3 + manager, `ARTICLES` sample list, GET search with `request.args`) done and committed (T108–T109).
Step 2 (Knowledge base nav link for tier1–3 + manager; missing `)` in app.py fixed) done 08/12/2026 (T111–T113, B103–B105), not committed yet.
Step 3 (styles: search form in a row, articles as white boxes, gap under the search) done 08/12/2026 (T114–T118, B106–B107). **C25 finished 08/12/2026**; steps 2–3 not committed yet.
**Now on C26 Accessibility settings (FR12)**, chosen 08/12/2026. Step 1 done (T119–T123, B108–B111). Step 2 done 08/12/2026 (T124–T127, B112–B114; Claude wrote 4 lines at the user's request – the loop variable `name` was the sticking point, revisit it gently). Step 3 (CSS for the three classes; sizes now in rem) done 08/12/2026 (T128–T129, B115). Open: B116 tick boxes don't grow with Larger text (minor). B116 fixed (T130). Step 4 in progress: fonts downloaded (licences in C26 Sources), Lexend self-hosted with `@font-face`, Google Fonts link removed (T133). Part C (dyslexia-friendly font switch) done. **C26 finished 08/12/2026 – FR12 complete** (T119–T137, B108–B119). Lexend now self-hosted (GDPR gap closed).
**Now on C27 Engineer jobs and job brief (FR10/FR11)**, picked by Claude 08/12/2026 (user said "whatever"). Assumption: Tier 3 are the on-site engineers; tier3 + manager can see jobs. Plan: Step 1 `JOBS` sample list (Claude gave 3 sample jobs – Source Log) + `/jobs` table page (staff/jobs.html) + "My jobs" nav link with `{% if session.role in [...] %}`; Step 2 job brief page `/jobs/<ref>` (route variables, find one job, `abort(404)`); Step 3 digital job sheet form (FR11).
Step 1 done 08/12/2026 (T138–T140, B120–B121; B122 "JB-202" wraps – fix with nowrap in Step 2). **Now on Step 2** (job brief page, `<dl>`, `url_for('job_brief', ref=job.ref)`, friendly 404 page).
Note: Windows temp clean-up can break Claude's scratch Playwright venv – recreate it with the base Python (C:\Python315) + `pip install playwright` if imports fail.
**After C27:** Scheduler (FR09), Dashboard content (FR13). Step 2 was: new file static/js/settings.js loaded from base.html – a list of the 3 setting names, a `for…of` loop that reads `localStorage`, toggles the class on `<html>` (`document.documentElement.classList.toggle`) and, on the settings page, ticks the box and saves on `change`. Plan: Step 1 page `/settings` (any logged-in role) with a `<fieldset>` of checkboxes (larger text, high contrast, reduce motion) + "Settings" nav link for everyone logged in; Step 2 JS saves choices in `localStorage` and adds classes to `<html>` on every page; Step 3 CSS for each class; Step 4 dyslexia-friendly font (self-hosted, check licence).
**Remaining front end after C26 (estimate given 08/12/2026: ~8–12 sessions):** Scheduler (FR09), engineer job brief (FR10/11), Dashboard content (FR13, Chart.js), design gaps (skip link, logo, staff sidebar, phone layout/hamburger, `aria-invalid`).
**After C25:** the other staff screens (Scheduler, Dashboard), the engineer job brief and the accessibility settings screen (Week 2 list), then the Week 3 database.
**Mac sessions:** update this section before you finish so the next machine knows where things are. (The 07/12 Mac session didn't, so this was rebuilt from log-notes.md and git log.)
Testing scripts (Flask test client and Playwright) are in Claude's scratch folder on each machine; recreate them if needed.

**Loose ends**
- **Code comments (user's choice, 14/12/2026):** don't add comments now and don't ask the user to; at the end the user will ask Claude to comment everything (app.py, templates, style.css, JS, database/schema.sql).
- Week 1: tutor design sign-off and the week 1 Change Log row (Project Pack checklist).

**Known gaps vs the design (fix in week 5–6 or sooner)**
- `app.py` and validation.js `.strip()`/`.trim()` the password. Spaces can be part of a real password, so only the email should be trimmed.
- `app.secret_key` is written in app.py and committed to GitHub. Before submission it should come from an environment variable.
- Error red is #B42318; the design's red is #912018 on #FEE4E2.
- Not built yet from the design: skip link, logo, staff sidebar, red border + `aria-invalid` on fields with errors, the Show button sitting beside the password box.
- All six test users share one test password – OK for a prototype only.
