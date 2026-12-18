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
- **Be descriptive about tasks (user asked, 15/12/2026):** for every change say exactly where it goes (file, line number, the lines above and below it), whether to add or replace, and what the code does. "Put it under `get_db()`" was confusing because `get_db()` appears many times.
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
- Mac: `python3 app.py` (no venv on the Mac; Flask and PyMySQL are installed for python3)
- XAMPP's **MySQL must be running** on both machines.
- Then open http://127.0.0.1:5000

**Files**
| File | What it is |
|---|---|
| app.py | `get_db()` (PyMySQL → `servicehub`), `PRIORITY_FROM_ANSWER`, `SLA_HOURS`. Routes: `/`, `/login`, `/logout`, `/dashboard`, `/my-tickets`, `/new-request`, `/queue`, `/knowledge-base`, `/settings`, `/jobs`, `/jobs/<int:job_id>`, `/scheduler`; 403 and 404 handlers. No sample lists – everything comes from MySQL. |
| templates/base.html | Shared layout: header ("Logged in as …", main menu), staff sidebar, `<main>` with flash messages, footer; loads validation.js, settings.js and menu.js |
| templates/home.html, login.html, dashboard.html, settings.html, 403.html, 404.html | Pages that extend base.html |
| templates/customer/ | my_tickets.html, new_request.html |
| templates/staff/ | queue.html, knowledge_base.html, jobs.html, job_brief.html, scheduler.html |
| database/ | schema.sql (tables) and seed.sql (sample data) – run once each in phpMyAdmin |
| templates/403.html | Access denied page |
| static/css/style.css | All styles. Colour variables in `:root` |
| static/js/ | validation.js (show/hide password, log in + new request checks), settings.js (accessibility settings), menu.js (phone Menu button), chart.umd.min.js (Chart.js 4.4.1) |
| static/fonts/ | Self-hosted Lexend and the dyslexia-friendly font |
| evidence/ | Test screenshots, speed results and set-up test results (up to T299) |
| log-notes.md | **The one notes file. Committed.** Summary table, Change and Source Log (C1–C56), Test Log (T1–T303) and Bugs table (B1–B198). Add to it after every step. No passwords. |

**Patterns already used:** label for/id, `role="alert"`, `aria-describedby` for field errors, `aria-current="page"` in the nav, `aria-pressed` on the show/hide button, `:focus-visible` outlines (amber on the green header). Only email and role go in the session, never the hash.

**Testing tool:** browser tests can be automated with Playwright + Chromium in a scratch venv (not in the project venv). For a correct log in, give the test accounts a temporary password in memory in the test script – never change app.py or ask for the real password.

---

## Where we're up to

_Last updated: 18/12/2026 (Windows PC). **Start with "Week 8" at the end of this section.**_

**Finished and committed:** C1–C53 (see the summary table in log-notes.md). Latest commit: 3b2e3d5 "Staff requests, engineers' own jobs and tablet layout". C55 (README.md, the evidence file) and the updated notes are waiting for the user to commit: `Set-up guide, package and screencast`. Tests up to T303, bugs up to B198 (B195 and B197 are open).

**What the 14/12 Mac session did** (all logged in log-notes.md):
- C27 finished: job brief page (`/jobs/<int:job_id>`), friendly 404 page, digital job sheet form (FR11).
- C28 **MySQL database** built from the Task 1 ERD: `database/schema.sql` (6 tables, 9 foreign keys) and `database/seed.sql` (3 customers, 6 test users with the test hash, 4 tickets NET-00001…4, 3 articles, 3 jobs). Database name **`servicehub`**.
- C29 Flask talks to MySQL with **PyMySQL** (`get_db()` in app.py, DictCursor, parameterised `%s` queries). Log in, queue (JOIN to customers, sorted by `sla_due_at`), knowledge base (`LIKE %s`), jobs and job brief all read the database. All sample lists (USERS, TICKETS, ARTICLES, JOBS, TEST_HASH) deleted. SQL injection tests passed (T168, T173, T185).
- C30 Forms save: new request → INSERT with next NET ref and `db.commit()`; login stores `user_id` and `customer_id` in the session; My tickets shows only the customer's own tickets (GDPR test T191); job sheet → UPDATE (completed jobs drop off My jobs).
- C31 **Scheduler** (`/scheduler`, tier1–3 + manager): bookings list + "Book an engineer" form (dropdowns from the database) with the **clash check** (`start_time < new_end AND end_time > new_start`), sets the ticket to Scheduled. Normal/boundary/erroneous tests T205–T208.
- C32 **Dashboard**: three key numbers (COUNT/SUM) + **Chart.js 4.4.1** bar chart (self-hosted in static/js, MIT – Source Log entry written). Chart data passed on the `<canvas>` as `data-labels` / `data-values`.
- C33 **Staff sidebar** (dark green `--dark-green`), two `<nav>`s with aria-labels; top bar for staff is just Home / Settings / Log out.
- C34 **Phone layout**: tables become cards under 700px (`data-label` on every `<td>`, `td::before`).
- C35 **Priority questions** ("What is the problem about?" / "Can you still work?") → priority and `sla_due_at` via `PRIORITY_FROM_ANSWER` and `SLA_HOURS` at the top of app.py. Fixes B136.

### ⚠️ PC set-up needed before the app will run there
1. In GitHub Desktop: **Fetch origin → Pull**.
2. Start **XAMPP** → start **MySQL** (and Apache for phpMyAdmin).
3. phpMyAdmin (http://localhost/phpmyadmin) → **SQL** tab → paste all of `database/schema.sql` → **Go** (once). Then the same with `database/seed.sql` (once).
4. Install the new library in the venv: `venv\Scripts\pip install -r requirements.txt` (adds PyMySQL).
5. `venv\Scripts\python app.py` → http://127.0.0.1:5000
If XAMPP's MySQL on the PC has a root password, `get_db()` in app.py needs it (the Mac's is empty).
**Reset the data any time:** phpMyAdmin → servicehub → Operations → Drop the database, then run schema.sql and seed.sql once each.

### C36 Account lock-out (FR01) – finished 15/12/2026 on the Windows PC
PC set-up is done (PyMySQL installed, `servicehub` created, all 6 users log in). 5 wrong passwords lock the account for 15 minutes: `users.locked_until`, `MAX_FAILED_LOGINS`, `LOCK_MINUTES` and `save_login_attempt()` in app.py. T225–T230, B153–B155. Commit 52157a3.
**Mac:** its database needs the new column too. Run once in phpMyAdmin: `ALTER TABLE servicehub.users ADD COLUMN locked_until DATETIME NULL AFTER failed_logins;` (or drop the database and re-run schema.sql and seed.sql).
### C37 Logo and skip link – finished 15/12/2026 (T231–T232, B156–B157)
Commit c62ec6b. Open and minor: B158 (Search button sticks out on phones).

### C38 Ticket details page (FR04, FR05, FR06) – finished 15/12/2026 (T233–T247, B159–B168)
Staff open a ticket from the queue (`/tickets/<id>`), change its status, assign it to themselves (`/tickets/<id>/assign`, POST only), escalate it with a reason (`/tickets/<id>/escalate`) and see its history from `ticket_updates`. Commits 8c4c1b6, 49ecb85, c58feb1.
Blanks the user got wrong more than once: the field name in `request.form.get()` (used the template's file name), and names that look alike (`status` / `new_status`, `TICKET_STATUSES` / `statuses`). Give a clear hint for those.

### C39 FR08 guided diagnosis – finished 17/12/2026 (T248–T255, B169–B171)
`/knowledge-base/<id>/guide?step=n` shows one line of `kb_articles.steps` at a time with Yes / No (`?result=`); the ticket page links to approved articles with the same category. Steps 1 and 2 are committed (11eff99, 6885fe5); step 3 is a93d92e. **Correction 18/12/2026:** FR03 and FR10 still have gaps against the brief, see "Week 8" below.
**Mac:** its database needs the new article steps too: easiest is to drop the database and re-run schema.sql and seed.sql. (On the PC the steps were updated by hand, and `UPDATE kb_articles SET category = 'Printer' WHERE category = 'Printers';` was run.)
**Code left, as told to the user (about 75% done on 17/12/2026, before FR08 was finished):** CSRF protection, secret key out of app.py and no password trimming, recording 403s, pytest, comments; then the small fixes.

### C40 CSRF protection – finished 17/12/2026 (T256–T259, B172)
Flask-WTF's `CSRFProtect(app)`, a hidden `csrf_token` in all 7 POST forms, and a friendly 400.html. Needs `pip install -r requirements.txt` again on the Mac. Tried on a separate copy first and it works. Source Log: Flask-WTF (BSD licence).

### C41 secret key and password spaces – finished 17/12/2026 (T260–T262, B173–B174)
python-dotenv reads `SECRET_KEY` from a `.env` file, which git ignores; `.env.example` shows what's needed. The old key is in the GitHub history, so the new one must be freshly made. **The Mac needs its own `.env`**, or the app won't start there. Also stops trimming passwords in app.py and validation.js. Never print or ask for the key.

### C42 record 403s (FR02/FR17) – finished 17/12/2026 (T263–T265, B175)
New `access_log` table, the 403 handler adds a row, and a "Security log" page (`/access-log`) for the manager and admin. **The Mac's database needs the new table too**, or every 403 page crashes there.

### C43 error page and small fixes – finished 17/12/2026 (T266–T268, B176)
A 500 page ("Something went wrong"), debug mode switched on from `.env` (`FLASK_DEBUG=1`) so it's off by default, B146 booking date, B158 Search button on phones. Still to do: phone menu, closing the database connection after a crash, pytest, comments.

### C45 automated tests with pytest – finished 17/12/2026 (T271–T274, T277)
pytest.ini, tests/conftest.py (builds `servicehub_test` from schema.sql and seed.sql, gives everyone a made-up password, points `get_db` at it, drops it after each test) and tests/test_login.py. conftest.py is written by Claude. Step 2: tests for tickets. Step 3: new requests, guides, scheduler, security log. Run with `venv\Scripts\python -m pytest -v`; MySQL must be on.
**Status 17/12/2026:** Step 1 finished. T271 fail, T272 pass (4 passed). B178–B181 closed; the user asked Claude to make the B179–B181 fixes, and that's logged. Step 2 given 17/12/2026: tests/test_tickets.py, 8 tests, 5 blanks (answers: "New", 3, 2, any reason under 10 characters, 404). Claude tried it on a scratch copy first: 12 passed; with 3 things broken on purpose, 3 failed. The user asked Claude to fill the blanks; T273 pass (12 passed). **Step 2 finished.** Step 3 given 17/12/2026: tests/test_pages.py, 8 tests (new request x2, guide x2, scheduler x2, security log x2), 5 blanks (answers: "High", 4, any step above 4 such as 5, "Scheduled", "/queue"). Claude tried it on a scratch copy first: 20 passed; with 4 things broken on purpose, 5 failed. The user asked Claude to make the file; T274 pass (20 passed). **C45 finished.** C44 and C45 still need committing (`Red borders on errors and automated tests`). Next must-do: close database connections after a crash, then code comments at the end.

### C46 close database connections after a crash (given 17/12/2026)
Instead of `try … finally` in every route: `get_db()` stores each connection in `g.connections`, and `@app.teardown_request def close_db(error)` closes any that are still open after every request, even one that crashed. Also add `g` to the flask import on line 1. 4 blanks: `g`, `db`, `db`, `close`. Claude tried it on scratch copies: before the fix, posting the scheduler with ticket_id 999 crashed (500) and left the connection open; after the fix, it's closed; 22 passed (the user's 20 plus 2 crash checks). Found along the way (log as B182 when logging C46): the scheduler crashes with 500 if the form sends a ticket number that doesn't exist (only possible by tampering with the form). Small fix for later.
**Status 17/12/2026:** T275 fail. B183 (blank 1 `conections`, should be `db`) and B184 (blank 2 `return g.setdefault`, should be `return db`): every database page crashes, including log in. B185: pytest still passed because conftest replaces `get_db()`. Suggested fix for conftest (Claude's file, ask first): stop replacing `get_db`, and instead patch `servicehub.pymysql.connect` with a wrapper that sets `database=TEST_DATABASE`, so the real `get_db()` and `close_db()` are tested.
**Update:** user fixed both blanks; T276 pass. **C46 finished.** Asked the user whether Claude should do the B185 conftest fix. Still open: B182, B185. Uncommitted: C44, C45, C46.
**B185 fixed by Claude (user said yes), T277 pass.** Then the B182 step was given (also covers B186, found while testing: the scheduler accepts a customer or a missing engineer). Replace the clash `if` block in `scheduler()` with: look up the ticket and a tier2/tier3 engineer; `if ticket is None or engineer is None: error = "Choose a ticket and an engineer from the lists"`, `elif clashes > 0`, `else: task = ticket["title"]`. Plus one test added to the end of test_pages.py. Blanks: `fetchone`, `or`, `"title"`, `3`. Claude tried it on a scratch copy: before, 3 checks failed; after, 23 passed.
**Status 18/12/2026 (C47):** C44–C46 are committed. The user filled in the blanks, but two are wrong: app.py line 582 has `and` (should be `or`, B187) and the last line of test_pages.py has `0` (should be `3`, B188). pytest couldn't finish (T278): MySQL itself got stuck on DROP DATABASE servicehub_test, waiting for its own disk write, with no other connections. The user was asked to restart MySQL in XAMPP. Next: run pytest (expect 21 passed) plus the customer-as-engineer and engineer 999 checks, then close B182, B186, B187, B188.
**Update 18/12/2026:** user fixed both blanks and restarted MySQL; T279 pass (21 passed). **C47 finished**, B182 and B186–B188 closed. Committed (28f0c13). If pytest ever sits still for over a minute, check SHOW PROCESSLIST for a stuck DROP DATABASE and have the user restart MySQL. The user said Claude can run bash commands without asking each time.
**C48–C50 finished 18/12/2026, all written by Claude because the user asked:** radio button checks in validation.js (T280, B189), phone Menu button (menu.js, T281), comments in all the code (T282). Committed as ce9f6cb. **All the must-do code is finished.** Next: not code (final logs into the Word templates, screencast, packaging, tutor sign-off).

**Test every form after a change**, not just the page that changed (B169 was missed for two days).

**Next steps (pick with the user):**
1. ~~Account lock-out~~ – done (C36).
2. ~~Logo and skip link~~ – done (C37).
3. ~~Ticket details page~~ – done (C38). 
   ~~FR08 guided diagnosis~~ – done (C39). ~~CSRF protection~~ – done (C40). ~~Secret key and password spaces~~ – done (C41). ~~Recording 403s~~ – done (C42). ~~Error page and small fixes~~ – done (C43). ~~Red borders and `aria-invalid`~~ – done (C44, T269–T270, B177). ~~Automated tests with pytest~~ – done (C45). ~~Connections after a crash~~ – done (C46). ~~Scheduler checks~~ – done (C47). ~~Radio checks, phone menu, comments~~ – done (C48–C50).
4. **Known gaps** below (secret key from an environment variable; don't strip passwords).
5. Optional: ticket details page for customers (design page 10); support plan affecting the SLA.
6. ~~Comments everywhere~~ – done (C50). New code should have comments from now on.
### Week 8: finishing off (the user asked Claude on 18/12/2026 to do everything left, slowly, one thing at a time)
**Deadline:** the college's assignment brief says hand in by **18/12/2026**.
**AI rule in the same brief:** AI can write a small piece of code for one specific problem and help to find bugs. It can't "build your whole project for you". Every use must be in the Change and Source Log: the prompt, what it gave, and what was changed or kept. The exam board's booklet has a similar rule. Claude wrote all of C48–C53, C55 and C56 and the text of both final logs, and the logs say so. Told the user to talk to their tutor about this before handing in, and to be able to explain the code.
1. **Final logs: finished 18/12/2026 (C54)**, in the two official templates. They're in `Netheret-Solution/Submission/`, next to the project folder and not on GitHub, as Word and PDF. Waiting for the user: registration number (file names), and three yellow parts of the Source Log in their own words. The PC has no Word, so Claude can put their words in and make the PDFs again. On the Mac the files don't exist, because `Submission` isn't on GitHub.
2. **The two gaps against the brief are built (18/12/2026, all by Claude because the user asked):** C51 staff can log a request for a customer (`/new-request`, FR03), and C52 My jobs shows each engineer's own visits and works for tier 2 (`/jobs`, FR10). C53 is a layout fix for tablets: cards and the Menu button up to 1000px wide. T283–T297, B190–B195 (B195 is open on purpose), 27 pytest tests. Committed as 3b2e3d5.
3. **Package and screencast: finished 18/12/2026 (C55, C56), all made by Claude because the user asked ("your gonna do the package and the screencast").** `Netheret-Solution/Submission/` has `Start here.pdf` (for the marker, with a made-up password for the sample accounts), both logs as PDF, the screencast (MP4), `Prototype/`, `Key versions/` (V0.11, V0.23, V0.30, V0.38, V0.47) and `Word copies/`. In the copies, the password hashes are swapped for hashes of the made-up password, and old secret keys are taken out. project-notes.md and `.env` are left out.
   - **If any file in the project changes, make the package again**, or `Prototype/` will be out of date.
   - The scripts are in `Netheret-Solution/Submission tools/`, next to `Submission` and not on GitHub: `logs/` (fills in the templates), `pack/` (package, throwaway MySQL on port 3307, set-up test, Start here) and `film/` (the screencast). Its README.md explains how to change the logs, add the registration number and record the screencast again. LibreOffice (for the PDFs) isn't installed on the PC, so it has to be downloaded first. Keep this folder off GitHub, because the marker's password is in it.
   - **Still to do when the user sends their registration number:** run `pack/assemble.py ../Netheret ../Submission <number>` (see that README). It makes the folder again with the number in the five file names. Then zip the folder. It stops if the user has typed something into the Word files: put their words in `logs/content_change.py` first, or rename the files by hand.
   - The PC's Windows uses American dates, so the date boxes in the scheduler show mm/dd/yyyy there. It isn't a bug in the app: Windows Settings > Time & language > Language & region > Regional format > English (United Kingdom).
4. Tutor design sign-off: only the tutor can sign.

**How the user has been working:** they often write part of a step and ask Claude to "do the rest" / "fix it" – Claude then finishes it, tests it, and records in log-notes.md exactly which parts Claude wrote (Source Log). They find nested `{% if %}`/`{% for %}` placement and the `REFERENCES table(column)` pattern hard; giving the exact block to paste works better than blanks for those.
**Testing on the Mac:** Flask test client for routes; for database writes Claude builds a throwaway copy (`servicehub_test` from schema.sql + seed.sql), points `get_db` at it during the test, then drops it – the real database is left alone. Playwright + Chromium in a scratch venv for browser tests (screenshots into evidence/, contrast, keyboard, phone width). Browsers block some ports (e.g. 5060) – use 5070+.
**Commit message mistake:** commit 4f003ad has pasted code as its message (it's the sidebar change). It doesn't need fixing; just note it in the Change Log as C33.

**Loose ends**
- Week 1: tutor design sign-off and the week 1 Change Log row (Project Pack checklist).

**Known gaps vs the design (fix in week 5–6 or sooner)**
- Error red is #B42318; the design's red is #912018 on #FEE4E2.
- Not built yet from the design: the Show button sitting beside the password box.
- All six test users share one test password – OK for a prototype only.
- When a booking is refused, the Scheduler empties the date and times, and both lists go back to their first choice (B197, open). The fix is small (send the typed values back to scheduler.html, like new_request does), but the package and the screencast would have to be made again.
