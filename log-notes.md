# Netheret ServiceHub – Change, Source and Test Log notes

Rough notes to copy into the real Change Log, Source Log and Test Log.
This is the **only** notes file. It combines the old dev-notes.md (Tasks 1–11) and the old log-notes.md (30/11/2026).
Old IDs: C1–C6 in the old log-notes.md are now **C12–C17**, and T1–T16 are now **T22–T37**.

**Rules for this file**
- Every change (one per commit) gets a **C** entry with what changed, why and the sources.
- Every test gets a **T** row, including tests that failed before a fix.
- Every bug gets a **B** row with the cause and the fix.
- Write it straight after each step, not at the end of the day.
- **Never write a real password here.** This file is on GitHub. The test account emails are in app.py; the test password is kept privately.

---

## Summary

| Change | Date | Version | Commit | What |
|---|---|---|---|---|
| C1 | 17/11/2026 | Pre-Alpha V0.1 | ce2e6bc | Flask set up |
| C2 | 18/11/2026 | Pre-Alpha V0.2 | b92927b | Home page as an HTML template |
| C3 | 18/11/2026 | Pre-Alpha V0.3 | a528b44 | Shared base layout (template inheritance) |
| C4 | 19/11/2026 | Pre-Alpha V0.4 | 259601a | CSS with design colours and Lexend font |
| C5 | 20/11/2026 | Pre-Alpha V0.5 | 240eb9b | Log in page (form only) |
| C6 | 23/11/2026 | Pre-Alpha V0.6 | b28c1a9 | Style the log in form |
| C7 | 23/11/2026 | Pre-Alpha V0.7 | ccf79d0 | Log in form validation |
| C8 | 23/11/2026 | Pre-Alpha V0.8 | 4595dfd | Style the log in error message |
| C9 | 23/11/2026 | Pre-Alpha V0.9 | 1726db1 | Nav bar |
| C10 | 26/11/2026 | Pre-Alpha V0.10 | 7a29120 | Style the footer |
| C11 | 26/11/2026 | Pre-Alpha V0.11 | f908c05 | Highlight the current page in the nav |
| C12 | 30/11/2026 | Pre-Alpha V0.12 | 09415a8 | Log in and log out with sessions |
| C13 | 30/11/2026 | Pre-Alpha V0.13 | dabf9e8 | Protected dashboard page |
| C14 | 30/11/2026 | Pre-Alpha V0.14 | a297579 | Server-side validation with per-field errors |
| C15 | 30/11/2026 | Pre-Alpha V0.15 | 1f62271 | Show/hide password button |
| C16 | 30/11/2026 | Pre-Alpha V0.16 | 8a5b8c8 | Browser-side validation for the log in form |
| C17 | 01/12/2026 | Pre-Alpha V0.17 | 9db3cdd | User roles saved at log in |
| C18 | 01/12/2026 | Pre-Alpha V0.18 | 4892a95 | Customer "My tickets" page |
| C19 | 01/12/2026 | Pre-Alpha V0.19 | 4892a95 | Role-specific home page after log in |
| C20 | 01/12/2026 | Pre-Alpha V0.20 | 4892a95 | Block the wrong roles with 403 |
| C21 | 01/12/2026 | Pre-Alpha V0.21 | 4892a95 | Custom 403 "Access denied" page |
| C22 | 01/12/2026 | Pre-Alpha V0.22 | 0e50ed6 | Nav links match the user's role |
| C23 | 06/12/2026 | Pre-Alpha V0.23 | 9f2dc3c, a1ce30e | "Log a new request": form, server and JS validation, confirmation (finished 07/12/2026) |
| C24 | 07/12/2026 | Pre-Alpha V0.24 | 2927423, dcc8189, 4608c37 | Ticket queue for staff, with priority badges |
| C25 | 07/12/2026 | Pre-Alpha V0.25 | 4608c37, 738aee2 | Knowledge base with search, nav link and styles (finished 08/12/2026) |
| C26 | 08/12/2026 | Pre-Alpha V0.26 | fc1edd7, 9443e87, ffb08fd, ecbddd2 | Accessibility settings: larger text, high contrast, reduce motion, dyslexia-friendly font; self-hosted fonts (finished 08/12/2026) |
| C27 | 08/12/2026 | Pre-Alpha V0.27 | abf7cff, b46bb54, 402ae54, 382aa0c | Engineer jobs, job brief, digital job sheet (finished 14/12/2026) |
| C28 | 14/12/2026 | Pre-Alpha V0.28 | 402ae54 | MySQL database from the ERD: database/schema.sql (6 tables, 9 foreign keys) and database/seed.sql (sample data) |
| C29 | 14/12/2026 | Pre-Alpha V0.29 | 402ae54, 4a1a9c7, ec6b813, 67c6978 (the queue is in ec6b813) | Flask connected to MySQL (PyMySQL): log in, ticket queue, knowledge base, jobs and job brief read the database; sample lists removed |
| C30 | 14/12/2026 | Pre-Alpha V0.30 | 36166a6, 0f1dc43, 382aa0c | Forms save to the database: new request (INSERT), My tickets (customer's own only), job sheet (UPDATE) |
| C31 | 14/12/2026 | Pre-Alpha V0.31 | 5774c81, 3a52dca | Scheduler: bookings list and "Book an engineer" with clash check |
| C32 | 14/12/2026 | Pre-Alpha V0.32 | 0808247 + earlier | Performance dashboard: key numbers and Chart.js bar chart |
| C33 | 14/12/2026 | Pre-Alpha V0.33 | 4f003ad (commit message is pasted code by mistake) | Staff sidebar menu; chart data moved to canvas attributes |
| C34 | 14/12/2026 | Pre-Alpha V0.34 | a0543c0 | Phone layout: tables become cards |
| C35 | 14/12/2026 | Pre-Alpha V0.35 | e1b4fd6 | Priority questions and SLA deadline |
| C36 | 15/12/2026 | Pre-Alpha V0.36 | 52157a3 | Account lock-out after 5 wrong passwords (finished 15/12/2026) |
| C37 | 15/12/2026 | Pre-Alpha V0.37 | c62ec6b | Logo and skip link (finished 15/12/2026) |
| C38 | 15/12/2026 | Pre-Alpha V0.38 | 8c4c1b6, 49ecb85, c58feb1 | Ticket details page: open, change status, assign, escalate, history (finished 15/12/2026) |
| C39 | 17/12/2026 | Pre-Alpha V0.39 | 11eff99, 6885fe5, a93d92e | Guided diagnosis: step-by-step guides, Yes / No, links from tickets (finished 17/12/2026) |
| C40 | 17/12/2026 | Pre-Alpha V0.40 | 44bb9bf | CSRF protection on every form (finished 17/12/2026) |
| C41 | 17/12/2026 | Pre-Alpha V0.41 | efcfa1d | Secret key out of the code, and spaces in passwords (finished 17/12/2026) |
| C42 | 17/12/2026 | Pre-Alpha V0.42 | 85e6b2e | Security log: refused pages are recorded (finished 17/12/2026) |
| C43 | 17/12/2026 | Pre-Alpha V0.43 | 85e6b2e | Error page, debug mode off by default, booking date and phone Search button (finished 17/12/2026) |
| C44 | 17/12/2026 | Pre-Alpha V0.44 | 4dd2d08 | Red borders on fields with errors (finished 17/12/2026) |
| C45 | 17/12/2026 | Pre-Alpha V0.45 | 6151ba6, 501ed6b, 4e86cc5, 670ec6d | Automated tests with pytest (finished 17/12/2026) |
| C46 | 17/12/2026 | Pre-Alpha V0.46 | 2568190, 670ec6d | Close database connections after a crash (finished 17/12/2026) |
| C47 | 18/12/2026 | Pre-Alpha V0.47 | 28f0c13 | Scheduler checks the ticket and the engineer (finished 18/12/2026) |
| C48 | 18/12/2026 | Pre-Alpha V0.48 | ce9f6cb | New request form: radio buttons checked in the browser (finished 18/12/2026) |
| C49 | 18/12/2026 | Pre-Alpha V0.49 | ce9f6cb | Menu button on phones (finished 18/12/2026) |
| C50 | 18/12/2026 | Pre-Alpha V0.50 | ce9f6cb | Comments in all the code (finished 18/12/2026) |
| C51 | 18/12/2026 | Pre-Alpha V0.51 | 3b2e3d5 | Staff can log a request for a customer (finished 18/12/2026) |
| C52 | 18/12/2026 | Pre-Alpha V0.52 | 3b2e3d5 | My jobs: engineers see only their own visits, and tier 2 can use it (finished 18/12/2026) |
| C53 | 18/12/2026 | Pre-Alpha V0.53 | 3b2e3d5 | Tablet layout, and tests for speed and other browsers (finished 18/12/2026) |
| C54 | 18/12/2026 | Documents only | not in the repository | Final Change and Source Log, and final Test Log, in the official templates |
| C55 | 18/12/2026 | Documents only | 271cfa7 | Set-up guide (README.md), and the folder to hand in with the final version and five earlier ones |
| C56 | 18/12/2026 | Documents only | not in the repository | Screencast of the final version, and both final logs brought up to date |
| C57 | 18/12/2026 | Documents only | not in the repository | The final file names, and one ZIP file to hand in |

---

## Change and Source Log

### C1 – Flask set up
**Date:** 17/11/2026 · **Version:** Pre-Alpha V0.1 · **Commit:** "Flask set up" (ce2e6bc)
**Files:** app.py, requirements.txt

**What changed**
- Created app.py: imports Flask, creates the app, one route for "/" that returns the text "Netheret ServiceHub", and starts the server with debug=True when run directly.
- Created requirements.txt listing Flask.

**Sources**
- Flask (flask.palletsprojects.com, BSD-3-Clause licence), used in app.py.
- Claude (AI) explained the code line by line. I typed it and tested it myself, and fixed the indentation bug after Claude pointed it out.

**Questions I answered**
- Changing the return text changes what the browser shows.
- Without @app.route("/") there's no route for "/", so the page gives a 404 Not Found.

**Tests:** T1–T3 · **Bugs:** B1–B2

---

### C2 – Home page as an HTML template
**Date:** 18/11/2026 · **Version:** Pre-Alpha V0.2 · **Commit:** "Home page template" (b92927b)
**Files:** app.py, templates/home.html, .gitignore

**What changed**
- app.py imports render_template, and the "/" route returns render_template("home.html") instead of plain text.
- Created templates/home.html: a basic HTML page with a title (the browser tab text) and an h1 heading "Netheret ServiceHub".
- .gitignore: added dev-notes.md (my old private notes file).

**Sources**
- Flask's render_template (Flask docs, BSD-3-Clause licence).
- Claude (AI) gave hints and checked my code. I wrote home.html and the app.py changes myself.

**Questions I answered**
- Keep HTML separate from Python: they're different languages, and it's easier to maintain and reuse (separation of concerns).
- Flask finds templates because it looks in a folder called "templates" next to app.py by default (set up by Flask(__name__)). A different folder name gives a TemplateNotFound error.

**Tests:** T4–T5 · **Bugs:** B3–B4

---

### C3 – Shared base layout with template inheritance
**Date:** 18/11/2026 · **Version:** Pre-Alpha V0.3 · **Commit:** "Base layout template" (a528b44)
**Files:** templates/base.html (new), templates/home.html

**What changed**
- Created base.html: the shared page structure for every screen, with lang="en", meta charset and viewport tags, a title block, and header / main / footer sections. The main section holds a content block.
- home.html now starts with {% extends "base.html" %} and only fills in the title and content blocks (h1 and a welcome paragraph).
- Accessibility / WCAG: lang="en" for screen readers; header/main/footer landmarks so screen-reader users can jump between sections; viewport tag so it works on phones.

**Sources**
- Jinja2 template inheritance (comes with Flask, BSD-3-Clause licence; docs at jinja.palletsprojects.com).
- Claude (AI) gave the task, hints and code checks. I wrote both templates myself.

**Questions I answered**
- Changing the footer on 10 pages means editing one file (base.html), because every page extends it.
- If a page doesn't fill in the title block, the title is empty and the tab shows the URL instead. You can fix this by putting default text inside the block in base.html.

**Tests:** T6 · **Bugs:** B5–B8

---

### C4 – CSS with design colours and Lexend font
**Date:** 19/11/2026 · **Version:** Pre-Alpha V0.4 · **Commit:** "CSS colours and font" (259601a)
**Files:** static/css/style.css (new), templates/base.html

**What changed**
- base.html: added "Netheret ServiceHub" as the default title. Linked the Lexend font from Google Fonts, and linked style.css using url_for('static', ...).
- style.css: colour variables in :root, taken from the Task 1 Design Document (page 4, plus the field border from page 5): primary #1F5C4C, background #F4F6F5, text #1E2420, white #FFFFFF, amber #F2A900, field border #7A858D.
- body: Lexend font, 15px (as in the design), no margin, text colour and light grey background.
- header: green background with white text (7.80:1 contrast, passes WCAG AA and AAA, as checked on page 5 of the design doc). main: padding.

**Sources**
- Lexend font: Google Fonts (fonts.google.com/specimen/Lexend), SIL Open Font Licence 1.1, loaded in base.html.
  Legal note: loading it from Google's servers sends the user's IP address to Google (GDPR). Self-hosting the font file later would avoid this.
- Claude (AI) explained CSS variables with one example and checked my code. I wrote style.css myself.

**Tests:** T7 · **Bugs:** B9–B14

---

### C5 – Log in page (form only)
**Date:** 20/11/2026 · **Version:** Pre-Alpha V0.5 · **Commit:** "Log in page" (240eb9b)
**Files:** app.py, templates/login.html (new)

**What changed**
- app.py: new route /login that returns login.html.
- login.html extends base.html. It has the title "Log in", an h1, and a form with an email box, a password box and a submit button. Based on the wireframe (page 7) and mockup (page 14) of the design doc.
- Each input has a label linked by for/id (accessibility: screen readers read the label, and clicking the label focuses the box). Each input has a name, so Flask can read the value later.

**Sources**
- Claude (AI) gave the task, showed the label/input pattern for the email field, and checked the code. I wrote the route, the password field and the button myself.

**Questions I answered**
- type="password" masks the characters as dots so nobody can read the password over your shoulder. This is masking, not encryption. The password is still sent as plain text, so HTTPS and hashing on the server are what keep it secure.
- type="email" makes the browser check the format: "hello" (no @) is rejected with a message before the form is sent. This is client-side validation only and can be bypassed, so the server (Flask) must check it as well.

**Tests:** T8 · **Bugs:** B15–B18

---

### C6 – Style the log in form
**Date:** 23/11/2026 · **Version:** Pre-Alpha V0.6 · **Commit:** "Style login form" (b28c1a9)
**Files:** static/css/style.css

**What changed**
- form: flex column (display: flex; flex-direction: column), so the labels, inputs and button stack top to bottom with an 8px gap between them. max-width 320px, so the form doesn't stretch across wide screens.
- input: 1px border in the field border colour (#7A858D, from the design doc), 8px padding, 4px rounded corners, and font: inherit so the inputs use Lexend instead of the browser's default font.
- button: green background, white text, no border, 10px 16px padding, rounded corners, Lexend at weight 600, and cursor: pointer so it shows a hand on hover.
- Accessibility / WCAG: input:focus-visible and button:focus-visible get a 2px green outline with a 2px gap, so keyboard users can see which field they're on. The green outline on the light grey background is 7.18:1, and the field border on white is 3.77:1 (WCAG 1.4.11 needs 3:1 for parts of a control).

**Sources**
- Claude (AI) explained flexbox (what a flex column is), shorthand values, font: inherit and :focus-visible, and checked my code after each step. I wrote the CSS myself.

**Questions I answered**
- Comma vs space in selectors: a comma means "both of these", a space means "the second one inside the first".

**Tests:** T9 · **Bugs:** B19–B24

---

### C7 – Log in form validation
**Date:** 23/11/2026 · **Version:** Pre-Alpha V0.7 · **Commit:** "Login form validation" (ccf79d0)
**Files:** templates/login.html, app.py

**What changed**
- login.html: the form has method="post" and action="{{ url_for('login') }}". POST sends the data in the request body, not the URL, so the password doesn't show in the address bar or browser history.
- app.py: imports request. The /login route accepts both GET (show the page) and POST (form submitted): `@app.route("/login", methods=["GET","POST"])`.
- app.py: login() starts with error = None. On POST it reads the email and password with request.form.get("email", "").strip(), and if either is empty it sets error to "Please enter your email and password". .strip() removes spaces, so a field with only spaces counts as empty.
- app.py: render_template("login.html", error=error) sends the error to the template.
- login.html: {% if error %} shows <p role="alert">{{error}}</p> under the h1, only when there is an error. role="alert" makes screen readers read the message out as soon as it appears (WCAG 3.3.1 Error Identification).
- This is server-side validation, so it works even if someone bypasses the browser's type="email" check.

**Sources**
- Flask request object and route methods (Flask docs, BSD-3-Clause licence).
- Claude (AI) explained GET vs POST, attributes vs tags, url_for, decorators, request.form.get and print vs return values, and gave a skeleton with blanks for login() that I filled in. I wrote the code and fixed each bug after Claude pointed it out.

**Questions I answered**
- Why POST for log in: GET puts the form data in the URL, so the password would show in the address bar, history and server logs.
- Why 405: a Flask route only allows GET unless methods says otherwise.

**Tests:** T10–T14 · **Bugs:** B25–B33

---

### C8 – Style the log in error message
**Date:** 23/11/2026 · **Version:** Pre-Alpha V0.8 · **Commit:** "Style login error message" (4595dfd)
**Files:** templates/login.html, static/css/style.css

**What changed**
- login.html: the error <p> has class="error".
- style.css: new colour variable --error: #B42318 (dark red).
- .error rule: red text on a pale red background (#FDECEA), a 4px red stripe on the left, 8px 12px padding, rounded corners and max-width 320px to match the form.
- Accessibility / WCAG: the error text on its background is 5.75:1 (passes AA for normal text). The message is also in words, not just shown by colour (WCAG 1.4.1).

**Sources**
- Claude (AI) explained classes and suggested the colour values. I wrote the class and CSS rule myself.

**Tests:** T15 · **Bugs:** B34

---

### C9 – Nav bar
**Date:** 23/11/2026 · **Version:** Pre-Alpha V0.9 · **Commit:** "Add nav bar" (1726db1)
**Files:** templates/base.html, static/css/style.css

**What changed**
- base.html: the header holds the site name and a <nav> with two links, Home ({{url_for('home')}}) and Log in ({{url_for('login')}}). It's in base.html, so it shows on every page. url_for builds the URLs from the function names, so the links keep working if a URL changes.
- header: flex row with justify-content: space-between (site name on the left, links on the right) and align-items: center.
- nav: flex with a 16px gap between the links.
- nav a: white, bold (600), no underline. nav a:hover brings the underline back.
- Accessibility / WCAG: <nav> is a landmark that screen-reader users can jump to. nav a:focus-visible gives keyboard users a 2px amber outline. Amber is used instead of green because a green outline wouldn't show on the green header (amber on green is 3.88:1, which passes the 3:1 needed for focus indicators).

**Sources**
- Claude (AI) explained flex rows, justify-content / align-items, descendant selectors and :hover. I wrote the HTML and CSS myself.

**Tests:** T16–T17 · **Bugs:** B35

---

### C10 – Style the footer
**Date:** 26/11/2026 · **Version:** Pre-Alpha V0.10 · **Commit:** "Style footer" (7a29120)
**Files:** static/css/style.css

**What changed**
- footer: green background, white text, 16px padding, centred text, 13px font (smaller than the 15px body text).
- Sticky footer: body is a flex column with min-height: 100vh (at least the height of the browser window), and main has flex: 1 so it fills the leftover space. This keeps the footer at the bottom of the screen on short pages like log in.

**Sources**
- Claude (AI) explained vh, min-height and flex: 1. I wrote the CSS myself.

**Tests:** T18–T19 · **Bugs:** none

---

### C11 – Highlight the current page in the nav
**Date:** 26/11/2026 · **Version:** Pre-Alpha V0.11 · **Commit:** "Highlight current page in nav" (f908c05)
**Files:** templates/base.html, static/css/style.css

**What changed**
- base.html: each nav link has {% if request.endpoint == 'home' %}aria-current="page"{% endif %} (and the same for 'login') inside its opening tag. request.endpoint is the function name of the page being shown, so only the current page's link gets the attribute.
- style.css: nav a[aria-current="page"] gets a 2px amber bottom border with 2px padding. This is different from the hover underline, so "current page" and "hovering" look different.
- Accessibility / WCAG: aria-current="page" makes screen readers say "current page" on that link, so the highlight isn't only visual.

**Sources**
- Claude (AI) explained request.endpoint, aria-current and attribute selectors, and checked my code. I wrote the template and CSS changes myself.

**Tests:** T20–T21 · **Bugs:** B36–B37

---

### C12 – Log in and log out with sessions
**Date:** 30/11/2026 · **Version:** Pre-Alpha V0.12 · **Commit:** "Log in and log out with session" (09415a8)
**Files:** app.py, templates/base.html

**What changed**
- The log in form now checks the email and password against a stored test user in a `USERS` dictionary (email → password hash).
- Passwords are stored as a **hash**, not plain text. The hash is made with Werkzeug `generate_password_hash` and checked with `check_password_hash`.
- `app.secret_key` is set, because Flask uses it to sign the session cookie.
- A wrong email or password shows one general message, "Incorrect email or password".
- On success the email is saved in the Flask `session` (a signed cookie) and the user is sent to the home page (changed to the dashboard in C13).
- New `/logout` route that removes the user from the session with `session.pop("user", None)` and goes back to the home page.
- base.html: the nav shows Log out when logged in and Log in when logged out. The header shows "Logged in as …".

**Why:** FR (log in / log out) and NFR security (no plain-text passwords).

**Design change to record:** the design said **bcrypt**; I used Werkzeug's default **scrypt** instead. Reason: it comes with Flask, so there's no extra library, and it's just as secure for this prototype.

**Sources**
- Flask docs (sessions, `redirect`, `url_for`); Werkzeug docs (`werkzeug.security`).
- Claude (AI tutor) explained the concepts and checked my code. I wrote the code myself.

**Tests:** T22–T25 · **Bugs:** B38–B45

---

### C13 – Protected dashboard page
**Date:** 30/11/2026 · **Version:** Pre-Alpha V0.13 · **Commit:** "Protected dashboard page" (dabf9e8)
**Files:** app.py, templates/dashboard.html (new), templates/base.html, templates/home.html, .gitignore

**What changed**
- New `/dashboard` page that says "Welcome back, <email>".
- If no one is logged in, it redirects to the log in page.
- A successful log in now goes to the dashboard instead of the home page.
- The nav shows a Dashboard link when logged in, and it's highlighted (aria-current) on that page.
- Fixed the test user's email (it was misspelt) and the `session.pop` default (B44, B45).

**Why:** pages for logged-in users must not be reachable by guests (security NFR).

**Sources**
- Flask docs.
- Claude (AI tutor).

**Tests:** T26 · **Bugs:** B46

---

### C14 – Server-side validation with per-field errors
**Date:** 30/11/2026 · **Version:** Pre-Alpha V0.14 · **Commit:** "Server-side validation with per-field errors" (a297579)
**Files:** app.py, templates/login.html, static/css/style.css

**What changed**
- Python checks each field and stores messages in an `errors` dictionary:
  - Empty email: "Enter your email address".
  - Email without `@` or `.`, or over 254 characters: "Enter an email address like name@company.co.uk".
  - Password under 12 characters: "Your password must be at least 12 characters".
- Each message appears under its own field (`.field-error`, red 13px text). It's linked to the input with `aria-describedby`, so screen readers read it.
- The email and password are only checked against `USERS` if there are no field errors. A wrong log in still shows one general message, "Incorrect email or password". It doesn't say which part was wrong, which is safer.
- Added `novalidate` to the form, so my own messages show instead of the browser's.
- The test user was given a new password of 12+ characters to meet the new rule.

**Why:** validation rules from the design, and accessibility NFRs (clear error messages linked to fields).

**Sources**
- Flask docs (`request.form`).
- Claude (AI tutor).

**Tests:** T27–T29 · **Bugs:** B47–B48

---

### C15 – Show/hide password button
**Date:** 30/11/2026 · **Version:** Pre-Alpha V0.15 · **Commit:** "Show/hide password button" (1f62271)
**Files:** static/js/validation.js (new), templates/base.html, templates/login.html, static/css/style.css

**What changed**
- First **JavaScript** file (my second programming language).
- A "Show"/"Hide" button switches the password box between hidden and visible.
- The button uses `aria-pressed`, so screen readers know if it's on or off. `type="button"` stops it from submitting the form.
- New `.button-secondary` style (white with a green border).
- The script is linked in base.html with `url_for('static', filename='js/validation.js')`.

**Why:** accessibility and usability (users can check what they typed).

**Sources**
- MDN docs (`getElementById`, `addEventListener`).
- Claude (AI tutor).

**Tests:** T30 · **Bugs:** B49–B51

---

### C16 – Browser-side validation for the log in form
**Date:** 30/11/2026 · **Version:** Pre-Alpha V0.16 · **Commit:** "Browser-side validation for login form" (8a5b8c8)
**Files:** static/js/validation.js, templates/login.html

**What changed**
- JavaScript checks the form **before** it's sent. It uses the **same rules and messages** as the server.
- If something is wrong, it stops the form being sent (`event.preventDefault()`), shows the messages and moves the cursor to the first problem (`.focus()`).
- The form was given `id="login-form"`.
- The error `<p>` tags now always exist, so JavaScript has somewhere to write.
- The server checks are kept as a backup in case JavaScript is turned off.

**Why:** faster feedback for users (no page reload); two layers of validation.

**Sources**
- MDN docs (submit event, `preventDefault`, `includes`).
- Claude (AI tutor).

**Tests:** T31–T34 · **Bugs:** B52

---

### C17 – User roles saved at log in
**Date:** 01/12/2026 · **Version:** Pre-Alpha V0.17 · **Commit:** "Change" (9db3cdd) – this was "Step 3A"
**Files:** app.py, templates/base.html

**What changed**
- `USERS` is now a dictionary of dictionaries. Each email has a `"hash"` and a `"role"`.
- There's one test user for each role from FR02: customer, tier1, tier2, tier3, manager, admin.
- One test hash is stored in `TEST_HASH` and reused, so it isn't repeated six times. All test users share the same test password; this is OK for a prototype only.
- At log in the role is saved in the session (`session["role"]`). Only the role is saved, never the hash, because the session is a cookie sent to the browser.
- Log out removes the role too.
- The header shows "Logged in as <email> (<role>)".

**Why:** FR02 role-based access control (first step).

**Sources**
- Claude (AI tutor).

**Tests:** T35–T37 · **Bugs:** B53–B56

---

### C18 – Customer "My tickets" page
**Date:** 01/12/2026 · **Version:** Pre-Alpha V0.18 · **Commit:** "Role checks and 403 page" (4892a95)
**Files:** app.py, templates/customer/my_tickets.html (new)

**What changed**
- New route `/my-tickets` (function `my_tickets`). Like the dashboard, it sends anyone who isn't logged in to the log in page.
- New template `templates/customer/my_tickets.html`, extending base.html, with the heading "My Tickets" and the placeholder text "You have no open tickets yet". Real tickets will come from the database in Week 3.
- First page in the `customer/` subfolder, so customer and staff templates are kept apart (easier for someone else to maintain). render_template takes the path from the templates folder: `"customer/my_tickets.html"`.
- Template file names are all lowercase, because Linux servers treat capitals as different letters.

**Why:** first step of Week 2 Task 7 – each role gets its own home page (FR01: "user is redirected to their role-specific home page"; FR14 customer portal; user story "see the progress of my request").

**Sources**
- Flask docs (render_template, redirect, url_for).
- Claude (AI tutor) explained template subfolders and checked my code. I wrote the route and template myself. Claude ran the tests with Flask's test client.

**Tests:** T38–T41 · **Bugs:** B57–B59

---

### C19 – Role-specific home page after log in
**Date:** 01/12/2026 · **Version:** Pre-Alpha V0.19 · **Commit:** "Role checks and 403 page" (4892a95)
**Files:** app.py

**What changed**
- After a successful log in, `login()` checks `user["role"]`: customers are sent to My tickets (`url_for("my_tickets")`), and all staff roles (tier1, tier2, tier3, manager, admin) to the dashboard.

**Why:** FR01 – "user is redirected to their role-specific home page"; FR02 role-based access control (Week 2 Task 7).

**Sources**
- Claude (AI tutor) gave the if/else shape with blanks and checked my code. I filled it in myself. Claude ran the tests with Flask's test client.

**Tests:** T42–T44 · **Bugs:** B60

---

### C20 – Block the wrong roles with 403
**Date:** 01/12/2026 · **Version:** Pre-Alpha V0.20 · **Commit:** "Role checks and 403 page" (4892a95)
**Files:** app.py

**What changed**
- app.py imports `abort` from Flask.
- `dashboard()`: after the log in check, customers get `abort(403)` (Forbidden), so only staff can open the dashboard.
- `my_tickets()`: after the log in check, anyone whose role isn't "customer" gets `abort(403)`.
- The role check comes **after** the log in check on purpose: a logged-out visitor has no role in the session, so they must be sent to log in first.
- 403 means "logged in, but not allowed here"; being sent to log in is for people who aren't logged in.

**Why:** FR02 role-based access control and its acceptance criterion: a user who opens a page for another role by URL is denied with a 403 (principle of least privilege; data protection NFR).

**Sources**
- Flask docs (`abort`).
- Claude (AI tutor) explained 403 vs redirecting to log in, `abort()` and `!=`, gave the if shape with blanks, and checked my code. I wrote the checks myself. Claude ran the tests with Flask's test client.

**Tests:** T45–T47 · **Bugs:** B61–B63

---

### C21 – Custom 403 "Access denied" page
**Date:** 01/12/2026 · **Version:** Pre-Alpha V0.21 · **Commit:** "Role checks and 403 page" (4892a95)
**Files:** app.py, templates/403.html (new)

**What changed**
- New template `templates/403.html` (in the main templates folder, because any role can see it). It extends base.html, so the header, nav and footer stay, with the heading "Access denied", the message "You don't have permission to view this page" (wording from my design document) and a link back to the home page using `url_for('home')`.
- app.py: `@app.errorhandler(403)` – whenever any page calls `abort(403)`, Flask shows this page. It returns `render_template("403.html"), 403`, so the page is still sent with the 403 code, not 200 OK.
- Fixed B63: the log in check in dashboard() and my_tickets() now looks for `"role"` instead of `"user"`, so an old session without a role goes to log in instead of crashing.
- UX: a blocked user now gets a clear message and a way back, in the same layout as the rest of the site, instead of a plain white "Forbidden" page.

**Why:** FR02 acceptance criterion ("Access is denied (403 page)") and the design's error message for the wrong role. Clear error messages NFR.

**Sources**
- Flask docs (`errorhandler`, returning a status code with a template).
- Claude (AI tutor) explained error handlers and gave a 404 example, and checked my code. I wrote the handler and the template myself. Claude ran the tests (Flask test client, and Playwright + Chromium for the screenshot).

**Tests:** T48–T52 · **Bugs:** B64–B65 (B63 fixed here)

---

### C22 – Nav links match the user's role
**Date:** 01/12/2026 · **Version:** Pre-Alpha V0.22 · **Commit:** "Role checks, 403 page and role-aware nav" (0e50ed6)
**Files:** templates/base.html

**What changed**
- The nav now asks two questions, one inside the other: "is anyone logged in?" (`{% if session.role %}`), and then "are they a customer?" (`{% if session.role == "customer" %}`).
- Customers see Home, **My tickets**, Log out. Staff (tier1–3, manager, admin) see Home, **Dashboard**, Log out. Logged-out visitors see Home, Log in.
- The My tickets link uses `url_for('my_tickets')` and gets `aria-current="page"` (amber underline) on its own page, like the other links.
- Fixes B65: customers no longer get a Dashboard link that leads to "Access denied".

**Why:** FR02 – "menus, pages and data restricted to that role"; usability NFR (consistent navigation, no links to pages the user can't open). Completes Week 2 Task 7.

**Sources**
- Jinja docs (nested if blocks).
- Claude (AI tutor) explained nested ifs with a diagram and a nav shape with blanks, and checked my code. I wrote it myself. Claude ran the tests (Flask test client, and Playwright + Chromium for the screenshot).

**Tests:** T53–T57 · **Bugs:** B66–B67 (B65 fixed here)

---

### C23 – "Log a new request" page and form
**Date:** 06/12/2026 · **Version:** Pre-Alpha V0.23 · **Commits:** "Log a new request page and form" (9f2dc3c), "New request: JavaScript validation" (a1ce30e)
**Files:** app.py, templates/customer/new_request.html (new), templates/customer/my_tickets.html, static/css/style.css

**What changed (step 1 of 4: page and form)**
- New route `/new-request` (function `new_request`, GET and POST). It has the same two checks as My tickets: not logged in → log in page; not a customer → 403.
- New template `customer/new_request.html` with a form: a title box (`<input>`) and a description box (`<textarea>`, a box for several lines of text, 6 rows tall).
- A link from My tickets to the new page.
- style.css: the input rule and the keyboard focus rule now include `textarea`, so the description box has the same font, border and green focus outline as the title box. One rule can style several elements by listing them with commas.
- **Step 1 finished 06/12/2026.**
- **Step 2 finished 07/12/2026 (server-side validation):** all tests pass (T73–T75, T77, T79). `new_request()` now has an `errors` dictionary and starts `title` and `description` as empty text so the page can't crash on GET. The description rules (20–2000 with the design's messages) work. The template has `aria-describedby` and error `<p>` tags. First attempt failed its tests: see T66–T71 and B74–B80.
- **Step 3 finished 07/12/2026 (confirmation message):** a valid request now redirects to My tickets (Post/Redirect/Get, so refreshing can't send it twice) and shows the message once with `flash`. Tests T83, T85–T87 pass. imported `flash`; base.html shows flashed messages in a `{% for %}` loop with `role="status"`; new `.success` style. First attempt failed its tests: see T80–T82 and B81–B85.
- **Step 4 finished 07/12/2026 (JavaScript validation):** all browser tests pass (T94). new block at the bottom of validation.js with its own names (`requestForm`, `title`, `description`, `titleError`, `descriptionError`) so it doesn't clash with the login block. First copy reused `const form` and broke the whole file (B87). Tests T88–T92.

**Why:** FR03 – customers log a support request online without phoning; acceptance point: a customer can log a request in 3 clicks or fewer (Log in → My tickets → Log a new request). FR02 – only customers can open it.

**Sources**
- MDN Web Docs (`<textarea>`, `rows`).
- Claude (AI tutor) explained textarea and gave the step list, and checked my code. I wrote the route and templates myself. Claude ran the tests (Flask test client).

**Tests:** T58–T94 · **Bugs:** B68–B90

---

### C24 – Ticket queue for staff
**Date:** 07/12/2026 · **Version:** Pre-Alpha V0.24 · **Commits:** "Staff land on the ticket queue; queue link in nav" (2927423), "Priority badges in the ticket queue" (dcc8189); table styles went in with 4608c37
**Files:** app.py, templates/staff/queue.html (new), templates/base.html, static/css/style.css

**What changed (step 1: page and table of sample tickets)**
- New route `/queue` (function `queue`): not logged in → log in page; wrong role → 403. Allowed roles are checked with `not in [...]`, a list.
- New folder templates/staff and template `staff/queue.html` with a `<table>`: `<thead>` with `<th scope="col">` headings (screen readers announce the column) and a `{% for ticket in tickets %}` loop that makes one row per ticket.
- `TICKETS`: a list of 4 sample ticket dictionaries (ref, title, customer, priority, status, tier), until the database in Week 3. NH-1003 and NH-1004 written by Claude (AI) at my request – record in the Source Log.
- **Step 1 finished 07/12/2026:** T97–T98 pass.
- **Step 3 finished 07/12/2026 (priority badges, T104):** each priority is shown as a coloured pill with a symbol and the word (▲ High red, ● Medium amber, ▼ Low green), so it never relies on colour alone. The symbol has `aria-hidden="true"` so screen readers only say the word. The class comes from the data with the Jinja filter `|lower` (`badge-high` etc.). The six colours are new CSS variables in `:root` (`--high-bg`, `--high-text` …), and `.success` now uses `--low-bg`/`--low-text` instead of repeated hex codes. **Written by Claude (AI) at my request** – the template line, the variables and the badge rules (record in the Source Log).
- **Step 4 started 07/12/2026 (table styles):** `table` (border-collapse, width 100% up to 900px), one `th, td` rule for padding, left alignment and a line under each row, and a green heading row. First attempt: T106, B101–B102; fixed by Claude (AI) at my request (T107). **C24 finished 07/12/2026.**
- **Design change (07/12/2026, T105):** removed the ▲ ● ▼ symbols; badges are now **colour + word** only. Reason: the word alone already means priority isn't shown by colour alone (WCAG 1.4.1 Use of Colour), and it's simpler. The design mentioned Tabler Icons; I chose not to add an icon library for this. Done by Claude (AI) at my request.
- **Step 2 finished 07/12/2026 (T103):** login sends Tier 1–3 to the queue with an `elif ... in [...]`; base.html gets a Queue link hidden from the admin with `{% if session.role != "admin" %}`. First attempt: T99, B96–B97.

**Why:** FR04 – staff see a queue of tickets to work on; FR02 – only Tier 1–3 and the Manager can see it.

**Sources**
- MDN Web Docs (`<table>`, `<th scope>`); Jinja docs (`for` loops).
- Claude (AI tutor) gave the step list, the table shape and the first two sample tickets, wrote sample tickets NH-1003 and NH-1004 when I asked, checked my code and ran the tests (Flask test client). I wrote the route and template myself.

**Tests:** T95–T107 · **Bugs:** B91–B102

---

### C25 – Knowledge base with search
**Date:** 07/12/2026–08/12/2026 · **Version:** Pre-Alpha V0.25 · **Commits:** "Knowledge base page with search" (4608c37, step 1), "Knowledge base nav link and styles" (738aee2, steps 2–3)
**Files:** app.py, templates/staff/knowledge_base.html (new), templates/base.html, static/css/style.css

**What changed (step 1: page, sample articles, search)**
- `ARTICLES`: 3 sample help articles (title, category, summary) until the database in Week 3.
- New route `/knowledge-base` (function `knowledge_base`) for tier1–3 and manager; others get 403, logged-out visitors go to log in.
- Search form uses **GET** (it only reads, nothing changes) with `role="search"` and a labelled `type="search"` box. The route reads `request.args.get("q")`, loops through the articles and keeps those whose title contains the search words, ignoring capitals (`.lower()` on both sides). An empty search shows everything.
- The template uses `{% for %} … {% else %}` to show "No articles match …" when nothing is found, and keeps the search words in the box.
- **Step 2 finished 08/12/2026 (nav link):** base.html has a Knowledge base link inside the same `{% if session.role != "admin" %}` block as Ticket queue, so tier1–3 and the manager see it and the admin doesn't. It gets `aria-current` on its own page. First attempt put it after the block's `{% endif %}` with an extra `{% endif %}`, which crashed every page (T111, B105). Also fixed the missing `)` in the server's description message in app.py (B103, from C23).
- **Step 3 finished 08/12/2026 (styles, T115):** style.css gets `form[role="search"]` – an attribute selector that picks out only the search form – with `flex-direction: row` so the label, box and button sit on one line; it's more specific than `form`, so other forms stay as columns. New `article` rule: white box (`var(--white)`), padding, 4px rounded corners, 12px gap, max 600px wide; `article h2 { margin-top: 0 }`. First attempt used `sideways`, which isn't a CSS value (T114, B106). Then `margin-bottom: 16px` on the search form for a gap above the first article (padding was tried first – T116, B107). **C25 finished 08/12/2026.**

**Why:** FR07 – Tier 1 staff search the knowledge base to fix common problems; FR02 – staff only.

**Sources**
- Flask docs (`request.args`); Jinja docs (`for … else`); MDN (`<input type="search">`, `role="search"`, `<article>`).
- Claude (AI tutor) gave the step list and code with blanks. I wrote the route shape and copied in the template; **Claude filled in the blanks at my request** (`.lower()`, `results.append(article)`, `articles=results, search=search`, `value="{{ search }}"`, `article.category` and `article.summary`). Claude ran the tests (Flask test client).

**Tests:** T108–T118 · **Bugs:** B103–B107

---

### C26 – Accessibility settings
**Date:** 08/12/2026 · **Version:** Pre-Alpha V0.26 · **Commit:** fc1edd7, 9443e87, ffb08fd, ecbddd2
**Files:** app.py, templates/settings.html (new), templates/base.html, static/js/settings.js (new), static/css/style.css, static/fonts/Lexend/ (4 files), static/fonts/OpenDyslexic/ (3 files, new)

**What changed (step 1: page and form)**
- New route `/settings` (function `settings`) for every logged-in role – only the "not logged in → log in page" check, no 403.
- New template `settings.html` (in templates/, not customer/ or staff/, because everyone uses it): a `<form id="settings-form">` with a `<fieldset>` and `<legend>Display</legend>` grouping three checkboxes (`type="checkbox"`), each with a label after it: Larger text (`large-text`), High contrast (`high-contrast`), Reduce motion (`reduce-motion`). No button – JavaScript will save each choice when it's ticked (step 2).
- base.html: a Settings link for everyone logged in, just before Log out, outside the customer/staff `if`.
- **Step 1 finished 08/12/2026 (T120–T123):** each checkbox and its label sit in a `<div>` so they're one per line (B110).
- **Step 2 finished 08/12/2026 (T127):** new file static/js/settings.js, loaded in base.html after validation.js. A list `SETTINGS` of the 3 ids and a `for (const name of SETTINGS)` loop: on every page it reads `localStorage.getItem(name) === "true"` and switches that class on `<html>` with `classList.toggle(name, on)`; on the settings page it ticks the box to match and, on `change`, saves `box.checked` and toggles the class. I wrote the outline and line 14–15; I didn't understand the loop variable `name` after three tries (T124–T126, B112–B114), so **Claude (AI) wrote lines 6, 7, 10 and 12 at my request** and explained them – record in the Source Log.
- **Step 3 started 08/12/2026 (CSS):** the three `font-size: 13px` lines (footer, `.field-error`, `.badge`) changed to `0.875rem` **by Claude (AI) at my request**, so small text grows with the larger-text setting (`rem` = times the font size on `<html>`).
- **Step 3 finished 08/12/2026 (T128–T129):** `html { font-size: 15px }` and body `1rem`, so every size follows `<html>`; `.large-text { font-size: 20px }` makes the whole site about a third bigger. `.high-contrast` gives the colour variables new values (black `--primary`, `--text` and `--field-border`, white `--background`) – no other rules needed because everything uses the variables. `.reduce-motion *` turns off transitions and animations with `!important` (rule given by Claude (AI) to copy – record in the Source Log).
- **Step 4 started 08/12/2026 (fonts):** downloaded Lexend (3 weights + OFL.txt) into static/fonts/Lexend/ and OpenDyslexic (Regular + Bold) into static/fonts/OpenDyslexic/ – see Sources.
- **Fonts self-hosted 08/12/2026 (T133):** five `@font-face` rules at the top of style.css (Lexend 400/600/700, OpenDyslexic 400/700) with `src: url("../fonts/...")` and `font-display: swap`; the Google Fonts `<link>` removed from base.html, so no visitor data goes to Google. First attempts: T131–T132, B117.
- **Step 4 finished 08/12/2026 (T136):** 4th checkbox `dyslexia-font` (Dyslexia-friendly font) in settings.html; `"dyslexia-font"` added to the `SETTINGS` list in settings.js – the loop handles it with no other code; `.dyslexia-font body { font-family: "OpenDyslexic", sans-serif; }` in style.css. First attempts: T134–T135, B118–B119. **C26 finished 08/12/2026 – FR12 complete (all four settings from the design).**
- Plan: step 2 JS saves choices in `localStorage` and applies them on every page; step 3 CSS for each setting; step 4 dyslexia-friendly font.

**Why:** FR12 (High) – accessibility settings: text size up to 200%, high contrast, reduced motion, dyslexia-friendly font (design); WCAG 2.2 AA (NFR); assessment criterion 6.2 (UI and UX).

**Sources**
- MDN Web Docs (`<input type="checkbox">`, `<fieldset>`, `<legend>`, `localStorage`, `classList.toggle`, `for...of`).
- **Lexend font** (self-hosted from step 4) – Google Fonts, https://fonts.google.com/specimen/Lexend (source project https://github.com/googlefonts/lexend). Files: static/fonts/Lexend/Lexend-Regular.ttf, Lexend-SemiBold.ttf, Lexend-Bold.ttf (weights 400/600/700, from the "static" folder of the Google Fonts download, downloaded 08/12/2026). Licence: **SIL Open Font License 1.1**, "Copyright 2018 The Lexend Project Authors … with Reserved Font Name "RevReading Lexend"" (from the OFL.txt in the download, kept in the same folder). Legal: OFL lets the font be used, embedded and shared free of charge with software, as long as the licence and copyright notice go with it, the font isn't sold on its own, and a modified version isn't given the reserved name. Not modified. Self-hosting also stops visitors' IP addresses being sent to Google (UK GDPR).
- **OpenDyslexic font** – https://opendyslexic.org (download: https://antijingoist.itch.io/opendyslexic; source: https://github.com/antijingoist/opendyslexic, archived 11/08/2025, moved to https://forge.hackers.town/antijingoist/opendyslexic). Files: static/fonts/OpenDyslexic/OpenDyslexic-Regular.otf and OpenDyslexic-Bold.otf, downloaded 08/12/2026. Licence: **SIL Open Font License 1.1**, "Copyright (c) 2019-07-29, Abbie Gonzalez … with Reserved Font Name OpenDyslexic". The download had no licence file, so Claude (AI) fetched OFL.txt from the GitHub repository (https://github.com/antijingoist/opendyslexic/blob/main/OFL.txt) and saved it in the font folder, as the licence requires the notice to go with the font. Legal: as Lexend; not modified, so the name OpenDyslexic can be used.
- Claude (AI) looked up and checked both licences and download addresses at my request, and moved the OpenDyslexic folder out of the Lexend folder.
- Claude (AI tutor) gave the step plan and explained checkboxes and fieldset/legend with small examples, and checked my code. I wrote the route, template and nav link myself. Claude ran the tests.

**Tests:** T119–T137 · **Bugs:** B108–B119

---

### C27 – Engineer jobs, job brief and job sheet
**Date:** 08/12/2026 · **Version:** Pre-Alpha V0.27 · **Commit:** abf7cff, b46bb54, 402ae54, 382aa0c
**Files:** app.py, templates/staff/jobs.html (new), templates/staff/job_brief.html (new), templates/404.html (new), templates/base.html, static/css/style.css

**What changed (step 1: My jobs page)**
- `JOBS`: 3 sample on-site jobs (ref, linked ticket, customer, address, time, task, what to bring) until the database in Week 3. **Written by Claude (AI)**, linked to the existing sample tickets – record in the Source Log. Addresses are made up.
- New route `/jobs` (function `jobs`) and template `staff/jobs.html`: a table (Job, Time, Customer, Address, Task) with a `{% for job in jobs %}` loop, copied from the ticket queue.
- base.html: a jobs link only for tier3 and the manager, using `{% if session.role in ["tier3", "manager"] %}` – Jinja checks a list like Python.
- **Step 1 finished 08/12/2026 (T140).** First attempt let tier1/tier2 in (B120).
- **Step 2 started 14/12/2026 (job brief page, MacBook):** route with a variable `/jobs/<ref>` (function `job_brief(ref)`) that loops through `JOBS` to find the matching ref and returns `abort(404)` if none matches; template `staff/job_brief.html` shows the details as a description list (`<dl>`, `<dt>` label, `<dd>` value) so screen readers announce label–value pairs, with a link back to My jobs. First attempt: T141–T143, B123–B124; fixed T144–T146.
- **Step 2 Part C (14/12/2026):** job refs in My jobs become links with `url_for('job_brief', ref=...)` (url_for can fill in the URL variable); `.nowrap` (`white-space: nowrap`) keeps refs on one line (B122); new friendly templates/404.html and `@app.errorhandler(404)` so unknown pages keep the nav and a link home; the 403 handler renamed from `not_found` to `access_denied` so its name matches what it does. First attempt: T147–T149, B125; fixed T150. **Step 2 finished 14/12/2026.** (Comment above `.nowrap` left for later, by choice.)
- **Step 3 (14/12/2026): digital job sheet (FR11).** A form on the job brief page: "Work carried out" (textarea, at least 20 characters) and "Time spent (minutes)" (`inputmode="numeric"` so tablets show the number keypad; 1–600). The route now accepts POST; `.isdigit()` checks the minutes are only digits **before** `int()` turns them into a number (so `int("abc")` can't crash it – `or` stops at the first True). Errors show under each box and what was typed is kept. A valid sheet flashes "Job sheet saved for JB-…" and redirects to My jobs. No database until Week 3, so it isn't stored yet. Photos and the customer signature from FR11 are left out of the prototype. **All tests passed first time (T151–T157).** **C27 finished 14/12/2026.**
- Assumption: Tier 3 are the on-site engineers (the roles have no separate "engineer"); the manager can see jobs too.

**Why:** FR10 – customised work schedules and job briefs for engineers; FR11 – digital job sheet; FR02 – only the right roles see it.

**Sources**
- Claude (AI tutor) chose this screen, gave the step plan and the sample `JOBS` data, and checked my code. I wrote the route, template and nav link myself. Claude ran the tests (Flask test client).

**Tests:** T138–T157 · **Bugs:** B120–B125

---

### C28 – MySQL database from the ERD
**Date:** 14/12/2026 · **Version:** Pre-Alpha V0.28 · **Commit:** 402ae54
**Files:** database/schema.sql (new), database/seed.sql (new)

**What changed (step 1: customers and users; step 2: tickets; step 3: ticket_updates, kb_articles, jobs)**
- New file database/schema.sql: the SQL that builds the database, kept in the project so both computers (and the marker) can build exactly the same database. Database name `servicehub` (the existing `netheret` database in XAMPP belongs to a separate practice project).
- `customers` and `users` tables built from the Task 1 ERD (page 20) and data dictionary (page 21): `AUTO_INCREMENT PRIMARY KEY` for IDs ("created automatically"), `NOT NULL` for required fields, `UNIQUE` on users.email, `DEFAULT 0` / `DEFAULT FALSE`, and a `FOREIGN KEY` from users.customer_id to customers.customer_id (the "has" line in the ERD). users.customer_id allows empty values because Netheret staff don't belong to a customer.
- **Step 2 – tickets table (14/12/2026):** all fields from the data dictionary; `TEXT` for the description, `DATETIME` for sla_due_at / created_at / resolved_at, `DEFAULT 'New'` for status, `DEFAULT 1` for tier and `DEFAULT CURRENT_TIMESTAMP` for created_at ("set by the system"). Three foreign keys from the ERD: customer_id → customers, assigned_to → users(user_id), and related_ticket_id → tickets(ticket_id) – a table linking to itself (the "related to" loop). Lengths given by Claude; I wrote the foreign keys (B126).
- **Step 3 – ticket_updates, kb_articles and jobs (14/12/2026):** the last three ERD tables. **Claude wrote the five foreign key lines at my request** (ticket_updates → tickets and users; kb_articles.author_id → users; jobs → tickets and jobs.engineer_id → users). All 9 links in the ERD are now foreign keys.
- **Columns added that aren't in the data dictionary** (the screens already built need them): `ticket_updates.created_at` (show updates in time order), `kb_articles.category` (shown on the Knowledge base page), `jobs.task`, `jobs.bring` (shown on the job brief) and `jobs.minutes_spent` (saved by the job sheet). `jobs.work_done`, `minutes_spent` and `signature_file` allow empty values because they're only filled in when the job is completed.
- **Step 4 – sample data (14/12/2026):** new file database/seed.sql with `INSERT INTO … VALUES` rows: 3 customers, the 6 test users (same test hash as app.py – a hash, not a password), 4 tickets, 3 knowledge base articles and 3 jobs, all linked by ID. **Written by Claude (AI) at my request.** The data copies the sample lists in app.py with these changes to match the design: ticket refs use NET-00000 (NH-1001 → NET-00001 etc.); statuses use the design's list (Open → New, Escalated → Scheduled because NET-00004 has a booked job); staff got made-up names; customer emails use the reserved `.example` domain so nothing can reach a real company. Jobs have no ref column in the ERD, so JB-201… will become job IDs 1–3. A hash is 162 characters – confirms VARCHAR(60) would have been too short.
- **Design changes:** `password_hash` is VARCHAR(255), not the design's VARCHAR(60), because Werkzeug's scrypt hashes are about 160 characters (the design assumed bcrypt). The prototype keeps an extra `admin` role that isn't in the design's role list.

**Why:** Week 3 of the plan – MySQL database from the ERD; assessment criterion 6.3 (connecting code to data sources).

**Sources**
- My Task 1 Design Document (ERD and data dictionary).
- MariaDB/MySQL documentation (`CREATE TABLE`, `FOREIGN KEY`).
- Claude (AI tutor) gave the step plan, wrote the customers table as a worked example and the users table with blanks; I filled in most of the users table, and **Claude filled in the role length and the foreign key line at my request**. Comments left out for now – to be added at the end. Claude checked the SQL by running it in a throwaway copy of the database.

**Tests:** T158–T164 · **Bugs:** B126

---

### C29 – Flask connected to MySQL
**Date:** 14/12/2026 · **Version:** Pre-Alpha V0.29 · **Commit:** 402ae54, 4a1a9c7, ec6b813, 67c6978
**Files:** app.py, requirements.txt

**What changed (part 1: log in from the database)**
- Installed **PyMySQL** (MIT licence), the library Python uses to talk to MySQL/MariaDB.
- `get_db()` opens a connection to the `servicehub` database on localhost (XAMPP default user root, no password) with `DictCursor`, so each row comes back as a dictionary like the old sample lists.
- `login()` now looks the user up with `SELECT * FROM users WHERE email = %s` – a **parameterised query**: the email is sent separately from the SQL, so typed SQL can't run (protects against SQL injection, a High security NFR). `fetchone()` gives the row or `None`. The password is checked against the `password_hash` column. First attempt: T165, B127–B129; fixed and tested T166–T168. **Part 1 finished 14/12/2026.**
- **Part 2 (14/12/2026): My tickets lists the customer's own tickets.** `my_tickets()` runs `SELECT ticket_ref, title, status FROM tickets WHERE customer_id = %s ORDER BY created_at DESC` with the customer_id from the session – `WHERE` makes sure a customer only ever sees their own company's tickets (privacy / UK GDPR). my_tickets.html: "Log a new request" at the top, then a Ref / Problem / Status table, with `{% if tickets %} … {% else %}` for a friendly message when there are none. First attempt: T188, B137–B138; fixed T191–T192. **Part 2 finished 14/12/2026.**
- **Part 3 (14/12/2026): the job sheet saves.** `UPDATE jobs SET work_done = %s, minutes_spent = %s, completed = TRUE WHERE job_id = %s` then `db.commit()`. `int(minutes)` turns the typed text into a number for the SMALLINT column (safe because `.isdigit()` already checked it). The WHERE makes sure only this one job changes. Completed jobs drop off My jobs because that query only shows `completed = FALSE`. First attempt: T193, B139; fixed T194–T196. **Part 3 finished 14/12/2026.**
- **Part 2 (14/12/2026):** deleted the old `USERS` dictionary and `TEST_HASH` from app.py – nothing used them any more, and the test hash no longer needs to be in the code. App still starts (T169).
- **Part 3 (14/12/2026): Ticket queue from the database.** `queue()` runs a `SELECT … FROM tickets t JOIN customers c ON t.customer_id = c.customer_id ORDER BY t.sla_due_at`: the JOIN brings in the company name from the customers table, `AS ref` / `AS customer` keep the names the template already uses (queue.html unchanged), and ORDER BY puts the most urgent deadline first as the design says. No `%s` needed – nothing the user types goes into this query. First attempt: T170, B130; fixed T171.
- **Part 4 (14/12/2026): Knowledge base from the database.** Deleted the old `TICKETS` list. `knowledge_base()` runs `SELECT title, category, steps AS summary FROM kb_articles WHERE approved = TRUE AND title LIKE %s ORDER BY title` with `("%" + search + "%",)`: LIKE with `%` on both sides means "contains", ignores capitals, and an empty search matches everything; the `%` signs go in the value, not glued into the SQL, so the search box can't inject SQL. `approved = TRUE` follows the data dictionary ("must be True to be shown"). First attempt: T172, B131; fixed T173.
- **Part 5 (14/12/2026): My jobs from the database.** Deleted `ARTICLES` and `JOBS`. `jobs()` uses two JOINs (jobs → tickets → customers) to get the company and site address, `WHERE j.completed = FALSE` hides finished jobs, `ORDER BY j.start_time`. The ERD has no job ref, so jobs are shown and linked by `job_id` ("Job 1", `/jobs/1`); the time is shown with `strftime('%H:%M')`. T174 failed only because the job brief route still expects the old ref (finished in Part 6).
- **Part 6 (14/12/2026): job brief from the database.** Route is now `/jobs/<int:job_id>` (`int:` means only whole numbers match, so `/jobs/abc` is a 404). The `for job in JOBS` loop is replaced by one query (`WHERE j.job_id = %s`, `fetchone()`), then `if job is None: abort(404)`. The flash message uses `str(job["job_id"])` because `+` can't join text and a number. job_brief.html shows `job.job_id`, the time with `strftime`, and the form posts to `job_id=job.job_id` (I changed these). **Claude re-indented the job brief code and filled the two blanks (`job_id`, `fetchone`) at my request** – the copied block had ended up inside the old loop with mixed indentation. All sample lists are now gone from app.py – every page reads the database. **Reading from the database finished 14/12/2026.** The job sheet still only shows a message; saving it is next (UPDATE).

**Why:** Week 3 – replace sample data with queries; criterion 6.3 connecting code to data sources; NFR parameterised queries.

**Sources**
- PyMySQL documentation (`connect`, cursors, `execute` with parameters); OWASP SQL Injection Prevention Cheat Sheet (parameterised queries).
- Claude (AI tutor) gave the step plan and the `get_db()` / query code with blanks; I typed it in. Claude ran the tests.

**Tests:** T165–T179 · **Bugs:** B127–B131

---

### C30 – Forms save to the database
**Date:** 14/12/2026 · **Version:** Pre-Alpha V0.30 · **Commit:** 36166a6, 0f1dc43, 382aa0c
**Files:** app.py

**What changed (part 1: Log a new request creates a ticket)**
- Log in also stores `user_id` and `customer_id` in the session, so the app knows which company a customer belongs to.
- `new_request()` works out the next reference (`COALESCE(MAX(ticket_id), 0) + 1`, padded with `zfill(5)` → NET-00005), then `INSERT INTO tickets (...) VALUES (%s, ...)` with the customer, title and description; status and created_at come from the table DEFAULTs. `db.commit()` makes the change permanent. The confirmation shows the ticket number, as in the design's "Logging a new request" flowchart. Category and priority are fixed at Other / Medium until the form gets the design's question buttons. First attempt: T180, B132–B135; fixed and tested T181–T187 on a throwaway copy of the database (real database untouched). **Part 1 finished 14/12/2026.**

**Why:** FR03 – log a support request with a ticket reference; Week 4 – connect forms to the database.

**Sources**
- PyMySQL documentation (`commit`); MariaDB documentation (`INSERT`, `MAX`, `COALESCE`).
- Claude (AI tutor) gave the step plan and code with blanks; I typed it in. Claude ran the tests on a throwaway copy of the database.

**Tests:** T180–T196 · **Bugs:** B132–B139

---

### C31 – Scheduler
**Date:** 14/12/2026 · **Version:** Pre-Alpha V0.31 · **Commit:** 5774c81, 3a52dca
**Files:** app.py, templates/staff/scheduler.html (new), templates/base.html

**What changed (step 1: list of bookings)**
- New route `/scheduler` with a query that JOINs jobs → users (engineer's name) → tickets → customers, shows jobs that aren't completed, sorted by engineer then start time (`ORDER BY u.full_name, j.start_time`), as in the design's one-row-per-engineer layout.
- Template shows Engineer, Date (`strftime('%d/%m/%Y')`, British format), Time (start–end), Ticket and Customer.
- "Scheduler" nav link for staff (hidden from admin). First attempt: T197, B140–B143; fixed T200–T201. **Step 1 finished 14/12/2026.**
- **Step 2a (14/12/2026): "Book an engineer" form.** The route accepts GET and POST. Two more queries fill the dropdowns from the database: open tickets (`status NOT IN ('Resolved', 'Closed')`) and engineers (`role IN ('tier2', 'tier3')` – the data dictionary says engineers are Tier 2 or 3). The form uses `<select>`/`<option>` (value = the ID sent, text = what the user sees) and `type="date"` / `type="time"` pickers (the design's "calendar picker"). First attempt: T202, B144–B145; fixed T204. **Step 2a finished 14/12/2026.**
- **Step 2b (14/12/2026): saving a booking with the clash check** (design flowchart "Booking an engineer"). Checks date/start/end are filled in and end is after start, then counts the engineer's unfinished jobs that overlap: `start_time < new end AND end_time > new start` (two bookings overlap when each starts before the other ends; back-to-back bookings don't clash). If none, `INSERT INTO jobs` (task copied from the ticket's title) and `UPDATE tickets SET status = 'Scheduled'`, then `commit`, flash and redirect. I wrote the form handling and the error message in the template; **Claude filled the two overlap values (`end_time, start_time`) and added `error=error` to render_template at my request.** Not built yet from the flowchart: "engineer has the right skill" and "show the next free slot" (no skills or annual leave data in the ERD yet). **C31 finished 14/12/2026.**

**Why:** FR09 – schedule on-site jobs; FR02 – staff only.

**Sources**
- Claude (AI tutor) gave the step plan and code with blanks; I typed it in. **Claude added the role checks to `scheduler()` and fixed the users JOIN at my request.** Claude ran the tests.

**Tests:** T197–T208 · **Bugs:** B140–B146

---

### C32 – Performance dashboard
**Date:** 14/12/2026 · **Version:** Pre-Alpha V0.32 · **Commit:** 0808247
**Files:** app.py, templates/dashboard.html, static/css/style.css

**What changed (step 1: key numbers)**
- `dashboard()` works out three numbers in one query: `COUNT(*)` for tickets logged, and `SUM(condition)` for open tickets and high-priority open tickets (in MySQL a true condition counts as 1, false as 0).
- dashboard.html shows them in three white boxes (reusing the `<article>` style); new `.stats` (flex, wraps on small screens) and `.stat` (large number) styles.
- **Design change:** the design's "First response" and "SLA met" need ticket updates and resolved tickets, which the database doesn't have yet, so the prototype shows Tickets logged, Open tickets and High priority open for now. First attempt: T209, B147–B148; fixed by Claude at my request, T210. **Step 1 finished 14/12/2026.**
- **Step 2 (14/12/2026): "Tickets by type" bar chart.** Downloaded **Chart.js 4.4.1** (MIT licence) into static/js/chart.umd.min.js – self-hosted like the font, so no user data goes to a third-party server. A second query `SELECT category, COUNT(*) AS total FROM tickets GROUP BY category ORDER BY total DESC` counts tickets per type; list comprehensions make a list of labels and a list of numbers; the template passes them to JavaScript with Jinja's `tojson` filter. The `<canvas>` has `role="img"` and an `aria-label` for screen readers; bars use the primary green. I typed the query, route and chart code; **Claude filled the `GROUP BY category` blank and moved the chart below the three boxes at my request** (it had been pasted inside the boxes' row). Claude also set the y-axis to whole numbers (`ticks: { precision: 0 }`, `beginAtZero`) – it counted in 0.1s, which makes no sense for tickets – and added a gap above the chart. **C32 finished 14/12/2026.**

**Why:** FR13 – performance dashboard for the manager.

**Sources**
- **Chart.js 4.4.1** – https://www.chartjs.org – MIT licence; downloaded from jsDelivr (https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js) and stored in static/js. Used unchanged.
- MariaDB documentation (`COUNT`, `SUM`, `GROUP BY`); Jinja documentation (`tojson`). Claude (AI tutor) gave the step plan and code with blanks; I typed it in. Claude ran the tests.

**Tests:** T209–T212 · **Bugs:** B147–B148

---

### C33 – Staff sidebar menu
**Date:** 14/12/2026 · **Version:** Pre-Alpha V0.33 · **Commit:** 4f003ad
**Files:** templates/base.html, templates/dashboard.html, static/css/style.css

**What changed**
- Design layout: customers keep the top menu; **staff get a dark green menu down the left** (`--dark-green: #143D33`). The top bar now has just Home, Settings and Log out (plus My tickets for customers). The staff tools (Ticket queue, Knowledge base, Scheduler, My jobs, Dashboard) are in an `<aside class="sidebar">`, shown only when `session.role` is set and isn't "customer", with the same role rules as before.
- Two `<nav>` elements with different `aria-label`s ("Main menu", "Staff menu") so screen reader users can tell them apart.
- `.layout` (flex) puts the sidebar and `<main>` side by side; a `@media (max-width: 700px)` rule turns the sidebar into a strip across the top on phones.
- dashboard.html: the chart data now goes on the `<canvas>` as `data-labels` / `data-values` attributes and JavaScript reads them with `JSON.parse(chartCanvas.dataset.labels)`. Same result, but no Jinja `{{ }}` inside the `<script>`, which VS Code was underlining as JavaScript errors. Indentation tidied in base.html and dashboard.html.
- Sidebar CSS and the base.html block given by Claude for me to paste; **Claude moved the chart data to attributes and fixed the indentation at my request.**

**Why:** design layout (customers top menu, staff side menu); the staff top bar had become too crowded (8 links squashed onto two lines – see T210 screenshot).

**Sources**
- MDN Web Docs (`<aside>`, `aria-label` on `<nav>`, `@media`, `data-*` attributes and `dataset`). Claude (AI tutor).

**Tests:** T213–T215 · **Bugs:** B149

---

### C34 – Phone layout: tables become cards
**Date:** 14/12/2026 · **Version:** Pre-Alpha V0.34 · **Commit:** a0543c0
**Files:** static/css/style.css, templates/staff/queue.html, templates/staff/jobs.html, templates/staff/scheduler.html, templates/customer/my_tickets.html

**What changed**
- Design: "each ticket becomes a card, so nothing scrolls sideways". Inside the `@media (max-width: 700px)` rule, table parts become blocks, each row is a white card, the heading row is hidden **visually only** (screen readers still read it), and `td::before { content: attr(data-label) }` shows each column's name as a small label in the card.
- Every `<td>` has a `data-label` matching its column heading. I did the Ticket queue; **Claude did My jobs, Scheduler and My tickets at my request.**
- Claude also added `box-sizing: border-box` (cells were 19px wider than the screen because padding was added on top of 100% width), a see-through table background so the cards separate, and let the header and menus wrap on phones.

**Why:** design layout for phones (customers may use phones; NFR responsive).

**Sources**
- MDN Web Docs (`::before`, `content: attr()`, `data-*`, `box-sizing`, `@media`). Claude (AI tutor).

**Tests:** T216–T219 · **Bugs:** B150–B151

---

### C35 – Priority questions and SLA deadline
**Date:** 14/12/2026 · **Version:** Pre-Alpha V0.35 · **Commit:** e1b4fd6
**Files:** app.py, templates/customer/new_request.html, static/css/style.css

**What changed**
- The design's two questions on Log a new request: "What is the problem about?" (Printer, Email, Network, Accounts, Other → `category`) and "Can you still work?" (Yes, Slowly, No). Radio buttons grouped in a `<fieldset>` with a `<legend>`, so screen readers read the question before the choices; a Jinja `for` loop writes the options; the customer's choice stays ticked if the form comes back with an error.
- Rules kept in two dictionaries at the top of app.py, so they're easy to change: `PRIORITY_FROM_ANSWER` (No → High, Slowly → Medium, Yes → Low) and `SLA_HOURS` (High 4, Medium 8, Low 24 hours). The deadline is `datetime.now() + timedelta(hours=...)`, saved in `sla_due_at` – "calculated when the ticket is saved" as in the data dictionary. This fixes B136 (new tickets no longer jump to the top of the queue).
- Server checks that both answers are from the allowed lists, so a made-up value sent by editing the page is rejected.
- **Design change:** the support plan (Essential / Business / Business Plus) doesn't change the deadline yet; the hours are by priority only.
- I added the imports, dictionaries, new variables and checks and the two question blocks; **Claude finished the priority/deadline lines, the INSERT and render_template at my request, moved the questions inside the `<form>` (they were above it, so they wouldn't have been sent), fixed `errors.can_work-error` and added the fieldset/choice styles.**

**Why:** FR03 as designed (flowchart "Logging a new request": work out priority, work out SLA due time, save); fixes B136.

**Sources**
- Python documentation (`datetime`, `timedelta`); MDN Web Docs (`<fieldset>`, `<legend>`, radio inputs). Claude (AI tutor).

**Tests:** T220–T224 · **Bugs:** B152

---

### C36 – Account lock-out
**Date:** 15/12/2026 · **Version:** Pre-Alpha V0.36 · **Commit:** "Account lock-out after 5 wrong passwords" (52157a3)
**Files:** app.py, database/schema.sql

**What changed (step 1: refuse log in while an account is locked)**
- New column `users.locked_until` (DATETIME, empty = not locked), added to the existing database with `ALTER TABLE`.
- `login()` now checks in this order: unknown email, then locked, then wrong password, then log in. The lock check comes before the password check, so even the right password is refused while locked.
- **Step 1 finished 15/12/2026 (T226).** First attempt compared the lock time with the number 2000 (T225, B153).
- **Step 2 finished 15/12/2026 (T227):** the limits have names at the top of app.py (`MAX_FAILED_LOGINS = 5`, `LOCK_MINUTES = 15`). New helper `save_login_attempt()` updates one user's count and lock time. A wrong password adds 1 to `failed_logins`; the 5th sets `locked_until` to now + 15 minutes and puts the count back to 0, so there are 5 fresh tries after the lock.
- **Step 3 finished 15/12/2026 (T229):** a correct log in calls `save_login_attempt(user["user_id"], 0, None)`, so old typos are forgotten. First attempt left this line out (T228, B155). **C36 finished 15/12/2026.**
- Known limit: the locked message only appears for emails that have an account, so it does show that the account exists. Accepted, because a real user needs to know why they can't log in.

**Why:** FR01 (High) – acceptance point: 5 wrong passwords lock the account for 15 minutes. Slows down password guessing.

**Sources**
- Claude (AI tutor) gave the ALTER TABLE statement and the `if`/`elif` block with two blanks (step 1), and **wrote the `save_login_attempt()` helper and the counting block with two blanks** (step 2). I added the column, put the code in place and filled in the blanks and the two limits. Claude ran the tests.

**Tests:** T225–T230 · **Bugs:** B153–B155

---

### C37 – Logo and skip link
**Date:** 15/12/2026 · **Version:** Pre-Alpha V0.37 · **Commit:** "Logo and skip link" (c62ec6b)
**Files:** templates/base.html, static/css/style.css

**What changed**
- Logo: a white "N" on a dark green rounded square (`.logo`) next to the site name (`.brand`) on every page. `aria-hidden="true"` because the N is decoration. Dark green instead of the design's main green, which wouldn't show against the green header.
- Skip link: "Skip to main content" is the first thing Tab reaches. It's hidden above the screen until it has keyboard focus, and it jumps to `<main id="main">`. First attempt: T231, B156–B157. **C37 finished 15/12/2026 (T232).**

**Why:** design (logo placeholder); WCAG 2.2 AA 2.4.1 Bypass Blocks – keyboard users don't have to tab through the whole menu on every page.

**Sources**
- Claude (AI tutor) gave the HTML and CSS with three blanks and explained each part. I put them in place and filled in the blanks. Claude ran the tests.

**Tests:** T231–T232 · **Bugs:** B156–B158

---

### C38 – Ticket details page
**Date:** 15/12/2026 · **Version:** Pre-Alpha V0.38 · **Commit:** step 1 "Ticket details page" (8c4c1b6); steps 2 to 4 "Change status, assign and escalate tickets" (49ecb85); step 5 "Ticket history" (c58feb1)
**Files:** app.py, templates/staff/queue.html, templates/staff/ticket.html (new), templates/staff/escalate.html (new), static/css/style.css

**What changed (step 1: open a ticket) – finished 15/12/2026 (T235–T236)**
- New route `/tickets/<int:ticket_id>` (function `ticket_details`) for tier1–3 and the manager; 404 if the ticket doesn't exist. `LEFT JOIN users` gets the name of the person assigned and still finds tickets that have nobody assigned.
- New template `staff/ticket.html`: the title and description, then customer, phone, category, priority, status, tier, assigned to and deadline in a `<dl>`.
- Refs in the ticket queue are links to the ticket; the SELECT in `queue()` now fetches `t.ticket_id` as well, so the links have an address (B159).
- A ticket with no deadline shows "Not set" instead of crashing (B160).

**What changed (step 2: change the status) – finished 15/12/2026 (T238–T239)**
- `TICKET_STATUSES` list at the top of app.py, used by both the dropdown and the server check.
- `ticket_details` accepts POST: checks the status is in the list, updates `status` and `resolved_at` (set when Resolved or Closed, kept if already set, cleared if reopened), then shows a message and reloads the ticket.
- ticket.html has a "Change the status" form with a dropdown that starts on the current status.

**What changed (step 3: assign to me) – finished 15/12/2026 (T240–T241)**
- New route `/tickets/<int:ticket_id>/assign` (function `assign_ticket`), POST only, so typing the address can't change a ticket. Saves the logged-in person's `user_id` in `assigned_to`.
- "Assign to me" button in ticket.html, hidden when the ticket is already yours. `ticket_details` now fetches `t.assigned_to` for this.
- style.css: `select` added to the `input, textarea` rule, so dropdowns match the other boxes (B163).

**What changed (step 4: escalate) – finished 15/12/2026 (T243–T244)**
- New page `/tickets/<int:ticket_id>/escalate` (function `escalate_ticket`, template `staff/escalate.html`) with a reason box, 10 to 500 characters. 404 for a tier 3 ticket, as there is no tier above it.
- Saving moves the ticket up one tier, clears `assigned_to` so the next tier can pick it up, and saves the reason in `ticket_updates` as a staff-only note. Both are saved with one `commit()`.
- "Escalate to tier …" link on tier 1 and 2 tickets.

**What changed (step 5: history) – finished 15/12/2026 (T246–T247). C38 is finished.**
- `ticket_details` also fetches the ticket's rows from `ticket_updates`, newest first, with the name of the person who made each change. ticket.html lists them under "History", or says "No changes yet."
- Changing the status and assigning a ticket now add a row to `ticket_updates`, like escalating does. Status changes aren't marked as staff-only, so customers could be shown them later.
- style.css: `.history` rules (no bullets, a line between entries, long words wrap).

**Why:** FR04, FR05 and FR06 (all High) – staff need to open a ticket before they can assign, update or escalate it.

**Sources**
- Claude (AI tutor) wrote the route with two blanks, the queue link and the first half of the template. I filled in the blanks, put the code in place and wrote the phone, category, status and tier rows. For B159 and B160 Claude gave the corrected lines and I put them in. Claude ran the tests.
- Step 2: Claude wrote the POST code, the status list and the form with four blanks, and tried the code on a separate copy first. I put it in place and filled in the blanks (two needed correcting: B161, B162). Claude ran the tests.
- Step 3: Claude wrote the route with two blanks, the button with one blank and the CSS line, and tried them on a separate copy first. I put them in place and filled in all three blanks correctly. Claude ran the tests.
- Step 4: Claude wrote the route, the escalate page and the link with five blanks, and tried them on a separate copy first. I put them in place and filled in the blanks (four needed correcting: B164–B167). Claude ran the tests.
- Step 5: Claude wrote the SELECT, the two INSERTs, the history list and the CSS with five blanks, and tried them on a separate copy first. I put them in place and filled in the blanks (one needed correcting: B168). Claude ran the tests.

**Tests:** T233–T247 · **Bugs:** B159–B168

---

### C39 – Guided diagnosis
**Date:** 17/12/2026 · **Version:** Pre-Alpha V0.39 · **Commit:** step 1 "Guided diagnosis steps and new request fix" (11eff99); step 2 "Guided diagnosis yes and no" (6885fe5); step 3 "Link tickets to guides" (a93d92e)
**Files:** app.py, database/seed.sql, templates/staff/knowledge_base.html, templates/staff/guide.html (new), templates/staff/ticket.html, static/css/style.css

**What changed (step 1: show one step at a time) – finished 17/12/2026 (T249–T250)**
- Knowledge base articles now have four steps each, one per line, in seed.sql.
- New page `/knowledge-base/<int:article_id>/guide` (function `guide`) for tier1–3 and the manager. It splits the article into steps and shows the one in the address (`?step=2`). 404 for a missing or unapproved article, or a step that doesn't exist.
- "Start the guide" link on every article.
- Also removes two lines left over from C36 that crashed new requests (B169).

**What changed (step 2: Yes / No) – finished 17/12/2026 (T252)**
- "Did this fix it?" with two buttons on every step. No goes to the next step; after the last step it shows "None of the steps worked" and tells staff to escalate. Yes shows "Problem fixed". The answer is passed in the address (`?result=`).
- style.css: `.button-link` makes a link look like a button, with the same focus outline; `.answers` puts the two side by side.

**What changed (step 3: guides on the ticket page) – finished 17/12/2026 (T254–T255). C39 is finished.**
- The ticket page lists approved articles with the same category as the ticket, under "Guides that might help". The section is hidden when there aren't any.
- The printer article's category changed from `Printers` to `Printer` in seed.sql and in my own database, so it matches the ticket category.

**Why:** FR08 (High) – the design asks for a guided knowledge base that takes staff through a fix with Yes / No questions.

**Sources**
- Claude (AI tutor) wrote the route, the page, the link and the article steps, with blanks for me to fill in, and tried them on a separate copy first. I put them in place, filled in all four blanks correctly, removed the two leftover lines and ran the SQL on my own database. Claude ran the tests.
- Step 2: Claude wrote the two app.py lines, the Yes / No block and the CSS with three blanks, and tried them on a separate copy first. I put them in place and filled in the blanks (one needed correcting: B170). Claude ran the tests.
- Step 3: Claude wrote the SELECT, the list and the SQL update with three blanks, and tried them on a separate copy first. I put them in place and filled in all three blanks correctly (one line had the wrong indentation: B171). Claude ran the tests.

**Tests:** T248–T255 · **Bugs:** B169–B171

---

### C40 – CSRF protection
**Date:** 17/12/2026 · **Version:** Pre-Alpha V0.40 · **Commit:** "CSRF protection" (44bb9bf)
**Files:** app.py, requirements.txt, templates/400.html (new), templates/login.html, templates/customer/new_request.html, templates/staff/ticket.html, templates/staff/escalate.html, templates/staff/job_brief.html, templates/staff/scheduler.html

**What changed**
- Flask-WTF's `CSRFProtect(app)` checks every form that saves something. Each of the 7 forms sends a hidden token that other websites can't see.
- A form with a missing or wrong token is refused, nothing is saved, and the new 400.html page explains what to do.
- `WTF_CSRF_TIME_LIMIT = None`: the token lasts as long as the log in, so nobody loses a long form after an hour.

**Why:** the design's non-functional requirements (High) ask for CSRF protection. Without it, another website could make a logged-in person's browser change a ticket.

**Sources**
- Flask-WTF 1.3.0 and WTForms 3.3.2 (https://flask-wtf.readthedocs.io, BSD licence): used as a library, not copied.
- Claude (AI tutor) wrote the app.py lines, the 400 page and the hidden field with three blanks, and tried them on a separate copy first. I put them in place, filled in all three blanks correctly and added the field to all 7 forms. Claude ran the tests.

**Finished 17/12/2026 (T259).**

**Tests:** T256–T259 · **Bugs:** B172

---

### C41 – Secret key out of the code, and spaces in passwords
**Date:** 17/12/2026 · **Version:** Pre-Alpha V0.41 · **Commit:** "Secret key in env file" (efcfa1d)
**Files:** app.py, requirements.txt, static/js/validation.js, .env (not on GitHub), .env.example (new)

**What changed**
- The secret key is read from a `.env` file, which git ignores, instead of being written in app.py. A new random key was made, because the old one can still be seen in old commits.
- `.env.example` shows what `.env` needs, without the real key.
- Log in no longer cuts spaces off the password, in app.py or in validation.js. The email is still trimmed.

**Why:** anyone with the secret key could make a fake log in cookie. A space can be part of a real password, so trimming it would lock that person out.

**Sources**
- python-dotenv 1.2.4 (https://pypi.org/project/python-dotenv/, BSD licence): used as a library, not copied.
- Claude (AI tutor) wrote the new lines with two blanks, and tried them on a separate copy first. I made the key and the files, put the code in place and filled in the blanks (one needed correcting: B173). Claude ran the tests and never displayed the key.

**Finished 17/12/2026 (T261–T262).**

**Tests:** T260–T262 · **Bugs:** B173–B174

---

### C42 – Security log
**Date:** 17/12/2026 · **Version:** Pre-Alpha V0.42 · **Commit:** "Security log, error page and small fixes" (85e6b2e)
**Files:** app.py, database/schema.sql, templates/base.html, templates/staff/access_log.html (new)

**What changed**
- New table `access_log` (log_id, user_id, path, created_at), in schema.sql and in my own database. It isn't in the Task 1 design's six tables; it was added so refused pages can be recorded.
- The 403 page now saves who was refused, which page they asked for and when.
- New page `/access-log` ("Security log" in the staff menu) for the manager and admin: the newest 100 records.

**Why:** the design says a user who opens a page without the right role gets a 403 page and it's recorded (FR02, FR17).

**Sources**
- Claude (AI tutor) wrote the table, the INSERT, the route, the page and the menu link with four blanks, and tried them on a separate copy first. I put them in place, created the table in my own database and filled in the blanks (one needed correcting: B175). Claude ran the tests.

**Finished 17/12/2026 (T264–T265).**

**Tests:** T263–T265 · **Bugs:** B175

---

### C43 – Error page and small fixes
**Date:** 17/12/2026 · **Version:** Pre-Alpha V0.43 · **Commit:** "Security log, error page and small fixes" (85e6b2e)
**Files:** app.py, templates/500.html (new), static/css/style.css, .env.example, .env (not on GitHub)

**What changed**
- If a page crashes, or the database is down, people see "Something went wrong" with the phone number from the design, not an error report.
- Debug mode is off unless `.env` has `FLASK_DEBUG=1`, so the finished site can't show its code.
- The booking message shows the date as 11/01/2027 (B146).
- On phones the knowledge base Search button moves under the box (B158).

**Why:** the design asks for this message when the server or database is down. Debug mode isn't safe on a live site.

**Sources**
- Claude (AI tutor) wrote the changes with three blanks, and tried them on a separate copy first. I put them in place and filled in all three blanks correctly. Claude ran the tests.

**Finished 17/12/2026.**

**Tests:** T266–T268 · **Bugs:** B146, B158 and B176

---

### C44 – Red borders on fields with errors
**Date:** 17/12/2026 · **Version:** Pre-Alpha V0.44 · **Commit:** "Red borders on errors" (4dd2d08)
**Files:** static/js/validation.js, static/css/style.css

**What changed**
- New JavaScript function `markErrors()`: any field whose error message has text in it gets `aria-invalid="true"`. It runs when a page opens and when the log in and new request forms are checked.
- style.css gives those fields a red border. Screen readers also say that the field is wrong.

**Why:** the design asks for a red border as well as the message, and `aria-invalid` helps people who can't see the border (WCAG 2.2, 3.3.1 and 4.1.2).

**Sources**
- Claude (AI tutor) wrote the function, the two calls and the CSS with three blanks, and tried them on a separate copy first. I put them in place and filled in the blanks (one was left empty in two places: B177). Claude ran the tests.

**Finished 17/12/2026 (T270).**

**Tests:** T269–T270 · **Bugs:** B177

---

### C45 – Automated tests with pytest
**Date:** 17/12/2026 · **Version:** Pre-Alpha V0.45 · **Commit:** 6151ba6, 501ed6b, 4e86cc5 and 670ec6d (conftest.py fix)
**Files:** requirements.txt, pytest.ini, tests/conftest.py, tests/test_login.py, tests/test_tickets.py, tests/test_pages.py

**What changed (Step 1)**
- `pytest` added to requirements.txt and installed in the venv.
- `pytest.ini` tells pytest where the app and the tests are.
- `tests/conftest.py` builds a separate `servicehub_test` database from schema.sql and seed.sql for each test, gives every account a made-up password, and deletes the database afterwards. It also has a pretend browser (`client`) and a `login` helper. The real database is never used.
- `tests/test_login.py` has 4 tests: right password, wrong password, lock-out after 5 wrong tries, and a customer refused from the queue.

**Why:** one command now tests the app in a couple of seconds, so I can check nothing broke after every change. This is Week 7 of the plan.

**Sources**
- pytest (MIT licence), https://docs.pytest.org
- Claude (AI tutor) wrote conftest.py and pytest.ini in full, and test_login.py with 4 blanks, and tried them on a separate copy first (4 passed; with the lock-out and role check broken on purpose, 2 failed as they should). I made the files and filled in the blanks. Claude ran the tests.
- One of Claude's hints pointed to the wrong line of app.py (B180).
- When I asked, Claude made the fixes for B179–B181 in test_login.py and renamed the `Tests` folder to `tests`.

**Step 1 finished 17/12/2026 (T272).**

**What changed (Step 2)**
- `tests/test_tickets.py` has 8 tests: a status change is saved with its history message; a made-up status is refused; a resolved ticket gets a resolved time; "Assign to me" saves the right person; escalating moves a ticket up a tier and unassigns it; a short reason is refused; a tier 3 ticket can't be escalated (404); a customer can't change a ticket (403).
- Two helper functions read a ticket and its history straight from the test database, so the tests check what was actually saved, not just the page.

**Sources (Step 2)**
- Claude (AI tutor) wrote test_tickets.py with 5 blanks and tried it on a separate copy first (12 passed; with three things in app.py broken on purpose, 3 failed as they should). I made the file. When I asked, Claude filled in the 5 blanks. Claude ran the tests.

**Step 2 finished 17/12/2026 (T273).**

**What changed (Step 3)**
- `tests/test_pages.py` has 8 tests, two for each remaining feature: a new request is saved for the right customer with the right priority, and a short description is refused; the guide shows step 1 of 4, and a step that doesn't exist gives 404; booking an engineer saves the job and marks the ticket Scheduled, and a clashing booking is refused; a refused page is saved in the security log, and the manager can see it.

**Sources (Step 3)**
- Claude (AI tutor) wrote test_pages.py with 5 blanks and tried it on a separate copy first (20 passed; with four things in app.py broken on purpose, 5 failed as they should). When I asked, Claude made the file with the blanks filled in and ran the tests.

**Finished 17/12/2026 (T274).** 20 automated tests in all.

**Later fix (B185, 17/12/2026):** conftest.py no longer replaces the app's `get_db()`. It now wraps `pymysql.connect` so that the real `get_db()` (and `close_db()`) run in every test and only the database name is changed to `servicehub_test`. Written by Claude when I said yes (T277).

**Tests:** T271–T274, T277 · **Bugs:** B178–B181, B185

---

### C46 – Close database connections after a crash
**Date:** 17/12/2026 · **Version:** Pre-Alpha V0.46 · **Commit:** "Close database connections after a crash" (2568190), with the B183 and B184 fixes in 670ec6d
**Files:** app.py

**What changed**
- `get_db()` now keeps a list of every connection it opens in Flask's `g` (a box for storing things during one request).
- New function `close_db()` with `@app.teardown_request`. Flask runs it at the end of every request, even one that crashed, and it closes any connection that is still open.
- `g` added to the Flask import on line 1.

**Why:** if a page crashed between `get_db()` and `db.close()`, the connection stayed open and could keep rows locked until the app was restarted. One teardown function fixes this for every page, without a `try … finally` in each route.

**Sources**
- Flask documentation: "Application Context" (`g`) and "Teardown callbacks" (`teardown_request`), https://flask.palletsprojects.com
- Claude (AI tutor) wrote the change with 4 blanks and tried it on copies of the app first: before the fix, a crash left the connection open; after it, the connection was closed and all tests passed. I made the change and filled in the blanks (two were wrong at first: B183, B184). Claude ran the tests.

**Finished 17/12/2026 (T276).** B185 was fixed later (T277). B182 is fixed in C47.

**Tests:** T275–T276 · **Bugs:** B182–B185

---

### C47 – Scheduler checks the ticket and the engineer
**Date:** 18/12/2026 · **Version:** Pre-Alpha V0.47 · **Commit:** "Scheduler checks the ticket and engineer" (28f0c13)
**Files:** app.py, tests/test_pages.py

**What changed**
- Before booking, `scheduler()` looks up the ticket, and looks up the engineer only among tier 2 and tier 3 users. If either is missing it should show "Choose a ticket and an engineer from the lists" and book nothing.
- One new automated test: booking ticket 999 is refused.

**Why:** the dropdown lists only offer real tickets and engineers, but anyone can change a form in their browser, so the server has to check too (B182, B186).

**Sources**
- Claude (AI tutor) wrote the change and the test with 4 blanks and tried them on a copy first (3 checks failed before the fix; 23 passed after it). I put them in place and filled in the blanks (two were wrong at first: B187, B188). Claude checked the code and ran the tests.

**Finished 18/12/2026 (T279).** 21 automated tests in all.

**Tests:** T278–T279 · **Bugs:** B182, B186–B188

---

### C48 – Radio buttons checked in the browser
**Date:** 18/12/2026 · **Version:** Pre-Alpha V0.48 · **Commit:** ce9f6cb
**Files:** static/js/validation.js, templates/customer/new_request.html, static/css/style.css

**What changed**
- The new request form now checks "What is the problem about?" and "Can you still work?" before it is sent, with the same messages as app.py. The cursor jumps to the first problem on the page.
- Both groups have `role="radiogroup"` and `aria-describedby`, so they get a red border and screen readers say the error.

**Why:** the two text boxes were checked in the browser, but the radio buttons were only checked after sending.

**Sources**
- WAI-ARIA 1.2, `radiogroup` role, https://www.w3.org/TR/wai-aria-1.2/#radiogroup
- Claude (AI tutor) wrote and tested all of this change, because I asked it to.

**Finished 18/12/2026 (T280).**

**Tests:** T280 · **Bugs:** B189

---

### C49 – Menu button on phones
**Date:** 18/12/2026 · **Version:** Pre-Alpha V0.49 · **Commit:** ce9f6cb
**Files:** static/js/menu.js (new), templates/base.html, static/css/style.css

**What changed**
- On screens up to 700px wide, the main menu and the staff menu are hidden behind a "Menu" button. Links are listed one under the other and are easier to tap.
- It works with the keyboard: Enter opens it, and Escape closes it and goes back to the button. `aria-expanded` tells screen readers if it is open.
- Without JavaScript the menus always show, as before. Bigger screens haven't changed.

**Why:** the design has a hamburger menu on phones. Before, the menu links filled the top of every page.

**Sources**
- W3C ARIA Authoring Practices, Disclosure pattern, https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/
- Claude (AI tutor) wrote and tested all of this change, because I asked it to.

**Finished 18/12/2026 (T281).**

**Tests:** T281

---

### C50 – Comments in all the code
**Date:** 18/12/2026 · **Version:** Pre-Alpha V0.50 · **Commit:** ce9f6cb
**Files:** app.py, all templates, static/css/style.css, static/js (not Chart.js), database/schema.sql, database/seed.sql, tests/conftest.py

**What changed**
- Comments explain what each part is for and why it is done that way. app.py has a heading for each group of pages.
- The templates use `{# #}` comments, which Flask removes, so visitors can't see them.
- Only comments were added. No code changed.

**Why:** comments are a non-functional requirement, and they make the code easier to look after.

**Sources**
- Claude (AI tutor) wrote these comments, because I asked it to.

**Finished 18/12/2026 (T282).**

**Tests:** T282

---

### C51 – Staff can log a request for a customer
**Date:** 18/12/2026 · **Version:** Pre-Alpha V0.51 · **Commit:** 3b2e3d5
**Files:** app.py, templates/customer/new_request.html, templates/base.html, static/js/validation.js, static/css/style.css, tests/test_pages.py

**What changed**
- Tier 1 to 3 and managers can now open "Log a new request". It has a link in the staff menu.
- Staff choose the customer from a list, and the question says "Can the customer still work?". Customers see the same form as before, without the list.
- After sending, staff go straight to the new ticket, so they can assign or escalate it. The ticket's history shows who logged it.
- The message for the Yes / Slowly / No question is now "Choose Yes, Slowly or No", because the old one ("Tell us if you can still work") was wrong for staff.
- Dropdown lists now get the same green outline as the other boxes when they're reached with the keyboard (B191).
- Three new automated tests.

**Why:** the client's brief says the solution must "enable staff to log and manage IT support requests", and FR03 says it's for staff and customers. Only customers could use the form. Found on 18/12/2026 while checking the finished code against the brief.

**Security:** a customer's company always comes from their log in, never from the form, so a customer can't log a request for another company by changing the form. Customer numbers that staff send are checked against the list.

**Sources**
- Claude (AI tutor) wrote and tested all of this change, because I asked it to.

**Finished 18/12/2026 (T283–T287, T289).**

**Tests:** T283–T287, T289 · **Bugs:** B191

---

### C52 – My jobs shows each engineer's own visits
**Date:** 18/12/2026 · **Version:** Pre-Alpha V0.52 · **Commit:** 3b2e3d5
**Files:** app.py, templates/staff/jobs.html, templates/staff/job_brief.html, templates/base.html, tests/test_pages.py

**What changed**
- Tier 2 engineers can open My jobs, the job briefs and the job sheet. Before, they could be booked for a visit but couldn't see it.
- Engineers only see their own visits. Managers see everyone's, with the engineer's name, and the page is called "All jobs" for them.
- An engineer who types the address of someone else's job gets "Access denied", and it's recorded in the security log.
- The list and the brief show the date and the end time as well as the start time. A message shows if there are no visits.
- The brief links to the ticket, which has the full problem, the customer's phone number and the history.
- "Bring these" says "Nothing listed" when nothing was filled in (B190).
- Three new automated tests.

**Why:** the client's brief asks for "customised work schedules and job briefs for Tier 2 and Tier 3 support staff" (FR10). The page showed every engineer's visits and left tier 2 out. Found in the same check as C51.

**Sources**
- Claude (AI tutor) wrote and tested all of this change, because I asked it to.

**Finished 18/12/2026 (T283, T285, T286, T288, T289).**

**Tests:** T283, T285, T286, T288, T289, T292 · **Bugs:** B190, B192

---

### C53 – Tablet layout
**Date:** 18/12/2026 · **Version:** Pre-Alpha V0.53 · **Commit:** 3b2e3d5
**Files:** static/css/style.css

**What changed**
- The cards and the Menu button now start at 1000px wide instead of 700px. Tablets held upright get cards, like the tablet screens in my Task 1 design.
- Cards are never wider than 600px, so each heading stays close to its value.
- If a table is still too wide, it scrolls inside the page instead of moving the whole page. This also lets the dashboard chart shrink when a tablet is turned.
- The knowledge base search box fits a 320px phone with the dyslexia font on.

**Why:** the test in other browsers (T292) showed that All jobs was 36px too wide at 768px. My proposal says the site must work on tablets, because engineers use them. The earlier tests only used phone and computer widths.

**Sources**
- Claude (AI tutor) found the problem, wrote the fix and ran all of these tests, because I asked it to do my tests and the last features.

**Finished 18/12/2026 (T290–T297).** One thing is left for a later version: the ticket queue is slow when 50 staff open it at the same moment (B195).

**Tests:** T290, T291, T293–T297 · **Bugs:** B192–B195

---

### C54 – Final Change and Source Log, and final Test Log
**Date:** 18/12/2026 · **Version:** Documents only · **Commit:** not in the repository
**Files:** Task2_ChangeSource_log and Task2_TestLog, as Word and PDF, in the `Submission` folder next to the project folder

**What was done**
- Filled in the two official T Level templates from these notes. The header, footer and copyright text are unchanged. The red instruction was deleted, because it says to delete it.
- Change Log: 35 rows. The first two are the ones I typed. Only the empty file column of the second one was filled in.
- Source Log: 33 rows. 11 are libraries, fonts and tools, 6 are guides, standards and data, and 16 are about AI.
- The AI rows say what I asked, what it gave me, and what I changed or kept, because the college's assignment brief asks for this.
- Test Log: the 50 most useful rows of the 297 tests here, with the type of test, purpose, tools and data. Failed tests are included.
- These replace a first version from earlier today, which wasn't in the templates and didn't include my prompts.

**Why:** Activity B asks for both logs, and the template files were given to us for this.

**Sources**
- Claude (AI tutor) wrote the text of both logs from these notes, because I asked it to. It used Python with lxml to fill in the templates, and LibreOffice to make the PDFs.

**Checked:** a script compared all 50 test results, every bug number and all 63 GitHub saves with these notes and with Git, and all 17 quoted prompts with the saved chats. Both Word files passed a format check, and every page was looked at as a picture. They haven't been opened in Microsoft Word, because it isn't on this PC.

**Finished later:** the GitHub codes for V0.51 to V0.53 (C56), the file names and the three yellow parts of the Source Log (C57).

---

### C55 – Set-up guide, and the folder to hand in
**Date:** 18/12/2026 · **Version:** Documents only, the app didn't change · **Commit:** 271cfa7
**Files:** README.md (new), evidence/T298_T299_setup_test.txt (new). In the `Submission` folder, next to the project folder: `Start here.pdf`, `Prototype` and `Key versions`

**What was done**
- README.md explains how to set up the app in 7 steps, how to log in, what to do if something goes wrong, where everything is, how to change it, how to run the tests, and what it needs before real customers use it.
- `Prototype` is a copy of the final version. `Key versions` has five earlier ones, straight from Git: V0.11, V0.23, V0.30, V0.38 and V0.47.
- `Start here.pdf` has two pages for the person marking the work: what is in the folder, the same 7 steps, how to log in, and what the screencast shows at which time.
- Left out on purpose: `.env` (my secret key), `venv`, Git's own files, and project-notes.md (my notes between sessions, not part of the product).
- The password hashes in every copy were swapped for hashes of a made-up password, which is only written in `Start here.pdf`. Old secret keys were taken out of the early versions. A script then searched every file for my keys, hashes, email and folder names, and found none.

**Why:** the booklet asks for a packaged, working prototype, its source code and copies of key versions. A guide also makes the app easier for somebody else to look after.

**Sources**
- Claude (AI tutor) wrote README.md and `Start here.pdf`, chose the key versions and made the folder, because I asked it to ("your gonna do the package and the screencast").

**Finished 18/12/2026 (T298, T299, T302, T303).**

**Tests:** T298, T299, T302, T303 · **Bugs:** B198

---

### C56 – Screencast of the final version
**Date:** 18/12/2026 · **Version:** Documents only, the app didn't change · **Commit:** not in the repository
**Files:** Task2_Screencast (MP4) in the `Submission` folder

**What was done**
- A screencast of the final version: 7 minutes 32 seconds, 11 chapters, 56 captions and no sound. It follows one broken printer from the customer's request to the manager's dashboard. Then it shows the accessibility settings, attempts to break in, the code and the automated tests.
- A script uses the real app in a real browser (Chromium) and takes a picture after every key press, click and scroll. The address bar, captions, pointer and outlines are drawn around the page. The first card says that it was recorded this way, with a script written by Claude.
- The code is shown in a simple viewer made for the recording. The test run is real, and is played back at its real speed.
- It uses a temporary database. My own database, files and desktop aren't in it.
- This PC is set to American dates, and the browser copies that in the date boxes. Only the browser used for recording was set to British dates. The app didn't change, so people see dates the way their own computer shows them.
- The final logs were brought up to date: GitHub codes for V0.51 to V0.53, one new Change Log row, two new Source Log rows, two new Test Log rows and one known limit of the lock-out. One sentence in the Change Log was wrong and is corrected (B196).

**Why:** the booklet and the college's brief both ask for a screencast that shows the project working.

**Sources**
- Claude (AI tutor) wrote the script and the captions and made the recording, because I asked it to. All the scripts for the logs, the folder and the screencast are kept in `Submission tools`, next to the project folder. They aren't part of the project.
- Playwright 1.66.0, FFmpeg 9.0.2 (through imageio-ffmpeg 0.8.2), Pillow 13.0.0 and Pygments 2.21.0. They are only tools, and aren't part of my project.

**Finished 18/12/2026 (T300, T301).**

**Tests:** T300, T301 · **Bugs:** B196, B197

---

### C57 – One ZIP file to hand in
**Date:** 18/12/2026 · **Version:** Documents only, the app didn't change · **Commit:** not in the repository
**Files:** Task2_Rogalewicz_M.zip, next to the `Submission` folder

**What was done**
- The booklet and the college's brief were read again. Everything they ask for is in the `Submission` folder, and the ZIP has the same files.
- The registration number was left out of the file names, because I said it isn't needed.
- The Source Log still had three yellow parts for my own words, and they were empty. They were taken out, so there are no instructions left in the log.
- My design sign-off from 17/11/2026 was added, so my tutor can sign it. It's the Word file that says Python and Flask. The older PDFs say PHP, so they weren't used.
- The last row of the Change Log has its GitHub code now (271cfa7).
- `Start here.pdf` lists the sign-off, and says to extract the ZIP first.

**Why:** the booklet asks for everything in one folder, and one file is easier to upload.

**Sources**
- Claude (AI tutor) made these changes and the ZIP, because I asked it what to submit.

**Finished 18/12/2026 (T304).**

**Tests:** T304

---

## Test Log

**How the tests were run**
- T1–T29 and T35–T37: manual tests in the browser, or with Flask's test client.
- T30–T34: automated browser tests, run by Claude (AI) on 01/12/2026 with **Playwright** (Microsoft, Apache 2.0 licence) driving the **Chromium** browser, against the app running locally. Playwright was only used for testing and isn't part of the solution. The test script checked each result, took a screenshot (saved in `evidence/`) and checked for JavaScript errors (none found).
- T34 needs a correct password. The real test password isn't written anywhere, so the test script gave the test accounts a temporary password in memory only while it ran. app.py was not changed.

| ID | Change | What I tested | Input / steps | Expected | Actual | Pass/Fail |
|----|--------|---------------|---------------|----------|--------|-----------|
| T1 | C1 | Start the app | Ran `venv\Scripts\python app.py` with app.py and requirements.txt not saved | Server starts | Nothing to run, the files were empty (B1) | Fail |
| T2 | C1 | Start the app | Ran `python app.py` | Server starts on http://127.0.0.1:5000 | Program ended straight away, no server, no error (B2) | Fail |
| T3 | C1 | Retest T2 | Ran `python app.py`, opened http://127.0.0.1:5000 | Page shows "Netheret ServiceHub" | As expected | Pass |
| T4 | C2 | Home page uses the template | Refreshed the page after editing | HTML page | Still plain text, the edits weren't saved (B3) | Fail |
| T5 | C2 | Retest T4 | Ran the app, opened http://127.0.0.1:5000 | "Netheret ServiceHub" heading, and the tab shows the title | As expected | Pass |
| T6 | C3 | Page built from base.html | Opened http://127.0.0.1:5000 | Tab shows "Home"; header, content and footer all show | As expected | Pass |
| T7 | C4 | CSS loads and is applied | Opened http://127.0.0.1:5000 and /static/css/style.css | style.css gives 200 OK; green header with white text, light grey page, Lexend font | As expected | Pass |
| T8 | C5 | Log in form shows | Opened /login, clicked "Email address" | Form shows; clicking the label puts the cursor in the email box | As expected | Pass |
| T9 | C6 | Keyboard focus and fonts | Opened /login, pressed Tab | Email box, password box and button each get a green outline in turn; inputs and button use Lexend | As expected | Pass |
| T10 | C7 | Form sends POST | Submitted the form before changing app.py | 405 Method Not Allowed (route only allows GET) | 405 | Pass |
| T11 | C7 | Home page still works | GET / | Shows "Welcome to the Hub" | As expected | Pass |
| T12 | C7 | Log in page with no error | GET /login | Form shows with no error message | As expected | Pass |
| T13 | C7 | Empty fields | POST /login with empty or space-only fields | "Please enter your email and password" | As expected | Pass |
| T14 | C7 | Both fields filled | POST /login with both fields filled | No error message | As expected | Pass |
| T15 | C8 | Error message style | Submitted the empty form | Red text in a pale red box with a red left stripe, same width as the form | As expected | Pass |
| T16 | C9 | Nav links built by url_for | Rendered the home page | `<a href="/">Home</a>` and `<a href="/login">Log in</a>` | As expected | Pass |
| T17 | C9 | Nav layout and style | Reloaded the page, hovered, pressed Tab | Site name left, white bold links right, underline on hover, amber outline on Tab | As expected | Pass |
| T18 | C10 | Footer position (before the fix) | Opened /login | Footer at the bottom of the window | Footer halfway up the screen, straight after the form | Fail |
| T19 | C10 | Retest T18 | Opened /login, resized the window | Footer stays at the bottom of the window | As expected | Pass |
| T20 | C11 | aria-current on the right link | Flask test client: GET / and GET /login | Only Home has aria-current="page" on /, only Log in has it on /login | As expected | Pass |
| T21 | C11 | Current page highlight | Opened / and /login | Amber line under Home on /, and under Log in on /login | As expected | Pass |
| T22 | C12/C13 | Log in with correct details | Test account email + password | Go to dashboard; nav shows Dashboard + Log out; header shows "Logged in as …" | As expected | Pass |
| T23 | C12 | Log in with wrong password | Test email + wrong password (12+ chars) | Stay on log in, "Incorrect email or password" | As expected | Pass |
| T24 | C12 | Log in with unknown email | Email that isn't stored + any 12+ char password | "Incorrect email or password" | As expected | Pass |
| T25 | C12 | Log out | Click Log out | Back to home page; nav shows Log in again | As expected | Pass |
| T26 | C13 | Dashboard when logged out | Go straight to /dashboard | Redirected to log in page | As expected | Pass |
| T27 | C14 | Server: empty form (JS off) | Both boxes empty | "Enter your email address" + "Your password must be at least 12 characters" under each field | As expected | Pass |
| T28 | C14 | Server: bad email | `abc` | "Enter an email address like name@company.co.uk" | As expected | Pass |
| T29 | C14 | Server: short password | Valid email + password under 12 chars | "Your password must be at least 12 characters" | As expected | Pass |
| T30 | C15 | Show/hide password (automated browser test) | Type `abcdef` in the password box, click Show, click again | Text visible + button says Hide; then hidden + says Show | After Show: type "text", button "Hide", aria-pressed "true". After Hide: type "password", "Show", "false". Screenshot: evidence/T30_password_shown.png | Pass |
| T31 | C16 | JS: empty form (automated browser test) | Both boxes empty, press Log in | Both messages, no page reload, cursor in email box | Both messages shown, page not reloaded and no request sent to the server, cursor in email box. Screenshot: evidence/T31_empty_form.png | Pass |
| T32 | C16 | JS: bad email + short password (automated browser test) | `abc` + `short` | Both messages, no reload | "Enter an email address like name@company.co.uk" + password message, no reload, cursor in email box. Screenshot: evidence/T32_bad_email_short_password.png | Pass |
| T33 | C16 | JS: good email, short password (automated browser test) | customer@netheret.com + `short` | Only the password message, cursor in password box | No email message, only the password message, cursor in password box, no reload. Screenshot: evidence/T33_good_email_short_password.png | Pass |
| T34 | C16 | JS: correct log in still works (automated browser test) | customer@netheret.com + a temporary test password (set in memory by the test script, see note below) | Go to dashboard | Form was sent (POST /login → 302), dashboard opened, header shows "Logged in as customer@netheret.com (customer)". Screenshot: evidence/T34_logged_in_dashboard.png | Pass |
| T35 | C17 | Role saved at log in | customer@netheret.com + test password | Header shows "Logged in as customer@netheret.com (customer)" | As expected | Pass |
| T36 | C17 | Different role | admin@netheret.com + test password | Header shows "(admin)" | As expected | Pass |
| T37 | C17 | Log out clears role | Log out, then go to /dashboard | Redirected to log in | As expected | Pass |
| T38 | C18 | My tickets when logged out | Flask test client: GET /my-tickets with an empty session | Redirected to the log in page | 500 error: BuildError, could not build url for endpoint 'customer' (B57) | Fail |
| T39 | C18 | My tickets when logged in | Flask test client: GET /my-tickets logged in as customer@netheret.com | "My tickets" page shows | 500 error: TemplateNotFound: my_tickets.html (B58) | Fail |
| T40 | C18 | Retest T38 | Flask test client: GET /my-tickets with an empty session | Redirected to the log in page | 302 redirect to /login | Pass |
| T41 | C18 | Retest T39 | Flask test client: GET /my-tickets logged in as customer@netheret.com | "My tickets" page shows | 200 OK, page shows the "My Tickets" heading | Pass |
| T42 | C19 | Each role goes to its own home page after log in | Flask test client: POST /login as customer, tier1 and admin (temporary test password set in memory by the test script) | customer → /my-tickets; tier1 and admin → /dashboard | All three went to /dashboard – the customer went to the wrong page (B60) | Fail |
| T43 | C19 | Wrong password still rejected | Flask test client: POST /login as customer with a wrong 12+ character password | Stay on log in, "Incorrect email or password" | As expected | Pass |
| T44 | C19 | Retest T42 | Flask test client: POST /login as customer, tier1 and admin (temporary test password in memory) | customer → /my-tickets; tier1 and admin → /dashboard | customer → /my-tickets, tier1 → /dashboard, admin → /dashboard | Pass |
| T45 | C20 | Wrong role blocked (403) | Flask test client: GET /dashboard and /my-tickets logged out, and as customer, tier1 and admin | Logged out → /login; customer: /dashboard 403, /my-tickets 200; tier1 and admin: /dashboard 200, /my-tickets 403 | Logged out → /login (correct), but every role got 200 on both pages – nobody was blocked (B61, B62) | Fail |
| T46 | C20 | Retest T45 | Same 8 requests as T45 | As T45 | Logged out → /login on both; customer: /dashboard 403, /my-tickets 200; tier1: 200 / 403; admin: 200 / 403 | Pass |
| T47 | C20 | Old session with no role (edge case) | Flask test client: session has "user" but no "role", GET /dashboard | Sent to log in, or a friendly page – not a crash | 500 Internal Server Error (B63) | Fail – open |
| T48 | C21 | App starts with the 403 error handler | Imported app.py (same as starting the server) | App starts | Crashed on start-up: AttributeError: 'int' object has no attribute 'startswith' (B64) | Fail |
| T49 | C21 | Retest T48 | Imported app.py after changing 404 to 403 | App starts | Same crash – the decorator was still `@app.route(403)` (B64) | Fail |
| T50 | C21 | Custom 403 page in the browser (automated browser test) | Playwright + Chromium: log in as customer@netheret.com (temporary test password in memory), then open /dashboard | Status 403; "Access denied" page with the site header, nav, footer, message and a link home | Status 403; page shows "Access denied", "You don't have permission to view this page" and "Go to the home page" inside the normal layout. Screenshot: evidence/T50_customer_403_page.png. Also noticed: the customer's nav still shows a Dashboard link (B65) | Pass |
| T51 | C21 | 403 page content and role access (regression) | Flask test client: the 8 requests from T45, then the 403 page's content | As T46; 403 page has heading, message, header and a link to / | All 8 as expected; 403 page has all four | Pass |
| T52 | C21 | Retest T47: old session with no role | Flask test client: session has "user" but no "role", GET /dashboard and /my-tickets | Sent to log in, no crash | Both 302 redirect to /login | Pass |
| T53 | C22 | Nav links match the role | Flask test client: open / logged out, /my-tickets as customer, /dashboard as tier1 and admin; read the nav links | Logged out: Home, Log in. Customer: Home, My tickets, Log out. Staff: Home, Dashboard, Log out | Every page crashed (500): TemplateSyntaxError in base.html (B66) | Fail |
| T54 | C22 | Retest T53 | Same as T53 | As T53 | No crash (B66 fixed). Logged out and staff correct, but the customer still saw Dashboard instead of My tickets (B67) | Fail |
| T55 | C22 | Retest T54 (plus role access check) | Same as T53, and the 8 requests from T45 | As T53; access as T46 | Role fixed, but every page a customer opened crashed (500): `url_for('not_found')` – not_found is the 403 error handler, not a page (B67). Staff and logged out still fine | Fail |
| T56 | C22 | Retest T55: nav for each role | Flask test client as T53, plus Playwright + Chromium: log in as customer@netheret.com (temporary test password in memory) | As T53; My tickets underlined in amber on its own page | Logged out: Home, Log in. Customer: Home, My tickets (current), Log out. tier1 and admin: Home, Dashboard (current), Log out. Screenshot: evidence/T56_customer_nav_my_tickets.png | Pass |
| T57 | C22 | Regression: role access, 403 page, old sessions | Flask test client: the 8 requests from T45, the 403 page content, a session with no role | As T46, T51 and T52 | All as expected | Pass |
| T58 | C23 | Only customers can open /new-request | Flask test client: GET /new-request logged out, and as customer, tier1 and admin | Logged out → /login; customer 200 with the form; tier1 and admin 403 | Logged out → /login, tier1 403, admin 403 (all correct), but customer got 500: BuildError, could not build url for endpoint '' (B68) | Fail |
| T59 | C23 | My tickets still works and links to the new page | Flask test client: GET /my-tickets as customer | 200; a link with href="/new-request" | 500: TemplateSyntaxError, expected token ',', got 'new_request' (B69). My tickets was working before this change (T56) | Fail |
| T60 | C23 | Retest T58 and T59 | Flask test client: GET /new-request logged out, and as customer, tier1 and admin; GET /my-tickets as customer | As T58 and T59; the form posts to /new-request and has a textarea | Logged out → /login; customer 200 with the form (action="/new-request", textarea); tier1 403; admin 403. My tickets 200 with a link to /new-request | Pass |
| T61 | C23 | Customer reaches and sends the form (automated browser test) | Playwright + Chromium: log in as customer@netheret.com (temporary test password in memory), click "Log a new request", fill title "Printer offline" and a description, click Send request | Form reached in 2 clicks after log in; both boxes inside the form; Send makes a POST to /new-request and shows the form again (no handling yet) | 2 clicks; both boxes inside the form; textarea 6 rows; POST /new-request → 200, form shown again; no JavaScript errors. Screenshot: evidence/T61_new_request_form.png. Noticed: the description box uses a different font and a black border (B72) | Pass |
| T62 | C23 | Labels linked to their boxes (accessibility) | Playwright: count `label[for=...]` for title and description; click the Description label | Both labels linked; clicking Description puts the cursor in the box | Title linked; Description label has no `for`, so clicking it does nothing (B71, still open) | Fail |
| T63 | C23 | Retest T62, and textarea style (B72) | Flask test client: read each label's `for` on /new-request; list the style.css rules that mention textarea | Description label `for="description"`; textarea in the input rule and the focus rule | Description label now says `for="title"` – both labels point at the title box (B71). No CSS rule mentions textarea yet (B72 – style.css not changed or not saved) | Fail |
| T64 | C23 | Retest T63 | Same as T63 | As T63 | Description label now `for="submit"` – there's no box with that id (B71). CSS: `input, textarea` correct; but the focus rule says `textarea` instead of `textarea:focus-visible`, so the description box would always have the green outline, even when not selected (B73) | Fail |
| T65 | C23 | Retest T64: labels, textarea style and focus (automated browser test) | Flask test client: label `for` values and CSS rules. Playwright + Chromium: log in as customer@netheret.com (temporary test password in memory), click through to the form, click the Description label, click Title then press Tab, fill in and send | Both labels linked; clicking Description puts the cursor in the box; textarea uses Lexend and the grey border; green outline only when focused; form still sends | Labels `for="title"` and `for="description"`; clicking Description focuses the box; Tab from Title goes to Description and shows the green outline; textarea font Lexend, border 1px solid #7A858D; still 2 clicks after log in; POST /new-request 200; no JavaScript errors. Screenshots: evidence/T65_description_focus.png, evidence/T65_new_request_form_styled.png | Pass |
| T66 | C23 | Logged-out visitor can't open /new-request (step 2 retest of T58) | Flask test client: GET /new-request with no session | Redirect to /login | 500 TypeError "did not return a valid response" (B74, B75) | Fail |
| T67 | C23 | Staff can't open /new-request | Flask test client: GET /new-request as tier1 | 403 page | 500 TypeError (B74, B75) | Fail |
| T68 | C23 | Customer can open the form | Flask test client: GET /new-request as customer | 200, empty form | 500 TypeError (B74) | Fail |
| T69 | C23 | Server checks an empty form | POST title "" and description "" as customer | Both messages under their boxes | 200; both messages shown | Pass |
| T70 | C23 | Short title, good description | POST title "Hi", description "My laptop will not turn on at all today" | Only the title message; description kept in the box | Both messages shown; description box shows `{ description }` instead of the text (B76, B77) | Fail |
| T71 | C23 | Valid title and description | POST title "Printer jammed", description "The office printer jams on every page" | No messages; what was typed is kept | Both messages shown; title box empty (B76, B78) | Fail |
| T72 | C23 | Retest T66–T67: logged out and staff | Flask test client: GET /new-request with no session, and as tier1 | Logged out → /login; tier1 → 403 | Both get 200 and see the form (B75 still open) | Fail |
| T73 | C23 | Retest T68–T71 | Flask test client: GET as customer; POST empty; POST short title + good description; POST valid title and description | 200; right messages; typed text kept | GET 200. Empty → both messages. Short title → title message only, description kept. Valid → no messages, title and description kept | Pass |
| T74 | C23 | Boundary values (just outside and just inside the limits) | POST title 81 chars + description 2001 chars; then title 80 chars + description 20 chars | First: both messages ("short title", "2000 characters or fewer"). Second: no messages | As expected | Pass |
| T75 | C23 | Typed HTML isn't run (security) | POST title `<b>hi</b> test` | Shown as text, not bold | Jinja escaped it to `&lt;b&gt;` | Pass |
| T76 | C23 | Error messages linked to their boxes (accessibility) | Flask test client: look for `id="title-error"` and `id="description-error"` on the page | Both ids exist, matching `aria-describedby` | Neither exists: the `<p>` tags have `title="error"` and `description="error"` (B79 still open) | Fail |
| T77 | C23 | Retest T72: who can open /new-request | Flask test client: GET /new-request logged out, then as tier1, tier2, tier3, manager, admin and customer | Logged out → /login; all staff → 403; customer → form | Logged out 302 → /login; tier1/2/3, manager, admin 403; customer 200 with the form | Pass |
| T78 | C23 | Retest T76: error ids | Flask test client: look for `id="title-error"` and `id="description-error"` | Both exist | Still `title="error"` / `description="error"` – file unchanged since T76 (probably not saved) | Fail |
| T79 | C23 | Retest T78: error messages linked to their boxes | Flask test client: GET as customer, compare `aria-describedby` with the error ids; POST title "Hi" and an empty description | `title-error` and `description-error` exist and match; each message is inside the matching `<p>` | ids match `aria-describedby` on both boxes; title-error = "Give your request a short title", description-error = "Please add a little more detail (at least 20 characters)" | Pass |
| T80 | C23 | Customer can still open the form after adding the confirmation | Flask test client: GET /new-request as customer | 200, the form | 302 to /login – the form can't be opened at all (B81, B83) | Fail |
| T81 | C23 | Valid request goes to My tickets with a green confirmation | POST title "Printer jammed", description "The office printer jams on every page" | 302 to /my-tickets; "Thanks – your request has been sent." in a `.success` box | 302 to /login; the message says "error" (shown twice, because the GET in T80 also added one) (B82, B83) | Fail |
| T82 | C23 | Invalid request still shows the errors | POST title "Hi", empty description | 200 with both messages | 200 with both messages | Pass |
| T83 | C23 | Retest T80: customer can open the form | Flask test client: GET /new-request as customer | 200, the form | 200, the form | Pass |
| T84 | C23 | Retest T81: valid request → My tickets with confirmation | POST title "Printer jammed", description "The office printer jams on every page" | 302 to /my-tickets; green confirmation | 500 BuildError: `url_for("my-tickets")` (B86) | Fail |
| T85 | C23 | Retest T82: invalid request still shows errors | POST title "Hi", empty description | 200 with both messages | 200 with both messages | Pass |
| T86 | C23 | Retest T84: valid request → My tickets with confirmation | Flask test client: POST title "Printer jammed", description "The office printer jams on every page" as customer, then follow the redirect | 302 to /my-tickets; confirmation in a `.success` box with `role="status"` | 302 to /my-tickets; "Your request has been sent" shown in the green box | Pass |
| T87 | C23 | Confirmation shows only once | Reload /my-tickets after T86 | No confirmation the second time | No confirmation | Pass |
| T88 | C23 | Login JavaScript still works after adding the new block | Playwright + Chromium: /login, click Show, press Log in with empty boxes | Password shown; both messages; nothing sent to the server | Password type "text"; both messages; 0 POSTs; no JavaScript errors | Pass |
| T89 | C23 | JS: empty new request form | Playwright: log in as customer (temporary test password in memory), open /new-request, press Send with both boxes empty | Both messages; cursor in Title; nothing sent | Both messages; focus on title; 0 POSTs. But the description message is missing its closing bracket (B88) | Pass (with B88) |
| T90 | C23 | JS: good title, short description | Title "Printer jammed", description "too short" | Description message; cursor in Description; nothing sent | Form was sent to the server (1 POST); cursor not moved – only the server caught it (B89) | Fail |
| T91 | C23 | JS: description over 2000 characters | Title "Printer jammed", description of 2001 characters | "2000 characters or fewer"; nothing sent | Form was sent to the server (B89) | Fail |
| T92 | C23 | JS lets a valid request through | Title "Printer jammed", description "The office printer jams on every page" | Goes to My tickets with the confirmation | /my-tickets, "Your request has been sent"; no JavaScript errors | Pass |
| T93 | C23 | Retest T89–T92 (browser) | Playwright + Chromium, same inputs as T88–T92 | As T88–T92 | Login, empty form and valid request still pass, and the message now has its bracket. Short description and long description are still sent to the server (B89 still open) | Fail |
| T94 | C23 | Retest T93: all JavaScript checks (browser) | Playwright + Chromium: login page checks; new request form empty; good title + "too short"; good title + 2001-character description; valid request | Login still works; each problem shows its message, the cursor goes to the first problem and nothing is sent; valid request goes to My tickets | Login: Show works, both messages, 0 POSTs. Empty: both messages, focus Title, 0 POSTs. Short: message, focus Description, 0 POSTs. Long: message, 0 POSTs. Valid: /my-tickets with "Your request has been sent". No JavaScript errors | Pass |
| T95 | C24 | Who can open /queue | Flask test client: GET /queue logged out, then as customer, tier1, tier2, tier3, manager, admin | Logged out → /login; customer and admin → 403; tier1–3 and manager → 200 | Logged out → /login; every role (including customer and admin) → 500 TemplateSyntaxError (B91, B93) | Fail |
| T96 | C24 | Queue shows the sample tickets | GET /queue as tier1 | Table with 6 headings and 4 rows | 500 – page can't be built (B91, B92, B94) | Fail |
| T97 | C24 | Retest T95: who can open /queue | Flask test client: GET /queue logged out, then as each role | Logged out → /login; customer and admin → 403; tier1–3 and manager → 200 | Exactly as expected | Pass |
| T98 | C24 | Retest T96: queue shows the sample tickets | GET /queue as tier1 | 6 headings; 4 rows with the right values in the right columns | Headings Ref, Title, Customer, Priority, Status, Tier; rows NH-1001 to NH-1004 correct; "&" in a customer name shown safely (escaped as `&amp;`) | Pass |
| T99 | C24 | Each role lands on its home page with the right nav (step 2) | Flask test client: log in as each role (temporary test password in memory), follow the redirect, read the nav links | customer → /my-tickets; tier1–3 → /queue with Queue highlighted; manager and admin → /dashboard; admin has no Queue link | tier1–3 still go to /dashboard (B96). Every page, even Home, gives 500 TemplateSyntaxError (B97) | Fail |
| T100 | C24 | Retest T99 | Same as T99 | Same as T99 | Still 500 on every page: now one `{% endif %}` too many (B97). tier1–3 still go to /dashboard (B96) | Fail |
| T101 | C24 | Retest T100: home page and nav for each role | Flask test client: Home logged out; log in as each role (temporary test password in memory), follow the redirect, read the nav | No crashes; customer → My tickets; tier1–3 → queue with it highlighted; admin → Dashboard with no queue link | Logged out: Home, Log in. customer → /my-tickets (My tickets highlighted). tier1, tier2, tier3 → /queue (Queue highlighted, Dashboard, Log out). admin → /dashboard, no Queue link. manager → /queue (planned: Dashboard – see B98) | Pass |
| T102 | C24 | Retest after B98 changes: tier1, manager, admin log in | Flask test client: log in as each (temporary test password in memory) | tier1 → /queue; manager → /dashboard; nav link text "Ticket queue" | tier1 log in crashes: 500 BuildError for `url_for("Ticket_queue")` (B99). Nav link still says "Queue". Commit 2927423 already includes this bug | Fail |
| T103 | C24 | Retest T102: every role logs in to the right home page and nav | Flask test client: log in as each role (temporary test password in memory), follow the redirect, read the nav | customer → My tickets; tier1–3 → Ticket queue; manager and admin → Dashboard; admin has no queue link; link text "Ticket queue" | customer → /my-tickets; tier1, tier2, tier3 → /queue ("Ticket queue" highlighted); manager → /dashboard (can still use the Ticket queue link); admin → /dashboard, no queue link | Pass |
| T104 | C24 | Priority badges (automated browser test) | Playwright + Chromium: log in as tier1 (temporary test password in memory), open the queue, read each badge's class, text and colours; work out the contrast ratio; check the symbol is hidden from screen readers | Red ▲ High, amber ● Medium, green ▼ Low; text contrast at least 4.5:1 (WCAG AA); symbol `aria-hidden` | First run: High text invisible (contrast 1.0:1, B100). After the fix: ▲ High 7.2:1, ● Medium 8.3:1, ▼ Low 7.2:1; all symbols `aria-hidden`; no JavaScript errors. Screenshot: evidence/T104_queue_priority_badges.png | Pass |
| T105 | C24 | Priority badges after removing the symbols (automated browser test) | Same as T104 | Badges show only the word on the right colour; contrast at least 4.5:1 | High 7.2:1, Medium 8.3:1, Low 7.2:1; words only; no JavaScript errors. Screenshot: evidence/T105_queue_priority_badges_word_only.png | Pass |
| T106 | C24 | Table styles (automated browser test) | Playwright + Chromium: log in as tier1, open the queue, read the heading and table colours, work out contrast | Headings white on green (at least 4.5:1); table white; text left-aligned | Headings left-aligned ✓; cell text 14.6:1 ✓. Heading text is green on green – contrast 1.0:1, invisible (B101). Table background is the page grey, not white (B102) | Fail |
| T107 | C24 | Retest T106: table styles | Same as T106 | Headings readable (at least 4.5:1); white table | Heading text white on green 7.8:1; table white; cell text 15.8:1; all left-aligned. Screenshot: evidence/T107_queue_table_styled.png | Pass |
| T108 | C25 | Who can open /knowledge-base | Flask test client: GET logged out, then as each role | Logged out → /login; customer and admin → 403; tier1–3 and manager → 200 | Exactly as expected | Pass |
| T109 | C25 | Search | GET /knowledge-base as tier1 with: no search; `printer`; `PRINTER`; `zebra`; `<b>` | All 3 articles; 1 result; 1 result (capitals ignored); "No articles match"; typed HTML shown as text | 3 articles; "Printer shows offline"; same for PRINTER; 'No articles match "zebra".'; `<b>` escaped as `&lt;b&gt;`. Search words kept in the box each time | Pass |
| T110 | C25 | Knowledge base can be reached from the nav (automated browser test) | Playwright + Chromium: log in as tier1@netheret.com (temporary test password in memory), read the nav links, open /knowledge-base | A "Knowledge base" link in the nav for staff who can open it | Nav shows Home, Ticket queue, Dashboard, Log out – no Knowledge base link, so staff can only reach it by typing the URL (B104). Page itself works: search box, button and 3 articles show | Fail |
| T111 | C25 | Retest T110: nav links for every role, and the description message (B103) | Flask test client: open a page as logged out, customer, tier1, tier2, tier3, manager and admin, read the nav; POST /new-request as customer with a 9-character description | Staff (not admin) see Knowledge base, marked current on its own page; admin and customer don't; message ends "characters)" | **Every page crashed (500)**: TemplateSyntaxError "Encountered unknown tag 'else'" (B105). The message couldn't be tested in the app because the page crashed too; the line in app.py now has the `)` | Fail |
| T112 | C25 | Retest T111 | Same as T111 | As T111 | No crash. Logged out: Home, Log in. Customer: Home, My tickets, Log out. tier1, tier2, tier3, manager: Home, Ticket queue, Knowledge base, Dashboard, Log out, with the right one marked current. Admin: Home, Dashboard, Log out. Message: "Please add a little more detail (at least 20 characters)" | Pass |
| T113 | C25 | Click the Knowledge base link (automated browser test) | Playwright + Chromium: log in as tier1@netheret.com (temporary test password in memory), click "Knowledge base" in the nav | Knowledge base page opens; its link has the amber underline | Nav: Home, Ticket queue, Knowledge base, Dashboard, Log out; click opened /knowledge-base with Knowledge base marked current and underlined in amber. Screenshot: evidence/T113_kb_nav_link.png | Pass |
| T114 | C25 | Knowledge base styles (automated browser test) | Playwright + Chromium: log in as tier1 (temporary test password in memory), open /knowledge-base, read the computed styles, work out contrast, search "printer", then check the log in form | Search box and button on one line; articles white with padding, rounded corners and gaps; text contrast at least 4.5:1; search still works; log in form still a column | Articles: white, padding 12px 16px, radius 4px, gap 12px, no gap above the h2, text contrast 15.8:1 ✓. Search still finds "Printer shows offline" ✓. Log in form still a column ✓. But the search form is still a column – box and button stacked (B106) | Fail |
| T115 | C25 | Retest T114 | Same as T114 | As T114 | Search form `row`: label, box and button on one line ✓. Articles as T114 ✓ (contrast 15.8:1). Search "printer" still works ✓. Log in form still a column ✓. Screenshot: evidence/T115_kb_styled.png. Noticed: the first article box touches the search form – no gap (B107, minor) | Pass |
| T116 | C25 | Gap under the search form (B107) | Playwright + Chromium as T114: measure the space between the bottom of the search form and the first article, and the left edges of the heading, label and article | A 16px gap; the heading, label and articles line up on the left | Gap still 0px – the form got `padding: 12px 16px` instead of a bottom margin. The padding also pushed the label 16px to the right, so it no longer lines up with the heading and articles (left edges 16 / 32 / 16) | Fail |
| T117 | C25 | Retest T116 | Same as T116 | As T116 | Gap 16px (`margin-bottom: 16px`, padding 0); heading, label and articles all start 16px from the left; search box and button on one line; articles unchanged; search "printer" works; log in form still a column. Screenshot: evidence/T117_kb_finished.png | Pass |
| T118 | C25 | Regression: nav and access for every role | Flask test client: open a page as logged out, customer, tier1–3, manager and admin, read the nav; short description on /new-request | As T112 | Same as T112 – nothing broken | Pass |
| T119 | C26 | App starts with the new /settings route | Imported app.py (same as starting the server) | App starts | Crashed: IndentationError "expected an indented block after function definition on line 153" (B108). Reading settings.html also showed it has no `{% endblock %}` (B109) – can't be tested until the app starts | Fail |
| T120 | C26 | Retest T119: /settings for every role | Flask test client: GET /settings logged out and as each of the 6 roles; read the nav, checkboxes, labels and legend; check the Settings link on /, /my-tickets and /new-request as customer | Logged out → /login; every role 200 with Settings marked current; 3 checkboxes, each with a matching label; legend "Display" | App starts (B108 fixed), page renders (B109 fixed). Logged out → /login; all 6 roles 200; nav as before plus Settings [current] before Log out; 3 boxes all labelled; legend present. Settings link on all 3 customer pages | Pass |
| T121 | C26 | Settings page in the browser (automated browser test) | Playwright + Chromium: log in as customer@netheret.com (temporary test password in memory), click Settings in the nav, click the "Larger text" label, Tab through the boxes, press Space | Page opens; clicking a label ticks its box; Tab goes through the 3 boxes in order; Space ticks; focus outline shows; each option on its own line | Page opens with Settings underlined in amber; label click ticks the box ✓; Tab order large-text → high-contrast → reduce-motion ✓; Space ticks ✓; green focus outline ✓; no JavaScript errors. But all three options sit on one line and "Reduce motion" wraps away from its box (B110). Screenshot: evidence/T121_settings_page.png | Pass (with B110) |
| T122 | C26 | Regression after the div and indent changes | Flask test client as T120 | As T120 | Same as T120 | Pass |
| T123 | C26 | Retest T121: one option per line (automated browser test) | Same as T121 | As T121 | Each option on its own line with its label beside its box ✓; label click, Tab order, Space and focus outline as T121 ✓; no JavaScript errors. Screenshot: evidence/T123_settings_one_per_line.png | Pass |
| T124 | C26 | Settings saved and applied on every page (automated browser test) | Playwright + Chromium: log in as customer (temporary test password in memory); on /settings tick Larger text, then Reduce motion; reload; visit /, /my-tickets, /new-request; untick Larger text; check the log in page JS still works. Read `<html>`'s class and localStorage each time | Ticking adds the class to `<html>` and saves "true"; after reload the boxes stay ticked; the classes are on every page; unticking removes the class; log in validation unaffected | Nothing saved (localStorage empty), no class ever added, boxes unticked after reload. settings.js crashed on **every page**: "Failed to execute 'getItem' on 'Storage': 1 argument required, but only 0 present" (B112–B114). Log in validation still worked – it's in a separate file | Fail |
| T125 | C26 | Retest T124 | Same as T124 | As T124 | Same result: nothing saved, no classes. settings.js now fails before it runs: SyntaxError "Unexpected token ')'" – `toggle(class  on)` (B112). Also `getItem(SETTINGS)`, `getElementById("settings-form")` and `box.checked = true` (B113, B114) | Fail |
| T126 | C26 | Retest T125 (3rd attempt) | Same as T124 | As T124 | No errors now, but wrong: ticking one box saved **all three** as "true" and put all three classes on `<html>` – the change listener was on the whole form (`getElementById("settings-form")`), and a change in any box inside it reaches the form, so all 3 loop copies ran. After reload nothing was applied: `getItem(SETTINGS)` looked for a key that doesn't exist (B113) | Fail |
| T127 | C26 | Retest T124 after Claude's fix | Same as T124 | As T124 | Fresh page: no classes, no boxes ticked. Tick Larger text → `<html class="large-text">`, saved "true". Tick Reduce motion → both classes. Reload → both still ticked, High contrast not. /, /my-tickets, /new-request all have both classes. Untick Larger text → class removed, saved "false"; Home has only reduce-motion. Log in validation still works. No JavaScript errors | Pass |
| T128 | C26 | What each setting does (automated browser test) | Playwright + Chromium: log in as customer (temporary test password in memory); on /settings tick each setting in turn and read computed font sizes and colours, work out contrast; on /new-request show the error messages in high contrast; add a 1-second transition with reduce motion on and off; check the log in page | Larger text: everything about a third bigger (body 20px). High contrast: black header and text on a **white** page, black field borders, contrast 21:1. Reduce motion: transitions switched off. Nothing else changes | Off: body 15px, footer 13.1px, text contrast 14.6:1 ✓. Larger text: body 20px, h1 40px, footer 17.5px, nav 20px ✓. High contrast: header, text and borders black, 21:1; error text 6.6:1 ✓ – but the page background is **transparent** (no colour at all) instead of white, B115. It only looks white because the browser's default behind the page is white. Reduce motion: 1s transition → 0s; without the setting it stays 1s ✓. Log in validation fine, no JS errors ✓ | Fail (B115) |
| T129 | C26 | Retest T128, with screenshots | Same as T128 | As T128 | Larger text: body 20px, h1 40px, footer 17.5px ✓. High contrast: page background now white (255, 255, 255), header, text, buttons and borders black, contrast 21:1, error text 6.6:1 ✓. Reduce motion: transitions 0s ✓. Log in validation fine, no JS errors ✓. Screenshots: evidence/T129_settings_off.png, evidence/T129_large_text.png, evidence/T129_high_contrast.png. Noticed: the tick boxes stay small when Larger text is on (B116, minor) | Pass |
| T130 | C26 | Tick boxes grow with Larger text (B116) (automated browser test) | Playwright + Chromium: log in as customer (temporary test password in memory), measure a tick box on /settings with Larger text off and on; click a label; check the log in email box size | Tick box bigger than before and grows with Larger text; labels still work; other inputs unchanged | 18×18px normally, 24×24px with Larger text (was about 13px, fixed); label click still ticks; email box unchanged; no JS errors. Screenshot: evidence/T130_checkboxes_larger_text.png | Pass |
| T131 | C26 | Self-hosted fonts load; nothing sent to Google (automated browser test) | Playwright + Chromium: log in as customer (temporary test password in memory), open /settings; list the @font-face rules the browser accepted, every request made, and measure a sample text in Lexend vs the plain fallback font | 5 font faces accepted; Lexend files requested from /static/fonts/; no requests to Google; Lexend text a different width from the fallback | No requests to Google ✓ (link removed from base.html). But **0** font faces accepted and **no** font files requested – the browser threw all 5 rules away (B117). Lexend, OpenDyslexic and the fallback all measured 175px, so the site is now showing the plain fallback font, not Lexend | Fail |
| T132 | C26 | Retest T131 | Same as T131 | As T131 | Rules now accepted (`url()` added) and the browser asks for the files, but every one gives **404 Not Found**: it looks for http://127.0.0.1:5000/fonts/Lexend/… instead of /static/fonts/Lexend/… (B117). Still the fallback font. No requests to Google ✓ | Fail |
| T133 | C26 | Retest T132 | Same as T131, plus force-load both OpenDyslexic files | As T131; OpenDyslexic files load when asked for | All 5 rules accepted; Lexend 400, 600, 700 loaded from /static/fonts/Lexend/ ✓; Lexend text now 188px vs 175px fallback, so Lexend is really drawing the text ✓; **no requests to Google** ✓; OpenDyslexic 400 and 700 load correctly when asked for (291px – a different, wider font) ✓. No errors. Screenshot: evidence/T133_self_hosted_lexend.png | Pass |
| T134 | C26 | Dyslexia-friendly font setting (automated browser test) | Playwright + Chromium: log in as customer (temporary test password in memory); on /settings count the boxes and labels, tick Dyslexia-friendly font, read the font used by the body, nav, inputs and button there and on /new-request; untick | 4 boxes, each with a linked label; ticked → `<html class="dyslexia-font">` and everything in OpenDyslexic, on every page; unticked → Lexend again | 4 boxes ✓; class added and saved ✓. But the font stays **Lexend** everywhere – the new CSS rule names "Lexend" instead of "OpenDyslexic" (B118). The new label has no `for`, so clicking the words doesn't tick the box (B119). No errors | Fail |
| T135 | C26 | Retest T134 | Same as T134 | As T134 | Label now linked ✓, comment says 4 ✓. Ticking now changes the font everywhere (body, nav, inputs, button, other pages), but to the browser's plain default (Arial-like), **not** OpenDyslexic: the rule says `"Dyslexia"`, a name no `@font-face` defines, so the browser skips it and uses `sans-serif` (B118). Unticking goes back to Lexend ✓. Screenshot of the wrong font: evidence/T135_dyslexia_font_wrong_name.png | Fail |
| T136 | C26 | Retest T135 | Same as T134 | As T134 | Ticked: `<html class="dyslexia-font">`; body, nav, inputs and button all use OpenDyslexic, on /settings and /new-request ✓. Unticked: back to Lexend ✓. Label linked ✓. No errors. Screenshot: evidence/T136_dyslexia_font.png (header text is wide in this font but still fits on one line) | Pass |
| T137 | C26 | Regression: everything in C25–C26 | Flask test client: /settings for every role, nav for every role, description message. Playwright: T127 (saving and applying settings) and T129 (larger text, high contrast, reduce motion) again | As T112, T120, T127, T129 | All the same as before – nothing broken by the font changes. No JavaScript errors | Pass |
| T138 | C27 | Who can open /jobs, and who sees the link | Flask test client: GET /jobs and / logged out and as each of the 6 roles; read the nav, table headings and rows | Logged out → /login; customer, tier1, tier2, admin → 403; tier3 and manager → 200 with 3 jobs and the link marked current; only tier3 and manager see the link | Logged out → /login ✓; customer 403 ✓; admin 403 ✓; tier3 and manager 200, headings Job/Time/Customer/Address/Task, rows JB-201–203, link marked current ✓; link only for tier3 and manager ✓ (nav `if`/`endif` all balanced). But **tier1 and tier2 also get 200** – they can open the page by typing the URL (B120) | Fail |
| T139 | C27 | Retest T138 | Same as T138 | As T138; link text "My jobs" | tier1 and tier2 now 403 ✓ (B120 fixed); everyone else as T138 ✓. Link text still "Jobs" in base.html (B121 – not changed or not saved) | Fail |
| T140 | C27 | Retest T139, plus My jobs in the browser (automated browser test) | Flask test client as T138; Playwright + Chromium: log in as tier3@netheret.com (temporary test password in memory), click My jobs | As T138; link says "My jobs" and is underlined on the page; table shows 3 jobs | All roles as expected (only tier3 and manager get in) ✓; link "My jobs", current ✓; 3 rows ✓; no JS errors. Screenshot: evidence/T140_my_jobs.png. Noticed: "JB-202" breaks across two lines at the hyphen (B122, minor). Note: Claude's Playwright test tool had to be reinstalled first – Windows' temp clean-up had deleted some of its files (not a project bug) | Pass |
| T141 | C27 | Who can open a job brief | Flask test client: GET /jobs/JB-201 logged out, then as each role | Logged out → /login; customer, tier1, tier2, admin → 403; tier3 and manager → 200 | Logged out and the 403s correct; tier3 and manager → 500 KeyError 'NH-1004' (B123) | Fail |
| T142 | C27 | Job brief shows the right job | GET /jobs/JB-202 as tier3 | Heading "Job JB-202"; Time, Customer, Address, Task, Bring these, Ticket with JB-202's values | 500 KeyError (B123); template also missing `{% endblock %}` (B124) | Fail |
| T143 | C27 | Unknown job ref | GET /jobs/JB-999 as tier3 | 404 Not Found | 500 KeyError (B123) | Fail |
| T144 | C27 | Retest T141: who can open a job brief | Same as T141 | As T141 | Logged out → /login; customer, tier1, tier2, admin → 403; tier3 and manager → 200 | Pass |
| T145 | C27 | Retest T142: job brief shows the right job | GET /jobs/JB-202 as tier3 | "Job JB-202" and JB-202's details | Heading "Job JB-202"; Time 11:30, Customer Acme Dental, Address 3 Oak Road…, Task "Printer offline after remote fixes failed", Bring these "USB cable, printer drivers on USB stick", Ticket NH-1001 | Pass |
| T146 | C27 | Retest T143: unknown job ref | GET /jobs/JB-999 as tier3 | 404 | 404 (Flask's plain Not Found page – friendly page in Part C) | Pass |
| T147 | C27 | Job refs in My jobs link to their brief | Flask test client as tier3: read the links on /jobs, then open each | 3 links: /jobs/JB-201, /jobs/JB-202, /jobs/JB-203; each opens (200) | All 3 links point to `/jobs/` with no ref, so each gives 404 (B125) | Fail |
| T148 | C27 | Friendly 404 page | GET /jobs/JB-999 and /no-such-page as tier3 | 404 with "Page not found", the site nav and a home link | Both 404 with "Page not found" inside the normal layout (nav shown) | Pass |
| T149 | C27 | 403 still works after renaming the handler | GET /jobs as tier1 | 403 "Access denied" | 403 "Access denied" | Pass |
| T150 | C27 | Retest T147: job ref links | Flask test client as tier3: read the links on /jobs and open each | 3 links to /jobs/JB-201…203; each opens the right brief | /jobs/JB-201 → "Job JB-201", /jobs/JB-202 → "Job JB-202", /jobs/JB-203 → "Job JB-203", all 200 | Pass |
| T151 | C27 | Job sheet form appears with no errors | Flask test client as tier3: GET /jobs/JB-201 | 200; form shown; both error areas empty | As expected | Pass |
| T152 | C27 | Empty job sheet | POST work "" and minutes "" | Both messages | "Describe the work in at least 20 characters" and "Enter the time in minutes, from 1 to 600" | Pass |
| T153 | C27 | Bad minutes (erroneous and out of range) | Good work text with minutes `abc`, `45 mins`, `0`, `601`, `-5` | Minutes message only, no crash, work text kept | Minutes message every time, 200 (no crash), work text kept | Pass |
| T154 | C27 | Minutes boundaries | Good work text with minutes `1` and `600` | Accepted | Both redirect (302) to /jobs | Pass |
| T155 | C27 | Short work description | Work "Short", minutes 30 | Work message only; 30 kept in the box | As expected | Pass |
| T156 | C27 | Valid job sheet | JB-202, good work text, 45 minutes | Redirect to My jobs with "Job sheet saved for JB-202", shown once | 302 → /jobs; message shown; gone after reload | Pass |
| T157 | C27 | Wrong role can't send a job sheet | POST /jobs/JB-201 as tier1 | 403 | 403 | Pass |
| T158 | C28 | schema.sql runs without errors | Claude ran the file against a throwaway database (`servicehub_syntaxcheck`) in XAMPP's MariaDB 10.4, checked the users table, then deleted it | Both tables created; email unique; role VARCHAR(10); foreign key to customers | Both tables created; `email` UNIQUE; `role` varchar(10); constraint `users_ibfk_1` FOREIGN KEY (customer_id) REFERENCES customers(customer_id) | Pass |
| T159 | C28 | Build the real database in phpMyAdmin | Pasted database/schema.sql into phpMyAdmin's SQL tab and clicked Go; Claude then listed the tables and the users structure | `servicehub` database with customers and users; users has 8 columns | servicehub has customers and users; users: user_id (PK, auto_increment), customer_id (nullable, linked), full_name, email (unique), password_hash varchar(255), role varchar(10), failed_logins default 0, high_contrast default 0 | Pass |
| T160 | C28 | tickets table SQL (before running it for real) | Claude ran the whole schema.sql against a throwaway database, read the tickets table back, then deleted it | 3 tables; 3 foreign keys; status defaults to New; created_at defaults to now | First tries: "Foreign key constraint is incorrectly formed" (B126). Final: customers, users, tickets created; `tickets_ibfk_1` → customers(customer_id), `tickets_ibfk_2` → users(user_id), `tickets_ibfk_3` → tickets(ticket_id); status DEFAULT 'New'; created_at DEFAULT current_timestamp() | Pass |
| T161 | C28 | Add tickets to the real database | Pasted only the tickets table into phpMyAdmin (servicehub selected) and clicked Go; Claude listed the tables and counted tickets' foreign keys | servicehub has customers, tickets, users; tickets has 3 foreign keys | As expected | Pass |
| T162 | C28 | Full schema with all 6 tables (before running it for real) | Claude ran schema.sql against a throwaway database and listed every foreign key, then deleted it | 6 tables; 9 foreign keys matching the ERD lines | 6 tables created; 9 foreign keys: users→customers; tickets→customers, users (assigned_to), tickets (related); ticket_updates→tickets, users; kb_articles→users (author); jobs→tickets, users (engineer) | Pass |
| T163 | C28 | Add the last three tables to the real database | Pasted ticket_updates, kb_articles and jobs into phpMyAdmin (servicehub selected) and clicked Go; Claude listed the tables and counted all foreign keys | 6 tables; 9 foreign keys | customers, jobs, kb_articles, ticket_updates, tickets, users; 9 foreign keys | Pass |
| T164 | C28 | Sample data loads and links correctly (before running it for real) | Claude ran schema.sql then seed.sql against a throwaway database, counted rows and joined tickets to customers and users, then deleted it | 3 customers, 6 users, 4 tickets, 3 articles, 3 jobs; each ticket shows the right company and assigned staff member | Counts 3/6/4/3/3. NET-00001 and NET-00003 → Acme Dental / Priya Shah; NET-00002 → Bolton Builders / Sam Okafor; NET-00004 → Carter & Co Solicitors / Daniel Owen. Stored hash 162 characters | Pass |
| T165 | C29 | Log in reads the users table | Flask test client: POST /login as customer@netheret.com | Login checks the database user | 500 – can't connect: database name is "database" (B127); the hash column would also fail (B128) | Fail |
| T166 | C29 | Every role logs in from the database | Claude built a throwaway copy of the database (schema.sql + seed.sql → `servicehub_test`), gave its users a temporary password, pointed `get_db` at it only during the test, and **emptied the old `USERS` dictionary** to prove it isn't used. Flask test client: log in as each role | Each role logs in and lands on its home page | customer → /my-tickets; tier1, tier2, tier3 → /queue; manager, admin → /dashboard; session role correct each time | Pass |
| T167 | C29 | Wrong details still rejected | Right email + wrong password; unknown email | "Incorrect email or password" both times | As expected | Pass |
| T168 | C29 | SQL injection in the email box (security) | Email `' OR '1'='1' -- @x.com` and `customer@netheret.com' -- x` with any 12+ character password | Not logged in; treated as an ordinary wrong email | Not logged in either time; "Incorrect email or password". The parameterised query sent the text as data, not SQL | Pass |
| T169 | C29 | App still works after deleting USERS and TEST_HASH | Searched app.py for USERS / TEST_HASH; imported the app | No matches; app loads with all 12 routes | No matches; loads with 12 routes | Pass |
| T170 | C29 | Ticket queue shows the tickets table | Flask test client as tier1: GET /queue | 4 rows NET-00001…NET-00004 with company names, most urgent deadline first | 500 AttributeError: 'DictCursor' object has no attribute 'getall' (B130) | Fail |
| T171 | C29 | Retest T170: Ticket queue from the database | Flask test client as tier1: GET /queue | 4 database tickets with company names, earliest deadline first, badges still coloured | 200. NET-00004 (due 15/12 12:00), NET-00001 (15/12 13:00), NET-00002 (16/12), NET-00003 (18/12) – earliest first; companies from the customers table via the JOIN; badges high, high, medium, low | Pass |
| T172 | C29 | Knowledge base reads kb_articles | Flask test client as tier1: no search; `printer`; `PRINTER`; `zebra`; `' OR '1'='1`; `%' OR 1=1 -- ` | 3 / 1 / 1 / 0 results; injections treated as text | 500 every time: AttributeError "no attribute '___'" (B131). Old `TICKETS` list deleted correctly | Fail |
| T173 | C29 | Retest T172: Knowledge base from the database, including SQL injection | Flask test client as tier1: no search; `printer`; `PRINTER`; `zebra`; `' OR '1'='1`; `%' OR 1=1 -- ` | 3 articles A–Z; 1; 1 (capitals ignored); none; injections find nothing and are shown safely as text | All 3 (Email…, Printer…, Reset…) in A–Z order; "Printer shows offline" twice; 'No articles match "zebra".'; both injection attempts → "No articles match" with the text escaped – the SQL wasn't run | Pass |
| T174 | C29 | My jobs from the database | Flask test client as tier3: GET /jobs | 3 open jobs, earliest first, linking to /jobs/1 etc. | 500 BuildError: the link asks for `job_id` but the job brief route still expects `ref` – expected until Part 6 changes the route | Fail (expected) |
| T175 | C29 | Retest T174: My jobs from the database | Flask test client as tier3: GET /jobs | 3 open jobs, earliest first, with company, address and task | Job 1 09:00 Carter & Co Solicitors, 14 King Street…; Job 2 11:30 Acme Dental…; Job 3 14:00 Bolton Builders… | Pass |
| T176 | C29 | Each job brief from the database | Follow each "Job n" link | Right details for each job, including the linked ticket ref | Job 1 → NET-00004, Job 2 → NET-00001, Job 3 → NET-00002, with matching time, customer, address, task and things to bring | Pass |
| T177 | C29 | Unknown or invalid job number | GET /jobs/99 and /jobs/abc | 404 page | 404 both | Pass |
| T178 | C29 | Job sheet still validates and confirms | POST /jobs/2 with work "Short", minutes "x"; then good work text and 45 | Both errors; then redirect to My jobs with "Job sheet saved for job 2" | As expected | Pass |
| T179 | C29 | Roles still enforced | tier1: GET /jobs and /jobs/1 | 403 both | 403 both | Pass |
| T180 | C30 | App starts after adding the INSERT | Imported app.py | Starts | SyntaxError on the INSERT values line – **the whole site is down** until fixed (B133) | Fail |
| T181 | C30 | Log in stores the user's IDs | Throwaway copy of the database with a temporary password; log in as customer | Session has user, role, user_id and customer_id | user customer@netheret.com, role customer, user_id 1, customer_id 1 | Pass |
| T182 | C30 | Valid request is saved as a ticket | Title "Laptop will not charge" and a 60-character description | Redirect to My tickets; message with the new ticket number; row saved with status New and a created time | 302 → /my-tickets; "Thanks – your request has been sent. Your ticket number is NET-00005"; row NET-00005, customer 1, Other / Medium, status New, created_at set | Pass |
| T183 | C30 | Next reference number | Send a second request | NET-00006 | NET-00001 … NET-00006 | Pass |
| T184 | C30 | Invalid request isn't saved | Title "Hi", description "short" | Errors shown; nothing added | 200 with errors; still 6 tickets | Pass |
| T185 | C30 | SQL typed into the form is stored as text (security) | Title `Robert'); DROP TABLE tickets;--` | Saved exactly as typed; tickets table not harmed | Title stored as typed; tickets table still there | Pass |
| T186 | C30 | Staff see the new ticket | Log in as tier1, open the Ticket queue | New tickets listed | Laptop ticket shown; NET-00005…00007 appear **at the top** because they have no SLA deadline yet (empty sorts first) – see B136 | Pass (with note) |
| T187 | C30 | Log out clears the new session values | Log out | user, role, user_id, customer_id gone | Only the flash message left | Pass |
| T188 | C30 | My tickets shows only the customer's tickets | Flask test client as customer (customer_id 1): GET /my-tickets | NET-00001 and NET-00003 (Acme Dental) only | 500 KeyError 'company_name' (B137); table cells would also be blank (B138) | Fail |
| T189 | C30 | Retest T188 | Same as T188 | Acme Dental's tickets only | Still 500 KeyError 'company_name' – app.py unchanged (probably not saved). Template: Problem now `ticket.title` ✓, Ref still `ticket.ref` | Fail |
| T190 | C30 | Retest T189 on a throwaway copy (extra test users for Bolton Builders and a company with no tickets) | Log in as each customer, open My tickets | Acme: NET-00001, NET-00003; Bolton: NET-00002; empty company: "You have no tickets yet." | app.py fixed ✓ (login line restored, `session["customer_id"]` in the query). Empty company → message ✓. Acme and Bolton → 500 UndefinedError: `ticket.ticket.ref` (B138) | Fail |
| T191 | C30 | Retest T190: each customer sees only their own tickets (privacy) | Throwaway copy with extra test users for Bolton Builders and a company with no tickets; log in as each, open My tickets | Acme: NET-00001, NET-00003; Bolton: NET-00002 only; empty company: message | Acme: NET-00001 Printer offline (New), NET-00003 New starter… (New). Bolton: NET-00002 Email not syncing (In progress) only. Empty company: "You have no tickets yet." No other company's tickets shown | Pass |
| T192 | C30 | A new request appears in My tickets, newest first | As Acme, send "Wi-Fi drops every hour", then open My tickets | NET-00005 at the top | NET-00005 Wi-Fi drops every hour (New) first, then NET-00001, NET-00003 | Pass |
| T193 | C30 | Job sheet saves to the jobs table | Throwaway copy of the database; as tier3 POST /jobs/2 with work text and 45 minutes | Redirect to My jobs; job 2 saved and completed | 500 – "not enough arguments for format string": three `%s` but only two values (B139) | Fail |
| T194 | C30 | Retest T193: job sheet saves | Throwaway copy; as tier3 POST /jobs/2 with "Replaced the USB cable and reinstalled the drivers", 45 | Redirect with message; only job 2 changed | 302 → /jobs, "Job sheet saved for job 2". Job 2: work_done saved, minutes_spent 45, completed 1. Jobs 1 and 3 unchanged (the WHERE worked) | Pass |
| T195 | C30 | Completed job drops off My jobs | Open My jobs after T194 | Jobs 1 and 3 only | Jobs 1 and 3 | Pass |
| T196 | C30 | Invalid job sheet isn't saved | POST /jobs/3 with "short" and "abc" | Errors shown; job 3 still not completed | 200 with errors; job 3 completed = 0 | Pass |
| T197 | C31 | Scheduler page | Flask test client: GET /scheduler logged out, and as tier1 | Logged out → /login; tier1 → bookings table | 500 both: template not found (B141); logged out wasn't sent to log in (B140) | Fail |
| T198 | C31 | Retest T197: who can open the Scheduler | Flask test client: logged out, then each role | Logged out → /login; customer and admin → 403; tier1–3 and manager → 200 | Logged out → /login ✓, customer and admin → 403 ✓; tier1–3 and manager → 500 TemplateSyntaxError "unknown tag 'endfor'" – the `{% for %}` line was put after `</tbody>`, below the `{% endfor %}` (B143) | Fail |
| T199 | C31 | Retest T198 | Same as T198 | Staff → 200 | Still 500 twice: the `{% for %}` line was moved to just before `</tbody>`, then inside the row after the cells ("'booking' is undefined") (B143) | Fail |
| T200 | C31 | Retest: staff can open the Scheduler | tier1, tier2, tier3, manager | 200 | 200 for all four | Pass |
| T201 | C31 | Scheduler shows the bookings | GET /scheduler as tier1 | Engineer's jobs, in time order, British date, nav highlighted | Daniel Owen 15/12/2026: 09:00–11:00 NET-00004 Carter & Co; 11:30–12:30 NET-00001 Acme Dental; 14:00–15:00 NET-00002 Bolton Builders. "Scheduler" highlighted in the nav | Pass |
| T202 | C31 | Booking form dropdowns come from the database | Flask test client as tier1: GET /scheduler, read both dropdowns | Tickets NET-00001…00004; engineers Daniel Owen and Sam Okafor with their user IDs | Tickets correct ✓. Engineer dropdown has 2 options but both are **blank** – no value and no name (B145). Query matched only because MariaDB ignores capitals by default (B144) | Fail |
| T203 | C31 | Retest T202 | Same as T202 | Daniel Owen and Sam Okafor with IDs | Query fixed ✓ (`'tier2', 'tier3'`). Options still blank – scheduler.html unchanged (probably not saved) | Fail |
| T204 | C31 | Retest T203: engineer dropdown | Same as T202 | Daniel Owen and Sam Okafor with their user IDs | Daniel Owen (value 4), Sam Okafor (value 3) | Pass |
| T205 | C31 | Booking form validation | Throwaway copy; as tier1: empty date/times; end 10:00 before start 12:00; end equal to start | Error each time; nothing saved | "Choose a date, a start time and an end time"; "The end time must be after the start time" (twice); still 3 jobs | Pass |
| T206 | C31 | Clash check (erroneous data) | Daniel already has 09:00–11:00 on 15/12. Try 10:00–12:00 (overlaps the end), 09:30–10:30 (inside it), 08:00–16:00 (covers all his jobs) | "This clashes with another job for this engineer"; nothing saved | Clash message all three times; still 3 jobs | Pass |
| T207 | C31 | Bookings that shouldn't clash (boundary) | Daniel 11:00–11:30 (starts exactly when his 09:00–11:00 ends); Sam 10:00–12:00 (different engineer); Daniel 16/12 10:00–12:00 (different day) | All three saved | All three saved (302 → /scheduler); jobs 3 → 6 | Pass |
| T208 | C31 | Saved bookings appear and the ticket is updated | Open the Scheduler after T207; check ticket NET-00003 | New bookings listed by engineer then time; NET-00003 status Scheduled | Daniel: 09:00–11:00, 11:00–11:30, 11:30–12:30, 14:00–15:00 (15/12), 10:00–12:00 (16/12); Sam: 10:00–12:00. Confirmation messages shown. NET-00003 → Scheduled. Note: the message shows the date as 2026-12-15, not British format (B146) | Pass |
| T209 | C32 | Dashboard key numbers | Flask test client as manager: GET /dashboard; compared with the same counts run directly in MariaDB | Tickets logged 4, Open tickets 4, High priority open 2 | Tickets logged 4 ✓; Open tickets and High priority open **blank** (B147); the query would also give 0 for high priority (B148) | Fail |
| T210 | C32 | Retest T209: dashboard numbers, desktop and phone (automated browser test) | Flask test client as manager; Playwright + Chromium at 1100px and 390px wide (phone) | 4, 4, 2; boxes side by side on desktop and stacked on a phone | Tickets logged 4, Open tickets 4, High priority open 2 (match MariaDB). Desktop: three boxes in a row; phone: stacked one above the other. Screenshots: evidence/T210_dashboard_numbers.png, evidence/T210_dashboard_phone.png | Pass |
| T211 | C32 | Tickets by type chart (automated browser test) | Playwright + Chromium as manager: load the dashboard, read the chart's data from Chart.js, check the file loads and the label, look for JavaScript errors; compared with the same GROUP BY run in MariaDB | Bar chart with one bar per category matching the database; chart file loads; no errors | Bar chart: Printer 1, Network 1, Email 1, Accounts 1 – same as MariaDB; chart.umd.min.js 200; aria-label "Bar chart of tickets by type"; no JavaScript errors. Screenshot: evidence/T211_dashboard_chart.png | Pass |
| T212 | C32 | Chart axis uses whole numbers | Same as T211 after the axis change | Axis shows 0 and 1 only, no decimals | 0 and 1 only; data and label unchanged; no JavaScript errors. Screenshot: evidence/T212_dashboard_chart_whole_numbers.png | Pass |
| T213 | C33 | Menus for every role | Flask test client: Home logged out; customer, tier1, manager, admin | Logged out: Home, Log in. Customer: top menu only, no sidebar. Staff: Home/Settings/Log out on top + staff menu with their pages | Logged out: Home, Log in. Customer: Home, My tickets, Settings, Log out – no sidebar. tier1 sidebar: Ticket queue, Knowledge base, Scheduler, Dashboard. Manager: + My jobs. Admin: Dashboard only | Pass |
| T214 | C33 | Sidebar layout on a computer (automated browser test) | Playwright + Chromium, 1100px wide, as manager (/dashboard), tier1 (/queue) and customer (/my-tickets) | Dark green sidebar on the left, current page underlined in amber, content to its right; chart still works; customer has no sidebar | Sidebar at the left edge, 232px wide, colour rgb(20, 61, 51) = #143D33; current page Dashboard / Ticket queue underlined; main content starts at 232px; chart data unchanged; no JavaScript errors; customer: no sidebar. Screenshots: evidence/T214_sidebar_manager_dashboard.png, T214_sidebar_tier1_queue.png, T214_customer_no_sidebar.png | Pass |
| T215 | C33 | Sidebar on a phone | Same, 390px wide, as tier1 | Sidebar becomes a strip under the header | Strip across the top (full width), links in a row, content below it ✓. But the ticket table is wider than the screen and the header text is cramped (B149). Screenshot: evidence/T215_sidebar_phone.png | Pass (with B149) |
| T216 | C34 | Tables as cards on a phone (automated browser test) | Playwright + Chromium at 390px (phone) and 1100px: Ticket queue (tier1), My jobs (tier3), Scheduler (tier1), My tickets (customer); read each card's labels and the page width | Phone: cards with a label per value, page no wider than the screen. Computer: normal table | Labels show on My jobs, Scheduler, My tickets ✓; computer still a table ✓. Page 409–510px wide on a 390px phone (B150). Queue: first cell shows `class="nowrap" data-label="Ref">` as text and the priority label says "Badge" (B151) | Fail |
| T217 | C34 | Retest after box-sizing and header wrap | Same | Page width 390 | 390 on all four pages ✓; but the cards run together because the table itself is white | Fail |
| T218 | C34 | Retest after see-through table background | Same | Separate white cards; nothing scrolls sideways; computer unchanged | Separate cards ✓, 390px wide ✓, computer still a table ✓. Queue still shows the B151 mistakes. Screenshots: evidence/T218_cards_queue.png, T218_cards_jobs.png, T218_cards_scheduler.png, T218_cards_my-tickets.png | Pass (except queue, B151) |
| T219 | C34 | Retest T218: Ticket queue cards | Same, Ticket queue at 390px and 1100px | Ref and Priority labelled correctly; no stray text | REF NET-00004 … PRIORITY High (badge) … TIER 3; no stray text; 390px wide; still a table on a computer. Screenshot: evidence/T219_cards_queue.png | Pass |
| T220 | C35 | Both questions required, and only allowed answers accepted | Throwaway copy; as customer send a valid title and description with no choices; then with category "Hacked" and can_work "Maybe" (values not on the form) | Both messages; nothing saved; typed text kept | "Choose what the problem is about" and "Tell us if you can still work" both times; title kept | Pass |
| T221 | C35 | Choices kept when the form has other errors | Category Email, can work No, title "Hi" | Email and No still ticked | Both still ticked | Pass |
| T222 | C35 | Priority and deadline worked out correctly | Three valid requests answering No, Slowly, Yes | High / 4 hours, Medium / 8 hours, Low / 24 hours | NET-00005 High due in 4.0 h; NET-00006 Medium 8.0 h; NET-00007 Low 24.0 h; category Printer saved | Pass |
| T223 | C35 | New tickets sorted by deadline in the queue (retest B136) | tier1 opens the Ticket queue after T222 | New tickets in deadline order, not all at the top | NET-00005 (4 h), NET-00006 (8 h), NET-00004 (15/12 12:00), NET-00001 (13:00), NET-00007 (24 h), NET-00002, NET-00003 | Pass |
| T224 | C35 | Questions work with the keyboard (automated browser test) | Playwright: Tab to the first question, press the right arrow | Tab reaches the choices; arrow moves the choice; legends present; no errors | Tab reaches "Printer"; right arrow selects "Email"; legends "What is the problem about?" and "Can you still work?"; no JavaScript errors. Screenshot: evidence/T224_new_request_questions.png | Pass |
| T225 | C36 | Log in is refused while an account is locked | Flask test client on a throwaway copy of the database (servicehub_test, built from schema.sql + seed.sql, temporary test password, dropped afterwards): log in with right and wrong passwords when not locked, with `locked_until` 15 minutes ahead, and with it 1 minute in the past; also an unknown email and a second account | Not locked: works as before. Locked: "Too many wrong passwords. Try again in 15 minutes." even with the right password. Lock in the past: can log in. Other accounts not affected | Not locked, unknown email and second account all correct. Any account with a lock time crashed: TypeError, '>' not supported between datetime and int (B153). schema.sql has no `locked_until` column (B154) | Fail |
| T226 | C36 | Retest T225 | Same as T225 | As T225 | schema.sql creates the column ✓. Not locked: right password logs in, wrong password and unknown email give "Incorrect email or password" ✓. Locked: right and wrong passwords both give "Too many wrong passwords. Try again in 15 minutes." ✓. Second account logs in ✓. Lock that ended 1 minute ago: logs in ✓ | Pass |
| T227 | C36 | Account locks on the 5th wrong password (boundary test) | Flask test client on a throwaway database as T225: 5 wrong passwords in a row on tier2, then the right one, then another wrong one; end the lock and try again; a second account; a password under 12 characters; an unknown email 6 times | Tries 1–4: "Incorrect email or password", count 1–4. Try 5: locked for 15 minutes. Right password refused while locked; more wrong tries don't make the lock longer; other accounts fine; a too-short password isn't counted | Exactly as expected: count 1, 2, 3, 4, then locked for 15.0 minutes with the count back to 0; right password refused; lock time unchanged by another try; manager logs in; after the lock ends a wrong try counts from 1; short password not counted; unknown email always "Incorrect email or password" | Pass |
| T228 | C36 | A correct log in resets the count | Same set-up: 4 wrong passwords on tier3, the right one, then 4 more wrong ones | Count goes back to 0 after the correct log in, so 4 more wrong tries don't lock the account | Count stayed at 4 after the correct log in, so the very next wrong password locked the account (B155) | Fail |
| T229 | C36 | Retest T228, and all of T225–T227 again | Same as T225, T227 and T228 | As T225, T227 and T228 | After 4 wrong passwords the correct log in puts the count back to 0; 4 more wrong tries give count 4 and no lock ✓. All earlier results the same ✓ | Pass |
| T230 | C36 | Lock-out in the browser (automated browser test) | Playwright + Chromium on a throwaway database: 5 wrong passwords for tier2@netheret.com, then the right one (temporary test password) | Tries 1–4 "Incorrect email or password", try 5 and the right password "Too many wrong passwords. Try again in 15 minutes.", read out by screen readers | As expected; the message has `role="alert"`; no JavaScript errors. Screenshot: evidence/T230_account_locked.png | Pass |
| T231 | C37 | Logo and skip link (automated browser test) | Playwright + Chromium on a throwaway database, logged in as manager (temporary test password): open 5 pages and look for the logo, skip link and `id="main"`; on /knowledge-base press Tab, then Enter | Logo on every page; Tab shows "Skip to main content" at the top left; Enter moves to the main content on the same page | Logo, skip link and `id="main"` on all 5 pages ✓; logo a 30×30px dark green square with a white N, hidden from screen readers ✓; no sideways scrolling ✓. Tab reaches the skip link first ✓ but it stays off the screen, 100px above the top (B157). Enter leaves the page for /main, which is a 404 (B156) | Fail |
| T232 | C37 | Retest T231, plus high contrast, larger text and phone width | Same as T231, then Tab once more after Enter; turn on High contrast and Larger text; 375px wide screen | As T231; the next Tab lands in the main content; logo readable in every setting; no sideways scrolling | Tab: link appears 8px from the top with an amber outline ✓. Enter: stays on the page (#main) and the next Tab goes to the search box, past both menus ✓; link hides again ✓. High contrast: white N still clear on the black header ✓. Larger text: logo grows from 30px to 40px ✓. Phone: logo and name fit, no sideways scrolling ✓. No JavaScript errors. Screenshots: evidence/T232_skip_link.png, evidence/T232_logo_phone.png. Noticed: on a phone the knowledge base Search button sticks out about 13px past the article boxes (B158, minor, from C34) | Pass |
| T233 | C38 | Ticket page: who can open it, and what it shows | Flask test client on a throwaway database: GET /tickets/1 logged out and as each of the 6 roles; open all 4 sample tickets, with NET-00003 changed to have nobody assigned; /tickets/999, /tickets/0, /tickets/abc; a ticket with HTML typed in its title and description | Logged out → /login; customer and admin 403; tier1–3 and manager 200; all details correct; "Nobody yet" when unassigned; 404 for tickets that don't exist; typed HTML shown as plain text | Exactly as expected, including all 8 details on each ticket and "Nobody yet" on NET-00003 (the LEFT JOIN works) | Pass |
| T234 | C38 | Open a ticket from the queue, and a ticket with no deadline | Same set-up: GET /queue as tier1; GET a ticket whose `sla_due_at` is empty | Queue shows 4 refs as links to /tickets/1–4; the page opens without a deadline | Queue crashed: UndefinedError, 'dict object' has no attribute 'ticket_id' (B159). Ticket with no deadline crashed: 'None' has no attribute 'strftime' (B160) | Fail |
| T235 | C38 | Retest T233 and T234 | Same set-up: Flask test client on a throwaway database; every role, all 4 tickets, an unassigned ticket, a ticket with no deadline, addresses that don't exist, typed HTML | As T233 and T234 | Queue opens with links to all 4 tickets ✓. Ticket with no deadline opens ✓. Logged out → /login; customer and admin 403; tier1–3 and manager 200 ✓. All 8 details correct on every ticket; "Nobody yet" when unassigned ✓. /tickets/999, /tickets/0 and /tickets/abc give 404 ✓. Typed HTML shown as plain text ✓ | Pass |
| T236 | C38 | Open a ticket in a real browser | Playwright + Chromium on the throwaway database: log in as tier1, click NET-00001 in the queue, click the back link; 375px wide screen | Ticket page opens, back link returns to the queue, no sideways scrolling | Lands on /queue after log in; NET-00001 opens /tickets/1; back link returns to /queue; no sideways scrolling at 375px; no JavaScript errors. Screenshot: evidence/T236_ticket_page.png | Pass |
| T237 | C38 | Change a ticket's status | Flask test client on a throwaway database: POST each status to /tickets/1 logged out and as each of the 6 roles; wrong, empty, missing and 300-character statuses; a ticket that doesn't exist | Logged out → /login; customer and admin 403; tier1–3 and manager can save all 5 statuses; wrong values refused with a message; 404 for a missing ticket | Who can use it is right, wrong values are refused and the missing ticket gives 404 ✓. But every correct status is refused too, with "Choose a status from the list" (B161), and the dropdown has no options (B162). Nothing was saved | Fail |
| T238 | C38 | Retest T237, plus the resolved time | Same set-up as T237; also Resolved → Closed → New, and check the other tickets | As T237; resolved time set when Resolved, kept when Closed, cleared when reopened; other tickets unchanged | Dropdown has all 5 statuses and starts on the current one ✓. tier1–3 and manager can save ✓. Resolved time set, kept and cleared correctly ✓. Wrong, empty, missing and 300-character statuses refused with "Choose a status from the list" and nothing saved ✓. Logged out → /login; customer and admin 403; missing ticket 404 ✓. Other tickets unchanged ✓ | Pass |
| T239 | C38 | Change a status in a real browser with the keyboard only | Playwright + Chromium on the throwaway database as tier1: open NET-00001, Down arrow in the dropdown, Tab, Enter; refresh; 375px wide screen; back link | Status saved with a message; message gone after a refresh; queue shows the new status; no sideways scrolling | "NET-00001 is now In progress"; page and queue both show In progress; message gone after a refresh; no sideways scrolling; no JavaScript errors. Screenshot: evidence/T239_status_saved.png. Noticed: the dropdown is only 19px tall and in a different font (B163) | Pass |
| T240 | C38 | Assign a ticket to me | Flask test client on a throwaway database, logging in for real: POST /tickets/3/assign logged out and as each of the 6 roles; press it twice; a ticket that doesn't exist; open the address with GET; run T238 again | Logged out → /login; customer and admin 403 and nothing saved; tier1–3 and manager become the assigned person; button gone when it's yours; 404 for a missing ticket; GET refused | Exactly as expected: each staff role's own name shows in "Assigned to" with the message "NET-00003 is now assigned to you"; button there before and gone after ✓. Pressing twice is fine ✓. Missing ticket 404; GET 405 ✓. Changing the status still works (T238 passes again) ✓ | Pass |
| T241 | C38 | Assign to me in a real browser, and dropdown size | Playwright + Chromium on the throwaway database as tier1: open NET-00002 (belongs to Sam Okafor), press the button with Enter; measure the dropdowns here and on the scheduler; 375px wide screen | Name changes to Priya Shah, button goes; dropdowns at least 24px tall in the site's font; no sideways scrolling | Sam Okafor → Priya Shah with the message, button gone ✓. Dropdowns now 39px tall (were 19px) in Lexend on both pages ✓. No sideways scrolling; no JavaScript errors ✓. Screenshot: evidence/T241_assign_to_me.png | Pass |
| T242 | C38 | Escalate a ticket to the next tier | Flask test client and Chromium on a throwaway database, logging in for real: open and send the escalate form logged out and as each of the 6 roles; reasons of 0, 5, 9, 501 characters and only spaces; a good reason; a tier 3 ticket; a missing ticket; run T238 and T240 again | Logged out → /login; customer and admin 403; staff can open it; bad reasons refused with the text kept; a good reason moves the ticket up one tier, sets "Nobody yet" and saves the reason; 404 for tier 3 and missing tickets | Who can use it is right and bad reasons are refused ✓. Every tier 1 and tier 2 ticket page crashes: BuildError, 'esalate_ticket' (B164), so T238 and T240 fail now too. Good reasons are refused (B165). The page offers tier 3 for a tier 1 ticket (B166). The text box shows the error, or "None", instead of the reason (B167). Nothing was saved | Fail |
| T243 | C38 | Retest T242, in a real browser as well | Same set-up as T242, plus: 500-character reason; HTML typed in the reason; double-click on the button; send the form with the keyboard; 375px wide screen | As T242; one double-click moves the ticket up one tier only; no sideways scrolling | NET-00001 goes from tier 1 to 2, shows "Nobody yet" and "NET-00001 has been escalated to tier 2", and the reason is saved as a staff-only note by tier1 ✓. Tier 2 → 3 works; tier 3 has no link and gives 404 ✓. Bad reasons refused, with the text kept and nothing saved ✓. Logged out → /login; customer and admin 403; missing ticket 404 ✓. HTML shown as text ✓. Double-click: up one tier only ✓. Other tickets unchanged ✓. No sideways scrolling; no JavaScript errors ✓. Screenshots: evidence/T243_escalate_error.png, evidence/T243_escalated.png | Pass |
| T244 | C38 | Run T238 and T240 again after the fixes | Flask test client on a throwaway database: change status and assign to me | Both pass again | Both pass: all statuses save, wrong ones are refused, and each staff role can assign a ticket to themselves | Pass |
| T245 | C38 | Ticket history | Flask test client on a throwaway database, logging in for real: open a ticket with no history; change its status, escalate it and assign it; run T238, T240 and T243 again | "No changes yet." at first; then one line for each change, newest first, with the name, date and time | Ticket pages open ✓. Assigning (T240) and escalating (T243) still work ✓. Changing to any correct status crashes: NameError, name 'status' is not defined (B168). The status isn't saved. The crash also left the database connection open with the ticket locked, so the next change to it had to wait and the test had to be stopped | Fail |
| T246 | C38 | Retest T245, in a real browser as well | Same set-up as T245, plus: a wrong status and a too-short reason; HTML and a 150-character web address typed in the reason; 375px wide screen | "No changes yet." at first; one line for each change, newest first; nothing added when a change is refused; no sideways scrolling | Status change, escalation and assigning each add one line with the right name, date and time, newest first ✓. Refused changes add nothing ✓. A ticket nobody has changed still says "No changes yet" ✓. HTML shown as text ✓. The long web address wraps; no sideways scrolling; no JavaScript errors ✓. Screenshot: evidence/T246_ticket_history.png | Pass |
| T247 | C38 | Run every ticket page test again now that it's finished | Flask test client on a throwaway database: T235, T238, T240 and T243 again | All pass | All pass: who can open each page, the details, the queue links, changing the status, assigning and escalating | Pass |
| T248 | C39 | Customer sends a new request | Flask test client on a throwaway database as the customer: Printer / No / "Printer is jammed" / a 44-character description | Saved as NET-00005 with High priority; back to My tickets with a message | Crashed: NameError, name '____' is not defined (B169). Nothing was saved. Found by reading app.py. It had been broken since C36, because the tests after C36 didn't send a new request | Fail |
| T249 | C39 | Retest T248, and the guide page | Flask test client on a throwaway database, logging in for real: send a new request; open the guide logged out and as each of the 6 roles; steps 1, 2, 4, 0, -1, 5, "abc" and empty; a missing article; an unapproved article; HTML in a step | Request saved. Logged out → /login; customer and admin 403; tier1–3 and manager see the right step; 404 for steps and articles that don't exist or aren't approved | New request saved as NET-00005, High priority ✓. All 3 articles have 4 steps and a link in the knowledge base ✓. Roles correct ✓. Steps 1, 2 and 4 show the right text; 0, -1 and 5 give 404; "abc" and empty show step 1 ✓. Missing and unapproved articles 404 ✓. HTML shown as text ✓. Also checked that my own database has the new steps ✓ | Pass |
| T250 | C39 | Guide page in a real browser | Playwright + Chromium on the throwaway database as tier1: Knowledge base → Start the guide: Printer shows offline; then ?step=2; 375px wide screen | Step 1, then step 2; no sideways scrolling | "Step 1 of 4" and "Step 2 of 4" with the right text; no sideways scrolling on the guide or the knowledge base; no JavaScript errors. Screenshot: evidence/T250_guide_step.png | Pass |
| T251 | C39 | "Did this fix it?" buttons | Playwright + Chromium on a throwaway database as tier1, keyboard only: press No on all 4 steps of "Printer shows offline", then press Yes; 375px wide screen; run T249 again | No goes through steps 2, 3 and 4, then "None of the steps worked"; Yes shows "Problem fixed" | No works on every step and ends on "None of the steps worked" ✓. Last button says "No, still broken" ✓. Buttons 39px tall with the green focus outline; no sideways scrolling; T249 passes again ✓. Yes goes back to step 1 instead of "Problem fixed" (B170) | Fail |
| T252 | C39 | Retest T251 | Same set-up as T251, and T249 again | As T251 | Yes shows "Problem fixed" ✓. No goes through all 4 steps to "None of the steps worked" ✓. Works with the keyboard; buttons 39px tall with a clear focus outline; no sideways scrolling; no JavaScript errors ✓. T249 passes again ✓. Screenshot: evidence/T252_guide_yes_no.png | Pass |
| T253 | C39 | Guides on the ticket page | Flask test client on a throwaway database as tier1, and Chromium: open all 4 tickets and a missing one; an unapproved article; two articles in one category; run the tests for the ticket page, status, assign, escalate, history and guides again | NET-00001 to NET-00003 each show the matching guide; NET-00004 (Network) shows none; all the older tests still pass | Every ticket page crashes when it's opened: TypeError, the view function for 'ticket_details' did not return a valid response (B171). Missing ticket still 404 ✓. Saving a status, assigning and escalating still save ✓. The guide pages still work ✓. My own database has the new category ✓ | Fail |
| T254 | C39 | Retest T253 | Same set-up as T253, with all the older ticket and guide tests again | As T253 | NET-00001 shows "Printer shows offline", NET-00002 "Email not syncing on phone", NET-00003 "Reset a user's password"; NET-00004 shows no section ✓. Each link opens its guide ✓. Unapproved articles hidden; two articles in one category both show; HTML shown as text ✓. Missing ticket 404 ✓. Ticket page, status, assign, escalate, history, guide and new request tests all pass ✓ | Pass |
| T255 | C39 | Guides on the ticket page in a real browser | Playwright + Chromium on the throwaway database as tier1: open NET-00001, click the guide, then open NET-00004; 375px wide screen | Link opens the guide at step 1; no section on NET-00004; no sideways scrolling | As expected; no JavaScript errors. The first try failed because the test script clicked the ticket's description, which has the same words; the script was changed to click the link. Screenshot: evidence/T255_ticket_guides.png | Pass |
| T256 | C40 | Start the app with the project's own Python (venv) | `venv/Scripts/python`, load app.py | The app starts | ModuleNotFoundError: No module named 'flask_wtf' (B172) | Fail |
| T257 | C40 | All 7 forms with no token, a wrong token, someone else's token and the right token | Flask test client on a throwaway database, logging in for real as customer, tier1, tier2 and tier3. Run in a separate environment with Flask-WTF, because of B172. All the older ticket, guide and new request tests run again with the check turned off | Only the right token is accepted; the others give the "Please try again" page and save nothing | No token, a wrong token and someone else's token all give 400 and nothing is saved ✓. All 7 forms work with the right token ✓. Every form has a token ✓. The older tests give the same results as before ✓ | Pass |
| T258 | C40 | Use every form in a real browser, and send one from another page | Playwright + Chromium on the throwaway database, in the same separate environment: log in, new request, assign, status, escalate, scheduler and job sheet; then a fake "Win a prize" form that tries to close NET-00001 | All 7 forms work as normal; the fake form is refused | All 7 forms work with their usual messages ✓. The fake form shows "Please try again" and the ticket isn't closed ✓. Screenshot: evidence/T258_form_refused.png | Pass |
| T259 | C40 | Run T256 to T258 again with the project's own venv | Same as T256, T257 and T258, after installing Flask-WTF 1.3.0 | The app starts; same results as T257 and T258 | The app starts ✓. No token, a wrong token and someone else's token are all refused and nothing is saved ✓. All 7 forms work, with the test client and in Chromium ✓. The fake form is refused ✓. Older ticket, guide and new request tests pass ✓ | Pass |
| T260 | C41 | Start the app with the key in `.env` | Project's venv on a throwaway database; check the `.env` file without displaying the key | The app starts and uses the key from `.env`; the key isn't in app.py or on GitHub | `.env` has a 64-character key and git ignores it ✓. The key isn't in app.py ✓. The app doesn't start: TypeError, 'module' object is not callable (B173) | Fail |
| T261 | C41 | Retest T260, and passwords with spaces | Project's venv on a throwaway database: log in with the normal password, the same one with spaces added, an email with spaces, a password that really has spaces, 11 characters and empty; then every form with and without its token, and all the older ticket, guide and new request tests | The app uses the key from `.env`; spaces in a password count; spaces around an email don't; nothing else changes | 64-character key read from `.env`, not in app.py, never in a commit ✓. A password with real spaces works, and the same one without them is refused ✓. Spaces around the email are still ignored ✓. 11 characters and empty are refused ✓. All forms and older tests pass ✓. `.env.example` has only the example text ✓ | Pass |
| T262 | C41 | Password check in a real browser | Playwright + Chromium: 11 characters; 12 characters made of a word with spaces around it; the right password | 11 refused by the page; 12 sent to the server; the right one logs in | 11: "Your password must be at least 12 characters". 12 with spaces: sent, then "Incorrect email or password". Right password: ticket queue | Pass |
| T263 | C42 | Open a page without the right role | Flask test client on a throwaway database, logging in for real as each of the 6 roles; open /access-log, then /queue as the customer and /jobs as tier1 | 403 page shown and one row saved each time; manager and admin can open the Security log | The table is in my own database ✓. The 403 page crashes: 'Connection' object has no attribute 'fetchall' (B175). Nothing is saved, and the open connection left the database locked, so the rest of the test couldn't run | Fail |
| T264 | C42 | Retest T263, and run every older test | Flask test client on a throwaway database: /access-log as each of the 6 roles and logged out; /queue as the customer, /jobs as tier1, a POST as admin; an allowed page and a 404; HTML in a path; more than 100 records; then the CSRF, ticket, guide and new request tests | Only the manager and admin can open it or see the link; each refused page is saved with the right name; nothing else is saved; newest 100 shown | As expected for every role ✓. 7 refused pages saved with the right names and paths, newest first ✓. Allowed pages, 404s and logged-out visitors add nothing ✓. HTML shown as text ✓. 116 saved, 100 shown ✓. All older tests pass ✓ | Pass |
| T265 | C42 | Security log in a real browser | Playwright + Chromium on the throwaway database: tier1 opens /jobs, customer opens /queue, admin opens /scheduler; then the manager clicks Security log; 375px wide screen | "Access denied" three times, then three rows, newest first | As expected; menu link marked as the current page; no sideways scrolling. Screenshot: evidence/T265_security_log.png | Pass |
| T266 | C43 | Booking message shows a UK date | Playwright + Chromium on a throwaway database as tier1: book an engineer for 11/01/2027, 09:00 to 10:00 | "Engineer booked for 11/01/2027 09:00–10:00" | As expected | Pass |
| T267 | C43 | Search button on phones, and the error page | Chromium at 320, 375, 700, 701 and 1280px wide; then delete the throwaway database while the app is running and open /queue | Button never goes past the articles; no sideways scrolling; "Something went wrong" with status 500 and no code shown | Button stays inside at every width ✓. Error page shown with status 500 and the phone number, with no code or database details; the home page still works ✓. Screenshots: evidence/T267_search_phone.png, evidence/T267_error_page.png | Pass |
| T268 | C43 | Run every older test again, and check debug mode | Security log, CSRF, secret key, ticket, guide and new request tests on the throwaway database; read the settings without displaying the key | All pass; debug mode on for my PC | All pass ✓. Debug mode is off, because `.env` has no `FLASK_DEBUG` line (B176). The app still works | Pass, with B176 to fix |
| T269 | C44 | Red borders on every form | Playwright + Chromium on a throwaway database: send the log in and new request forms empty, then with one field fixed; a short escalation reason; an incomplete job sheet | Only the wrong fields get a red border, and it goes when the field is fixed; no JavaScript errors | Errors sent back by the server get a red border on log in, escalate and the job sheet ✓. When the log in or new request form is sent, JavaScript stops with "____ is not defined" (B177), so the browser's own check no longer stops the form. The server still refuses it | Fail |
| T270 | C44 | Retest T269, and send every form properly | Same set-up as T269; then T258 and T262 again (all 7 forms and the password check in Chromium) | As T269; correct forms still send | No red borders when a page first opens ✓. Empty log in and new request forms: every wrong text field goes red, the form isn't sent and the cursor jumps to the first one ✓. A fixed field loses its red border ✓. Escalate and job sheet errors from the server go red ✓. All 7 forms still send; no JavaScript errors ✓. Screenshot: evidence/T270_red_borders.png | Pass |
| T271 | C45 | Run the first automated tests | `venv\Scripts\python -m pytest -v` with XAMPP MySQL on. Then on a separate copy with the set-up file renamed, to see what the blanks do | 4 passed | Project: 4 errors, "fixture 'login' not found", because the set-up file is called `confest.py` (B178). Copy: lock-out test passed ✓; tier 1 test failed, got `/queue` not `/dashboard` (B179); wrong password test failed, page says "Incorrect email or password" (B180); customer test failed, got 403 not 1 (B181). `servicehub_test` deleted afterwards; real database not touched | Fail |
| T272 | C45 | Retest T271 after the fixes | `venv\Scripts\python -m pytest -v` on the project with XAMPP MySQL on; then list the databases | 4 passed; only `servicehub` left | 4 passed in 1.66s ✓. Only `servicehub` is left, so the test database was deleted ✓ | Pass |
| T273 | C45 | Ticket tests with pytest | First on a separate copy: run test_tickets.py, then break three things in app.py on purpose (escalate +2 tiers, reasons of 1 character allowed, assign always saves user 2). Then on the project: `venv\Scripts\python -m pytest -v` with XAMPP MySQL on | Copy: the 3 broken things make 3 tests fail. Project: 12 passed; only `servicehub` left | Copy: 3 failed as they should ✓. Project: 12 passed in 3.93s ✓. Only `servicehub` left ✓ | Pass |
| T274 | C45 | New request, guide, scheduler and security log tests with pytest | First on a separate copy: run test_pages.py, then break four things in app.py on purpose ("No" gives Low priority, guide allows 5 extra steps, clashes ignored, 403s not saved). Then on the project: `venv\Scripts\python -m pytest -v` with XAMPP MySQL on | Copy: the broken things make tests fail. Project: 20 passed; only `servicehub` left | Copy: 5 failed as they should ✓. Project: 20 passed in 6.16s ✓. Only `servicehub` left ✓ | Pass |
| T275 | C46 | Connections closed after a crash | pytest on the project; then on a copy of my app.py pointed at the throwaway database: log in as tier1, send the scheduler form with ticket 999 (crashes), visit 8 pages and check every connection is closed; then log in on its own | 20 passed; the crash shows the error page and leaves no connection open; log in works | pytest: 20 passed, but only because the tests replace `get_db()` (B185). Copy: every page that uses the database crashes with "name 'db' is not defined", including log in (B183, B184) | Fail |
| T276 | C46 | Retest T275 | Same as T275 after fixing lines 24 and 32 | As T275 | pytest: 20 passed ✓. Copy of my app.py with the real `get_db()`: log in works ✓; the scheduler crash shows "Something went wrong" (500) and its connection is closed ✓; after 8 normal pages and forms, every connection is closed ✓. Only `servicehub` left ✓ | Pass |
| T277 | C45 | Tests now use the real `get_db()` (B185) | pytest on the project with the new conftest.py; count the rows in the real database before and after; then on a copy, put the B183 mistake (`conections`) back and run pytest again | 20 passed; real database unchanged; the copy fails | 20 passed in 6.46s ✓. Real database the same before and after (4 tickets, 0 updates, 3 jobs, 0 security log rows, same statuses) ✓. Copy with the mistake: 20 failed ✓. Only `servicehub` left ✓ | Pass |
| T278 | C47 | Scheduler checks the ticket and the engineer | Read the code, then pytest on the project with XAMPP MySQL on | 21 passed | Reading the code: `and` is used instead of `or` (B187) and the new test expects 0 jobs instead of 3 (B188). pytest didn't finish: MySQL (MariaDB 10.4.32) got stuck deleting the test database for over 5 minutes. No other connection was open and the MySQL status shows it waiting for its own disk write, so it isn't caused by my code. Stopped the run; run it again after restarting MySQL | Not finished |
| T279 | C47 | Retest T278 after restarting MySQL | pytest on the project; then on a copy send the scheduler form with ticket 999, with engineer 999, and with the customer (user 1) as the engineer; count the rows in the real database before and after | 21 passed; all three refused and nothing booked; real database unchanged | 21 passed in 7.08s ✓. All three refused, still 3 jobs ✓. Real database the same before and after ✓. MySQL didn't freeze again and only `servicehub` is left ✓ | Pass |
| T280 | C48 | Radio buttons checked in the browser | Playwright + Chromium on the throwaway database, as a customer: send the form empty, then fix one field at a time, then send it complete; look at the screenshot | 4 messages and 4 red borders, form not sent, cursor on the first problem each time; the complete form sends once | As expected ✓. The first screenshot showed the red line going through the question text (B189); fixed and tested again ✓. Screenshot: evidence/T280_radio_errors.png | Pass |
| T281 | C49 | Menu button on phones | Chromium as manager at 320, 375, 700, 701 and 1280px wide, and as customer at 375px: open, close, Enter, Tab, Escape, follow a link; larger text, high contrast and dyslexia font at 320px; JavaScript off | Button only up to 700px; every link shows when open; no sideways scrolling; links at least 40px high; menus always show without JavaScript | As expected at every width ✓. No JavaScript errors ✓. Screenshots: evidence/T281_phone_menu_closed.png, evidence/T281_phone_menu_open.png | Pass |
| T282 | C50 | Adding comments changed nothing else | Script that removes the comments and compares 31 files with the versions from before; then pytest, T270, T280 and T281 again; look for comments in the pages sent to the browser; count the rows in the real database before and after | No code changes; every test still passes; no template comments in the pages; real database unchanged | 31 files compared, 0 with code changes ✓. 21 passed in 6.59s ✓. T270, T280 and T281 pass again ✓. No template comments in the home, log in and 404 pages ✓. Real database the same ✓ | Pass |
| T283 | C51, C52 | New automated tests, before the features are built | Add 6 tests to tests/test_pages.py, then run pytest on the old code | The tests for the two missing features fail. The two security tests already pass, because nobody else can open these pages yet | 4 failed, 23 passed: staff can't use the form (2 tests), tier 2 can't open My jobs, and the manager's list has no engineer names. The two security tests pass ✓. Real database not changed ✓ | Fail (expected) |
| T284 | C51 | Retest T283 after building the staff form | pytest on the project | The request tests pass. Only the two job tests still fail | 25 passed, 2 failed (the job tests, not built yet) ✓ | Pass |
| T285 | C52 | Retest T283 after building both features | pytest on the project; count the rows in the real database before and after | 27 passed; real database not changed | 27 passed in 8.76s ✓. Real database the same: 4 tickets, 0 updates, 3 jobs, 0 security log rows ✓ | Pass |
| T286 | C51, C52 | Do the new tests catch real mistakes? | On a copy, break app.py in 6 ways, one at a time: customer number taken from the form for everyone; made-up customers accepted; no history line; engineers see every job; manager sees only their own; engineers can open any job | Each mistake makes at least one test fail. With no mistakes, 27 pass | All 6 mistakes were caught by the test written for them ✓. With no mistakes, 27 passed ✓ | Pass |
| T287 | C51 | Staff log a request in a real browser | Playwright + Chromium on the throwaway database: the link and page for all 6 roles and logged out; send the form empty, then fix it; fill it in with only the keyboard; log one for Acme Dental, then log in as that customer; JavaScript off; 320, 375 and 700px wide; larger text, high contrast and dyslexia font | Tier 1 to 3 and managers can use it, admin gets 403. 5 messages and red borders, form not sent, cursor on the customer list. The new ticket opens, with the right customer and priority, and the history says who logged it. The customer sees their own request but not other companies' | As expected ✓. On the first run two checks failed because my test script looked at the page before it had loaded; script corrected. The run also showed the thin outline on lists (B191), fixed and tested again ✓. Screenshots: evidence/T287_staff_request_form.png, evidence/T287_staff_request_errors.png, evidence/T287_staff_request_logged.png | Pass |
| T288 | C52 | My jobs in a real browser | Playwright + Chromium on the throwaway database: tier 1 books the tier 2 engineer for 11/01/2027, 09:00 to 10:30; open the jobs page as tier 2, tier 3 and the manager; open the brief and its ticket link; type the address of someone else's job; save the job sheet; phone widths and accessibility settings as T287 | Tier 2 sees only job 4, tier 3 only jobs 1 to 3, the manager all 4 with names. Someone else's job gives 403 and is recorded. The list is empty after the job sheet is saved. No sideways scrolling | As expected ✓. "Access denied" for /jobs/1 as tier 2 and /jobs/4 as tier 3, and it's in the security log ✓. A missing job is still a 404 ✓. No JavaScript errors ✓. Screenshots: evidence/T288_my_jobs_tier2.png, evidence/T288_job_brief_tier2.png, evidence/T288_all_jobs_manager.png, evidence/T288_all_jobs_phone.png | Pass |
| T289 | C51, C52 | Nothing else has broken | Run 10 older test scripts (ticket page, status, assign, escalate, history, guides, ticket guides, CSRF, secret key, security log) on the code from before and on the new code, and compare the results; then T270, T280 and T281 again, and pytest | The same results before and after; everything passes; real database not changed | All 10 gave the same results, apart from one clock time ✓. T270, T280 and T281 pass ✓ (the T280 and T281 scripts were updated for the new message and the extra menu link). 27 passed in 8.51s ✓. Real database the same, and only `servicehub` is left ✓ | Pass |
| T290 | C53 | Speed with the amount of data in my proposal | Throwaway database with 200 customers, 1,000 tickets, 300 visits and 50 staff. Open all 16 pages 5 times each in Chromium. Then 10 staff open 6 pages each, one at a time, and 50 staff open 4 pages each with 1 to 3 seconds between pages | Every page loads in under 2 seconds, and 95% of the server's answers take under 500 ms (the targets in my proposal) | Slowest page 136 ms, the ticket queue ✓. One at a time: 95% under 32 ms ✓. 50 staff working: 95% under 40 ms ✓. Everything ran on one PC, so a real network would add some time. Results: evidence/T290_speed_results.txt | Pass |
| T291 | C53 | 50 staff open the same page at the same moment | The same data. 50 requests at once for a ticket, the knowledge base, the request form and the ticket queue | 95% of answers under 500 ms | Ticket 362 ms ✓, knowledge base 343 ms ✓, request form 384 ms ✓. **Ticket queue 884 ms**, because it lists all 1,000 tickets on one page (B195). Nothing failed or crashed | Fail |
| T292 | C52 | The main jobs in other browsers | Playwright with Firefox 162.0 and WebKit 27.2 (the engine in Safari). 73 checks each: log in, staff request, assign, book a visit, job sheet, guide, chart, settings, Menu button, and 14 pages at 320, 375, 768 and 1280px | Everything works and fits | 72 of 73 in both. All jobs was 36px too wide at 768px (B192). Screenshot: evidence/T292_all_jobs_tablet_before.png | Fail |
| T293 | C52 | Find every width that is too narrow | Chromium: all 17 pages at 23 widths from 320 to 1400px, with no setting, larger text, the dyslexia font and high contrast (68 combinations) | No page needs sideways scrolling | 25 combinations were too wide somewhere between 701 and 1000px: All jobs and My jobs (B192), the dashboard chart after the window got narrower (B193), and tables and the customer menu with larger text or the dyslexia font (B194). The knowledge base was also 16px too wide at 320px with the dyslexia font | Fail |
| T294 | C53 | Retest T293 after the tablet layout fix | The same 17 pages, 23 widths and 4 settings | No page needs sideways scrolling, and nothing is cut off | None do ✓. At 1024px with larger text or the dyslexia font, the All jobs table scrolls inside the page, which is allowed for tables ✓. Screenshot: evidence/T294_all_jobs_tablet_after.png | Pass |
| T295 | C53 | Retest T292 in three browsers | The same 73 checks in Firefox 162.0, WebKit 27.2 and Chromium 160 (the engine in Chrome and Edge) | Everything works and fits | 73 of 73 in all three ✓. No JavaScript errors ✓. Screenshot: evidence/T295_firefox_and_safari_engine.png. Not tested on a real iPhone, iPad or Android device | Pass |
| T296 | C53 | Nothing else has broken | pytest, then the menu, radio button, staff request and My jobs browser tests again (T280, T281, T287, T288); count the rows in the real database | Everything passes; real database not changed | 27 passed in 8.61s ✓. All the browser tests pass ✓ (the menu test now checks 1000 and 1001px instead of 700 and 701). Real database the same ✓ | Pass |
| T297 | C53 | Final check against my requirements | Compare the 21 functional requirements in my Task 1 proposal with the finished code | Every high priority requirement (FR01 to FR12) works, at least in its main form, and the gaps are written down | Met: 6 (FR02, FR06, FR07, FR08, FR10, FR12). Partly met: 9 (FR01, FR03, FR04, FR05, FR09, FR11, FR13, FR14, FR17). Not built: 6 (FR15, FR16, FR18 to FR21), none of them high priority. The Test Log says what is missing | Pass |
| T298 | C53, C55 | Follow README.md in a new folder | A copy of the folder to hand in, Python 3.14, an empty temporary database and a new virtual environment. Every command is copied from README.md, and both database files are imported in phpMyAdmin. Then log in as all six roles, send a request and run pytest | Every step works as it's written | Both files imported ✓. Libraries installed ✓. Without step 5, the error is the one in the guide (`KeyError: 'SECRET_KEY'`) ✓. The app opens at 127.0.0.1:5000 ✓. All six roles open the right page ✓. The request was saved as NET-00005 ✓. The command for a new password gives a hash ✓. 27 passed in 9.45s ✓. The first time, pytest was still running after 4 minutes: the temporary database server only answered on 127.0.0.1, and for "localhost" Windows tries another address first. That was the set-up of this test, not the app. The Mac commands weren't tested. Results: evidence/T298_T299_setup_test.txt | Pass |
| T299 | C11, C23, C30, C38, C47, C55 | The five earlier versions still start | Each version from `Key versions` in its own folder, with its own database. Open the home and log in pages. From V0.23, log in as a customer, tier 1, tier 3 and a manager, and open every page that has a fixed address | They all start, and people can log in | All five start ✓. Logging in works for all four roles from V0.23 on ✓ (V0.11 only has the form). No page crashed ✓ | Pass |
| T300 | C53, C56 | One ticket from start to finish in the final version, recorded as the screencast (first two recordings) | Playwright with Chromium, temporary database. A customer reports a broken printer. Tier 1 takes the ticket, follows a guide and escalates it. Tier 2 books a visit and fills in the job sheet on a tablet. A manager checks the dashboard and the security log. Then the settings, a phone, SQL injection, five wrong passwords, a browser without JavaScript, and pytest. Watch the video and compare every caption with the code and these notes | Every step works, and every caption is true | Every step worked both times ✓, and nothing private is on the screen ✓. First recording: **four sentences weren't quite true** (two captions, the title card and the end card, B196), and logging out wasn't shown. Second recording: the end card left out emails, which T297 says to add first. Also seen: the Scheduler empties its form when a booking is refused (B197) | Fail |
| T301 | C53, C56 | Retest T300 with the corrected sentences | The same story, recorded a third time, with logging out and the new end card. Read every frame of the file, look at a picture from every 3 seconds, and work out how long each caption is on the screen | Every step works, every caption is true, and there's time to read them | Every step worked ✓. The captions match the code and these notes ✓. 7 minutes 32 seconds, 1920 × 1080 ✓. No more than 2.5 words a second, apart from the five password guesses, where only the number changes ✓. No errors in the file ✓ | Pass |
| T302 | C55 | Follow every suggestion in the "What to try" table of `Start here.pdf` | Playwright with Chromium and the installed copy of the final folder, temporary database. Log in as each role and do what the table says | Everything in the table can be done | **Tier 1: "Open a ticket and follow a guide" didn't work with the first ticket in the queue.** NET-00004 is about the network, and no guide has that category (B198) | Fail |
| T303 | C55 | Retest T302, and what a refused booking leaves in the form (B197) | Same as T302, with the new suggestion. Then book the same visit twice. The set-up test (T298, T299) was also run again on the final folder | Everything in the table can be done. The set-up test still passes | All of it works ✓: new request, guide, booking a visit, My jobs, job sheet, dashboard, All jobs and Security log. After a refused booking the date and times are empty, and both lists are back on their first choice. Set-up test: all steps pass, 27 tests in 10.29 seconds ✓ | Pass |
| T304 | C57 | The ZIP file that I hand in | Extract it with Windows in a new folder, and compare every file with the `Submission` folder. Compare the code with the copy that passed the set-up test (T303). Look for `.env`, keys, real password hashes, my email and folder names, and for parts of the logs that still have to be filled in | Nothing is missing, changed, private or unfinished | Every file is the same ✓. The code is the same as the tested copy ✓. Nothing private, and nothing left to fill in ✓ | Pass |

---

## Bugs found and fixed

| ID | Change | Bug | Cause | Fix |
|----|--------|-----|-------|-----|
| B1 | C1 | Nothing ran when starting the app | app.py and requirements.txt weren't saved, so they were empty | Saved both files (Ctrl + S) |
| B2 | C1 | Program ended straight away with no server | `if __name__ == "__main__":` and `app.run(debug=True)` were indented inside home(), after the return, so they never ran | Un-indented them to the left edge |
| B3 | C2 | Page still showed plain text after editing | The edits to app.py and home.html weren't saved, so Flask ran the old code | Saved the files; tip: File > Auto Save |
| B4 | C2 | Invalid HTML (found by checking the code) | body was inside title, and then inside head | Closed the title and head, then put body after them as a separate section |
| B5 | C3 | "lang="en"" showed as text at the top of the page | It was written on its own line outside the html tag | Moved it inside the opening tag: `<html lang="en">` |
| B6 | C3 | main was inside header | header wasn't closed first | Closed header, so header, main and footer are separate sections |
| B7 | C3 | Page had two doctypes | home.html had its own `<!DOCTYPE html>` before `{% extends %}` | Removed it, so extends is the first line |
| B8 | C3 | Title tags in home.html did nothing | Text outside blocks in a child template is ignored | Removed the `<title>` tags around the title block |
| B9 | C4 | Styles matched nothing | Wrote body:root / header:root, but :root isn't attached to other selectors | One separate :root block for the variables, and plain body/header/main rules |
| B10 | C4 | No styles loaded | style.css wasn't linked in base.html | Added the `<link>` with url_for |
| B11 | C4 | Page background was dark green | --background was #143D33 (the dark sidebar green) | Changed it to the light grey #F4F6F5 |
| B12 | C4 | Font wasn't applied | The rule was written as ":body", so the browser ignored it | Changed it to "body" |
| B13 | C4 | Extra colours did nothing | They were "stored" in var{ } blocks | Moved them into :root; var() is only for using a variable |
| B14 | C4 | Page stayed white | body didn't use the colour and background variables | Added color and background to body |
| B15 | C5 | Invalid HTML: a button inside a button | Wrote `<input type="submit">` inside a `<button>` | One `<button type="submit">Log in</button>` |
| B16 | C5 | Email box disappeared | The input's attributes were put on the label (`<label input type="email">`) | Label and input as two separate tags, linked with for="email" / id="email" |
| B17 | C5 | Nothing would be sent to Flask | The inputs had no name attribute | Added name="email" and name="password" |
| B18 | C5 | Wrong wording in the title | "Login" is a noun; "log in" is the action | Changed the title to "Log in" |
| B19 | C6 | Input border stayed the browser default | Used `color` instead of the border colour | Put the colour variable in the border shorthand |
| B20 | C6 | Border line ignored | Written with commas (1px, solid, ...); shorthand values are separated by spaces | `border: 1px solid var(--field-border);` |
| B21 | C6 | Nothing changed when tabbing | The :focus-visible rule wasn't saved | Saved the file |
| B22 | C6 | Every input had an outline all the time | `input, button:focus-visible` – each side of the comma is a separate selector | `input:focus-visible, button:focus-visible` |
| B23 | C6 | Outline had no colour | The colour was missing from the outline | Added var(--primary) |
| B24 | C6 | Focus rule matched nothing | A missing comma made it a descendant selector ("a button inside an input") | Put the comma back |
| B25 | C7 | Form ignored method and action | Written as separate tags (`<method>`, `<action>`), which aren't HTML tags | Wrote them as attributes inside the opening `<form>` tag |
| B26 | C7 | Form not closed | The closing `</form>` tag had been deleted | Put it back after the button |
| B27 | C7 | url_for didn't work | Written without {{ }} and with the file name: url_for(login.html); then url_for('templates/login.html') | `{{ url_for('login') }}` – url_for takes the function name in quotes |
| B28 | C7 | SyntaxError, and the route still only allowed GET | Added a second @app.route("/login", ...) with no function under it | Deleted the extra line and added methods=[...] to the original decorator |
| B29 | C7 | Changes didn't take effect | app.py wasn't saved (several times) | Saved (Ctrl/Cmd + S); tip: File > Auto Save |
| B30 | C7 | error was never set | `error = print("...")` – print only writes to the terminal and returns None | `error = "Please enter your email and password"` |
| B31 | C7 | UnboundLocalError on submit | `request.form.get(email, "")` had no quotes, so Python read email as a variable; next attempt `.get(email, "email")` | `.get("email", "")` and `.get("password", "")` – first slot is the field name, second is the default |
| B32 | C7 | Home page showed the log in form | error=error was added to the return in home(), which was changed to render login.html (with colour="green" copied from an example) | home() back to render_template("home.html"); error=error added to the return in login() |
| B33 | C7 | Page printed the word "Error" instead of the message | Used `{% if post=error %}` and `<p> Error</p>` | `{% if error %}` and `{{error}}`, moved under the h1 |
| B34 | C8 | Error message not styled | Wrote `error {` without the dot, so CSS looked for an `<error>` tag | `.error {` (a dot means a class) |
| B35 | C9 | Layout and white links didn't apply | Three missing semicolons (justify-content and align-items in header, color in nav a), so CSS dropped those lines | Added the semicolons |
| B36 | C11 | Nav links disappeared | Wrapped each whole link in `{% if error %}` – wrong condition, and it hid the link instead of adding the attribute | Put the if inside each `<a>` tag with request.endpoint |
| B37 | C11 | Current page highlight didn't show | `nav a [aria-current="page"]` with a space means "something inside a link" | `nav a[aria-current="page"]` with no space |
| B38 | C12 | 500 error (UnboundLocalError) when submitting log in | The second `if` was indented wrongly, so a variable was used before it was set | Fixed the indentation |
| B39 | C12 | Correct password never accepted | `check_password_hash` was given the email instead of the stored hash | Pass `stored_hash` as the first argument |
| B40 | C12 | SyntaxError on log in | Wrote `"user": session["user"] = email` | `session["user"] = email` |
| B41 | C12 | BuildError / TypeError on redirect | `url_for` was given a file name (`"home.html"`) or no quotes (`home`) | Use the function name in quotes: `url_for("home")` |
| B42 | C12 | Log in didn't redirect | `redirect(...)` without `return` | Added `return` |
| B43 | C12 | KeyError on log out | Wrote `session.pop("user, None")` (one string) | `session.pop("user", None)` |
| B44 | C12 | Test user's email was misspelt ("tnetheret"), so the intended address would count as unknown | Typo in the USERS key | Fixed in C13 (found in the git history) |
| B45 | C12 | Wrong default in `session.pop("user", "None")` | None was written in quotes, so it was the text "None" | Fixed in C13: `None` without quotes (found in the git history) |
| B46 | C13 | Dashboard nav highlight didn't work | Typo: `'dashbaord'` | `'dashboard'` |
| B47 | C14 | Whole error dictionary printed on the page | Used `{{ errors }}` | `{{ errors.email }}` / `{{ errors.password }}` |
| B48 | C14 | Password error showed under the wrong field | The password block checked `errors.email` | Changed it to `errors.password` |
| B49 | C15 | JS file 404 (not found) | The file was in `static/css/js/` | Moved it to `static/js/` |
| B50 | C15 | Show button did nothing | Ids and values had no quotes, e.g. `getElementById(password)`, so JS read them as variable names | Added quotes, e.g. `"password"`, `"show-password"`, `"text"` |
| B51 | C15 | A stray "2" after `</html>` in base.html, which browsers show at the bottom of the page | Typo when adding the script tag | Fixed in C17 (found in the git history) |
| B52 | C16 | JS form check did nothing | Used `getElementById("post")`; "post" is the method, not an id | Added `id="login-form"` and used that |
| B53 | C17 | Every user had role "customer" | Copied the same line six times | Gave each user their own role |
| B54 | C17 | Password check would always fail | `check_password_hash(user, hash)` passed the whole dictionary and Python's built-in `hash` | `check_password_hash(user["hash"], password)` |
| B55 | C17 | Correct log in would crash (500 KeyError) | `session["hash"] = user["password"]`: there's no "password" key, and the hash shouldn't go in a cookie | `session["role"] = user["role"]` |
| B56 | C17 | Header email was blank | Read `session.email` but saved it as `session["user"]` | `session.user` – the name you save under is the name you read back |
| B57 | C18 | 500 BuildError on /my-tickets when logged out | `redirect(url_for("customer"))` – there's no function called customer | First changed to `url_for("dashboard")`, which worked but took a detour (two redirects); then `url_for("login")` |
| B58 | C18 | 500 TemplateNotFound on /my-tickets | `render_template("my_tickets.html")` left out the `customer/` subfolder | `render_template("customer/my_tickets.html")` |
| B59 | C18 | Template file named `My_tickets.html` | Capital M; Windows and Mac ignore capitals, but Linux servers don't, so it would break when deployed | Renamed to `my_tickets.html` |
| B60 | C19 | Customers went to the dashboard instead of My tickets | `if user["role"] == "My tickets"` compared the role with the page name; roles are stored as "customer", "tier1" etc., so it was never true | `if user["role"] == "customer":` |
| B61 | C20 | Role checks never ran, so every role could open every page | The new `if` was indented inside the "not logged in" `if`, after its `return`, so Python never reached it | Moved the role check back 4 spaces so it comes after the log in check, not inside it |
| B62 | C20 | Role check incomplete | The blanks from the example were left in: `"___"` and `abort(___)` | `if session["role"] == "customer": abort(403)` in dashboard(); `!= "customer"` in my_tickets() |
| B63 | C20 | 500 error (KeyError) on /dashboard for an old session that has "user" but no "role" (e.g. someone who logged in before C17 and still has the old cookie) | The log in check looks for "user", then `session["role"]` assumes the role is there | Fixed in C21: both routes check `if "role" not in session:` (retest T52) |
| B64 | C21 | App crashed on start-up | Wrote `@app.route(404)` instead of `@app.errorhandler(403)`: route() expects a URL text starting with "/", not a number; and 404 was copied from the example instead of 403 | First changed 404 to 403 (still crashed, T49), then `route` to `errorhandler`: `@app.errorhandler(403)` |
| B65 | C21 | Customers see a Dashboard link in the nav, which leads to "Access denied" | base.html shows Dashboard to every logged-in user; it doesn't check the role | Fixed in C22: a second if inside the nav shows My tickets to customers and Dashboard to staff |
| B66 | C22 | Every page crashed with a 500 TemplateSyntaxError | A stray quote mark in base.html: `{% if session.role "%}`. base.html is used by every page, so one mistake breaks the whole site | Deleted the stray `"` |
| B67 | C22 | My tickets link incomplete, then customers still saw Dashboard | Blanks left in: `session.role == ""` and `url_for('___')`; then filled with "tickets", which is neither a role nor a function name; then `url_for('not_found')`, the 403 handler, which has no page | `session.role == "customer"` and `url_for('my_tickets')` – a role from USERS, and a page's function name |
| B68 | C23 | Customers got a 500 error on /new-request | The form's action was `url_for('')` – the function name was left empty, so Flask had no page to build a URL for | `url_for('new_request')` (retest T60) |
| B69 | C23 | My tickets crashed (500) for customers | The link was written as `<link href="{{ url_for('filename='new_request') }}">`: `<link>` is for loading files like CSS, not a clickable link (that's `<a>`), and the quote marks were mixed up (`'filename='` then `new_request` outside the quotes), which Jinja can't read. `filename=` is only used for static files | `<a href="{{ url_for('new_request') }}">` (retest T60) |
| B70 | C23 | Form boxes are outside the form, so Send would send nothing | `<form ...></form>` was opened and closed on the same line, before the boxes and button | Moved `</form>` to after the button (T61: both boxes inside the form) |
| B71 | C23 | Description label not linked to its box; button says "Log in" | `<label>` had no `for="description"`, so clicking it doesn't go to the box and screen readers don't read it out; the button text was copied from login.html | Button changed to "Send request" (T61). Label `for` still open (T62); then `for="title"` was copied without changing it, so both labels pointed at the title box (T63); then `for="submit"`, which isn't the id of anything on the page (T64). Fixed: `for="description"`, matching the textarea's id (T65) |
| B72 | C23 | Description box looks different from the title box: small monospace font and a thick black border | style.css only styles `input`, not `textarea`. Browsers give textareas their own font and border | Added textarea to the same rule: `input, textarea {` (T65) |
| B73 | C23 | Description box would always show the green focus outline | In the focus rule, `textarea` was added without `:focus-visible`. A plain `textarea` means "every textarea, all the time", not "a textarea that has keyboard focus" | `textarea:focus-visible` (T65) |
| B74 | C23 | /new-request crashed (500) when opened normally (GET) | The `return render_template(...)` line was indented inside `if request.method == "POST":`, so on GET the function reached the end with nothing to return | Moved `return render_template(...)` out of the `if`, level with `if request.method` (T73) |
| B75 | C23 | Logged-out visitors and staff could reach the form code | The log in check and the `!= "customer"` → `abort(403)` check from step 1 were deleted when the new code was added | Put the log in check and the `!= "customer"` → `abort(403)` check back at the top of `new_request()` (T77) |
| B76 | C23 | Form always said both boxes were wrong | `request.form.get("email")` and `get("password")` were copied from login; the boxes on this form are named "title" and "description", so both came back empty | `request.form.get("title")` and `get("description")` (T73) |
| B77 | C23 | Description box showed the text `{ description }` | Single curly brackets; Jinja only prints with double `{{ }}` | `{{ description }}` with double brackets (T73) |
| B78 | C23 | Any title over 5 characters was rejected | `len(title) > 5`; the maximum should be 80 | `len(title) > 80` (T74) |
| B79 | C23 | Error messages not linked to their boxes for screen readers; duplicate ids | Error `<p>` ids were `title` and `description` – the same ids as the boxes – instead of `title-error` and `description-error` | Changed to `id="title-error"` and `id="description-error"` (T79). Note: `title="error"` (T76) made an attribute named title, not an id; T78 failed because the file wasn't saved |
| B80 | C23 | Description error appears below the Send button | The description error `<p>` was put after the button | Moved the description error `<p>` above the button |
| B81 | C23 | Form page can't be opened; it always jumps away | `if not errors:` was indented level with `if request.method == "POST":` instead of inside it. On GET there are no errors yet, so it redirected straight away | Indented `if not errors:` inside the POST block (T83) |
| B82 | C23 | Confirmation said "error" | `flash("error")` – the placeholder word instead of the success message | Changed to "Your request has been sent" (design wording "Thanks – your request has been sent." suggested) |
| B83 | C23 | After sending, the customer was sent to the log in page | `url_for("login")` instead of the My tickets function name | `url_for("my_tickets")` (T86) |
| B84 | C23 | Success message text is red | `.success` was copied from `.error` and kept `color: var(--error)` | `color: #085D3A` (checked in style.css) |
| B85 | C23 | Success box has no green left border | `border-left: #085D3A;` only gives a colour; a border also needs a width and a style, e.g. `4px solid` | `border-left: 4px solid #085D3A` (checked in style.css) |
| B86 | C23 | Sending a valid request crashed (500 BuildError) | `url_for("my-tickets")` used the URL with a dash; `url_for` needs the function name, `my_tickets` with an underscore (same mistake type as B57) | `url_for("my_tickets")` (T86) |
| B87 | C23 | Whole validation.js stopped working (login checks and Show button too) | The login block was copied without changing it, so `const form` was made twice – SyntaxError "Identifier 'form' has already been declared" – and `if (login-form)` means "login minus form" | Rewrote the block with its own names: `requestForm`, `title`, `titleError` etc. (T88) |
| B88 | C23 | JS description message doesn't match the server's | Closing bracket missing: "...(at least 20 characters" | Added the closing bracket (T93) |
| B89 | C23 | JS didn't stop a form with only a description problem | The description branches set the message but never set `firstProblem`, so `event.preventDefault()` didn't run | Fixed: `if (firstProblem === null) { firstProblem = description; }` in both description branches. Earlier attempt (T93) put it before the checks and used `form` (the login form, null on this page) |
| B90 | C23 | Comment line written twice | Copy and paste | Deleted the extra comment |
| B91 | C24 | /queue crashed for every logged-in user (500 TemplateSyntaxError "Jinja was looking for 'endblock'") | queue.html ends after `</table>` with no `{% endblock %}` | Added `{% endblock %}` (T97) |
| B92 | C24 | No tickets to show | The `TICKETS` list wasn't added to app.py, and `render_template` doesn't pass `tickets=TICKETS`, so the loop has nothing to go through | Added `TICKETS` and `tickets=TICKETS` (T98). NH-1003 and NH-1004 were filled in by Claude at my request (first draft had `"tier": 4`, but tiers only go to 3) |
| B93 | C24 | Customers and admins would be allowed into the staff queue | The allowed list has all six roles, so `not in` is never true | List is now `["tier1", "tier2", "tier3", "manager"]` (T97) |
| B94 | C24 | Table only has Ref and Title | Customer, Priority, Status and Tier headings and cells not added yet | Added the four headings and cells in the same order (T98) |
| B95 | C24 | `render_template ("...")` has a space before the bracket | Style only (PEP 8); works but looks different from the rest | Removed the space |
| B96 | C24 | Tier 1–3 still sent to the dashboard after login | `elif user["role"] in [TICKETS]` – checks whether the role is inside a list containing the tickets list, which is never true; it should list the three tier roles | Fixed: `in ["tier1", "tier2", "tier3", "manager"]` (T101) |
| B97 | C24 | Every page crashed (500 TemplateSyntaxError) | In base.html the new `{% if session.role != "admin" %}` was wrapped around both the Queue and Dashboard links, and its `{% endif %}` used up the one the outer `{% if session.role %}` needed, so the ifs and endifs don't pair up | Fixed: deleted the extra `{% endif %}` after Log out, so each `if` has exactly one `endif` (T101) |
| B98 | C24 | Manager lands on the queue, not the Dashboard; nav says "Queue" but the page is "Ticket queue" | `manager` included in the login `elif` list; link text shortened | Link text changed to "Ticket queue" in base.html (T103) |
| B99 | C24 | Tier 1–3 log in crashed (500 BuildError) | The link-text change was made in the wrong file: `url_for("queue")` in app.py became `url_for("Ticket_queue")`. There's no function called Ticket_queue; the text to change was the words between `>` and `</a>` in base.html | Changed back to `url_for('queue')`; link text changed in base.html instead (T103) |
| B100 | C24 | High badge text invisible (pale pink on pale pink) | An unfinished copy of the badge rules was left at the bottom of style.css with `color: #FEE4E2` (the background colour) and `background: ;`. CSS uses the **last** matching rule, so it overrode the correct one | Deleted the unfinished copy (T104) |
| B101 | C24 | Table headings invisible | `th { color: var(--primary) }` – the same green as the heading background | `color: var(--white)` (T107) |
| B102 | C24 | Table doesn't stand out from the page | `table { background: var(--background) }` is the page's grey; the design uses white boxes | `background: var(--white)` (T107) |
| B103 | C23 | Server's description message is missing its closing bracket: "...(at least 20 characters" (found 08/12/2026 while reading app.py) | B88 fixed the same typo in validation.js but not in app.py, so with JavaScript off the customer sees the broken message | Added the `)` inside the quotes (T112) |
| B104 | C25 | No link to the knowledge base in the nav | The route and page were built but base.html wasn't given a link | Link added inside the `{% if session.role != "admin" %}` block, after Ticket queue (T112, T113) |
| B105 | C25 | Every page crashed with a 500 TemplateSyntaxError (unknown tag 'else') | The link was put **after** the admin block's `{% endif %}`, and an extra `{% endif %}` was added under it. That extra endif closed the customer `if` early, so the `{% else %}` further down had no `if` to belong to. base.html is used by every page, so the whole site broke | Moved the link inside the admin block, above its `{% endif %}`, and deleted the extra `{% endif %}` (T112) |
| B106 | C25 | Search box and button still stacked | `flex-direction: sideways;` – "sideways" isn't a CSS value, so the browser ignores the line and the form keeps `column` from the `form` rule. The values are `row` (sideways) and `column` (top to bottom). Claude's hint ("the word for sideways") was easy to read literally | `flex-direction: row;` (T115) |
| B107 | C25 | No space between the search form and the first article (minor, looks cramped) | The search form has no margin below it, and the article boxes only have margin-bottom | First try: `padding: 12px 16px` on the form – padding is space *inside* the form, so the gap stayed 0 and the label moved right (T116). Then `margin-bottom: 16px` – margin is space *outside*, pushing the next thing away (T117) |
| B108 | C26 | App won't start (IndentationError) | `def settings():` has nothing inside it. Python needs at least one indented line after a `def` line | Added the "not logged in" check and `return render_template("settings.html")` (T120) |
| B109 | C26 | settings.html would crash (TemplateSyntaxError) | `{% block content %}` is opened but never closed – no `{% endblock %}` at the end of the file | Added `{% endblock %}` as the last line (T120) |
| B110 | C26 | All three checkboxes sit on one line, and "Reduce motion" wraps onto the next line away from its box | Checkboxes and labels are *inline* elements – they sit side by side like words in a sentence until the line runs out | Each checkbox and its label wrapped in a `<div>` – a block element, so each starts on a new line (T123) |
| B111 | C26 | `settings()` is indented 8 spaces instead of 4 (minor – works, but doesn't match the rest of app.py or PEP 8) | Extra indent when typing the function body | Moved back to 4 spaces |
| B112 | C26 | settings.js crashed on every page, so nothing was saved or applied | Blanks left empty: `localStorage.getItem()` and `classList.toggle( )` have no arguments. The first crash stops the rest of the file | 2nd try: `toggle(class  on)` – `class` is a reserved word in JavaScript and there's no comma, so the file can't even be read (SyntaxError, T125). 3rd try `toggle("large-text", on)` ran but always used large-text (T126). Fixed by Claude at my request: `getItem(name)`, `toggle(name, on)` (T127) |
| B113 | C26 | The page's checkboxes would never be found | `document.getElementById(SETTINGS)` passes the whole list instead of one id; inside the loop the current id is `name` | 2nd try: `getElementById("settings-form")` finds the form, not a checkbox; `getItem(SETTINGS)` still passes the whole list (T125); listening on the form made one tick save all three settings (T126). Fixed by Claude at my request: `getElementById(name)` (T127) |
| B114 | C26 | Wrong values in the settings-page part | `box.checked = any` – `any` isn't a JavaScript word (it would crash with "any is not defined"); `box.true` – a checkbox has no property called `true`, it's `box.checked` | `box.true` fixed to `box.checked` (T125). `box.checked = true` would tick every box on every visit, whatever was saved. Fixed by Claude at my request: `box.checked = on` (T127) |
| B115 | C26 | High contrast page background has no colour (transparent) | `--background: var(--background);` – the variable is defined as itself, a loop the browser can't work out, so it throws the value away and `body { background: var(--background) }` gets nothing. It looks white only by luck (the browser's default canvas) | `--background: var(--white);` – a different variable, so no loop (T129) |
| B116 | C26 | Tick boxes stay tiny (about 13px) even with Larger text on (minor) | Browsers draw checkboxes at a fixed size; they don't follow the font size unless CSS gives them a width and height | `input[type="checkbox"] { width: 1.2rem; height: 1.2rem; }` – rule suggested by Claude (AI) (T130) |
| B117 | C26 | Site lost the Lexend font (plain fallback font shown) after removing Google Fonts | Each `@font-face` had `src: "Lexend/Lexend-Regular.ttf";` – a file address must be wrapped in `url( )`, and the path must start from style.css's folder (`../fonts/...`). Without `url()` the src is invalid, so the browser ignores the whole rule | 2nd try: `url("/fonts/...")` – a path starting with `/` starts from the top of the website, not from style.css's folder, so the files weren't found (404, T132). Then `url("../fonts/...")` – `..` goes up from css/ to static/ (T133) |
| B118 | C26 | Ticking Dyslexia-friendly font changes nothing | `.dyslexia-font body { font-family: "Lexend", sans-serif; }` – it switches to the font the page already uses. It should name the font from the OpenDyslexic `@font-face` rules | 2nd try: `"Dyslexia"` – not a defined font name, so the browser used the `sans-serif` backup (T135). Then `"OpenDyslexic"`, exactly as in the `@font-face` rules (T136) |
| B119 | C26 | "Dyslexia-friendly font" label not linked to its box | `<label>` has no `for="dyslexia-font"` (same mistake as B71). Also the comment in settings.js still says "the 3 checkbox ids" though there are now 4 | `for="dyslexia-font"` added and comment updated (T135) |
| B120 | C27 | Tier 1 and Tier 2 can open /jobs by typing the address | The route's allowed list was copied from `queue()`: `["tier1", "tier2", "tier3", "manager"]` – it should only have tier3 and manager, the same as the nav link | List changed to `["tier3", "manager"]` (T139) |
| B121 | C27 | Nav link says "Jobs" but the page heading says "My jobs" (minor) | Link text typed differently from the h1 | Link text changed to "My jobs" (the first try wasn't saved) (T140) |
| B122 | C27 | Job ref "JB-202" breaks across two lines in the table (minor) | Browsers may wrap text at a hyphen when a column is narrow | Added `class="nowrap"` and `.nowrap { white-space: nowrap; }` (C27 Part C) |
| B123 | C27 | Every job brief crashed (500 KeyError: 'NH-1004') | `job["NH-1004"]` used a ticket **value** as the key. Keys are the names on the left of the dictionary (`"ref"`, `"time"` …); there's no key called "NH-1004" | `job["ref"] == ref` (T144–T146) |
| B124 | C27 | job_brief.html would crash once the route works (TemplateSyntaxError) | No `{% endblock %}` at the end | Added `{% endblock %}` (T145) |
| B125 | C27 | Job ref links went to /jobs/ (404) | `url_for('job_brief', ref=ref_)` – `ref_` isn't a variable in the template (Jinja treats unknown names as empty), so the ref part of the URL was blank | `ref=job.ref` (T150) |
| B126 | C28 | tickets table wouldn't be created ("Foreign key constraint is incorrectly formed") | The `REFERENCES table(column)` pattern was mixed up: `user(assigned_to)` (table is `users`, and the brackets need users' PK), then the related-ticket key used the column name as the table (`ticket_id(related_ticket_id)`, `related_ticket_id(ticket_id)`, `related_ticket_id(tickets)`). The table name goes outside the brackets and that table's PK inside | `users(user_id)` and `tickets(ticket_id)` (T160) |
| B127 | C29 | Every log in crashed (500, unknown database) | `database="database"` – the blank was filled with the word itself instead of the database's name | `database="servicehub"` (T166) |
| B128 | C29 | Password check would crash (KeyError) | `user["TEST_HASH"]` – TEST_HASH is the Python variable; the database column is `password_hash` | `user["password_hash"]` (T166) |
| B129 | C29 | requirements.txt doesn't list PyMySQL | Second line not added, so another computer wouldn't know to install it | Added `PyMySQL` on its own line |
| B130 | C29 | Ticket queue crashed (500 AttributeError) | `cursor.getall()` – there's no such method; the one that returns every row is `fetchall()` (the partner of `fetchone()`) | `cursor.fetchall()` (T171) |
| B131 | C29 | Knowledge base crashed (500) | The blank `cursor.___()` was left in | `cursor.fetchall()` (T173) |
| B132 | C30 | Log out would leave user_id and customer_id in the session | The two new `session.pop(...)` lines weren't added to `logout()` | Added `session.pop("user_id", None)` and `session.pop("customer_id", None)` (T187) |
| B133 | C30 | Whole app crashed on start-up (SyntaxError) | INSERT values were `"customer_id", , ` – a column name in quotes instead of the `title` variable, and an empty gap where `description` should be | `title, description` in the right places (T182) |
| B134 | C30 | Ticket would never be saved | `db.open()` instead of `db.commit()`; there's no open(), and without commit the INSERT is thrown away | `db.commit()` (T182) |
| B135 | C30 | Valid requests would never be saved | The `if not errors:` block is indented one level too far, inside the `elif len(description) > 2000:` branch, so it only runs when the description is too long | Moved the block left one level, in line with `if len(description) < 20:` (T182, T184) |
| B136 | C30 | New tickets jump to the top of the queue | New tickets have no `sla_due_at` yet, and the database sorts empty values first | Fixed in C35: the deadline is worked out from the priority when the ticket is saved (T223) |
| B137 | C30 | My tickets crashed (500 KeyError) | `session["company_name"]` – the session doesn't hold a company name; login saved `session["customer_id"]` | `session["customer_id"]` in the query (T190). On the way, the login line was changed by mistake to `session["customer_id"] = session["company_name"]`, which would have crashed every log in; put back to `user["customer_id"]` |
| B138 | C30 | Ref and Problem columns would be empty | `ticket.ref` and `ticket.problem` – the SELECT returns `ticket_ref` and `title` (the template must use the column names, or the SQL must rename them with AS) | `ticket.ticket_ref` and `ticket.title` (T191). On the way it became `ticket.ticket.ref` – a dot instead of the underscore |
| B139 | C30 | Saving a job sheet crashed (500) | The UPDATE has three `%s` but the values were `(work, int(minutes), )` – the job number for `WHERE job_id = %s` was missing | Added `job_id` as the third value (T194) |
| B140 | C31 | Anyone could open the Scheduler, even logged out | The two checks (logged in; tier1–3 or manager) weren't copied into `scheduler()` | Checks added to `scheduler()` by Claude at my request (T198) |
| B141 | C31 | Scheduler crashed (500 TemplateNotFound) | scheduler.html was saved in templates/ instead of templates/staff/, but the route asks for "staff/scheduler.html" | Moved scheduler.html into templates/staff/ |
| B142 | C31 | Engineer names would be wrong or missing | `JOIN users u ON j.engineer_id = u.customer_id` – engineer_id holds a user_id, so it must match `u.user_id` | `u.user_id`, changed by Claude at my request |
| B143 | C31 | Scheduler template would crash (TemplateSyntaxError) | `{% endfor %}` without the opening `{% for booking in bookings %}` | **Claude moved the line at my request** to straight after `<tbody>`, before `<tr>`; a loop's variable can't be used before the loop starts (T200) |
| B144 | C31 | Engineer query relies on luck | `role IN ('Tier2', 'Tier3')` – roles are stored as `tier2` / `tier3`. It only matched because MariaDB's default comparison ignores capitals; a case-sensitive database would find no engineers | `role IN ('tier2', 'tier3')` (T203) |
| B145 | C31 | Engineer dropdown options are blank | `engineer.engineer_id` and `engineer.name` – the SELECT returns `user_id` and `full_name` | `engineer.user_id` and `engineer.full_name` (T204) |
| B146 | C31 | Booking confirmation shows the date as 2026-12-15 (minor) | The flash message joins the raw form value, which browsers send as YYYY-MM-DD | Changed with `strptime` and `strftime` to show 15/12/2026 (C43, T266) |
| B147 | C32 | Two dashboard numbers blank | Template used `stats.tickets` and `stats.priority`; the query names them `open_tickets` and `high_open` (the AS names) | `stats.open_tickets` and `stats.high_open`, changed by Claude at my request (T210) |
| B148 | C32 | High priority count would always be 0 | `priority = 'priority'` – compared with the word "priority" instead of the value 'High' | `priority = 'High'`, changed by Claude at my request (T210) |
| B149 | C33 | On a phone, tables are wider than the screen and the header is cramped | Tables keep all their columns side by side; the header has the name, "Logged in as…" and the menu in one row | Tables turn into cards (C34, T219) and phones have a Menu button (C49, T281) |
| B150 | C34 | Pages 19–120px wider than a phone screen | Cells had `width: 100%` plus padding, which adds on top; the header and customer menu didn't wrap | `box-sizing: border-box` on table parts; `flex-wrap: wrap` on header and nav in the phone rules (T217) |
| B151 | C34 | Queue card shows `class="nowrap" data-label="Ref">` as text; priority labelled "Badge" | An extra `>` after `<td` closed the tag early, so the rest became text; `data-label="Badge"` instead of the column heading "Priority" | Removed the extra `>` and changed the label to "Priority" (T219) |
| B152 | C35 | First attempt at the priority code would have crashed or sent nothing | Questions were placed above the `<form>` tag (outside it, so never sent); `PRIORITY_FROM_ANSWER[priority]` and `SLA_HOURS[sla_due_at]` looked up variables that didn't exist yet; `errors.can_work-error` (a dash means minus in Jinja); INSERT still had "Other", "Medium" | Fixed by Claude at my request (T220–T224) |
| B153 | C36 | Log in crashes (500 TypeError) for any account that has a lock time | `user["locked_until"] > 2000` compares a date and time with a plain number, which Python can't do. It only crashes when `locked_until` has a value, so normal log ins hid it | Compared with `datetime.now()` instead (T226) |
| B154 | C36 | schema.sql doesn't create the new `locked_until` column | The column was added to the PC's database with ALTER TABLE, but the line wasn't added to schema.sql (or not saved), so a fresh database wouldn't have it and every log in would crash | Added `locked_until DATETIME` under `failed_logins` in schema.sql (T226) |
| B155 | C36 | One typo can lock a user out, because old wrong tries are never forgotten | A correct log in doesn't reset `failed_logins`: the line `save_login_attempt(user["user_id"], 0, None)` is missing from the `else:` branch in `login()` | Added the line as the first one in the `else:` branch (T229) |
| B156 | C37 | Skip link opens a "page not found" page instead of jumping to the content | `href="main"` has no `#`, so the browser looks for a page called /main. `#main` means "the part of this page with the id main" | Changed to `href="#main"` (T232) |
| B157 | C37 | Skip link stays hidden when you Tab to it, and the logo's text colour isn't set | Two blanks left in style.css: `top: ____;` and `color: var(--______);`. The browser ignores values it doesn't understand, so the link stays 100px above the screen. The N is white only because it copies the header's colour | Filled in: `top: 8px;` and `color: var(--white);` (T232) |
| B158 | C34 | On a phone, the knowledge base Search button sticks out about 13px past the article boxes (minor) | The search form stays in one row, and the label, box and button together are wider than the screen's content area | `flex-wrap: wrap` on screens up to 700px (C43, T267) |
| B159 | C38 | The ticket queue crashes (500) for all staff, so Tier 1–3 get an error straight after logging in | queue.html now uses `ticket.ticket_id` for the link, but the SELECT in `queue()` doesn't fetch `ticket_id`, so `url_for` has nothing to build the address with | Added `t.ticket_id` to the SELECT in `queue()` (T235) |
| B160 | C38 | Ticket page would crash for a ticket with no deadline | `sla_due_at` is allowed to be empty in the database, and `None` has no `strftime`. Every ticket has a deadline at the moment, so it only showed up in testing. The line came from Claude | Changed to `{{ ... if ticket.sla_due_at else "Not set" }}` (T235) |
| B161 | C38 | Saving a status always says "Choose a status from the list", even for a correct one | `request.form.get("ticket.html", "")` asks for a form field called ticket.html. The dropdown is called `status` (`name="status"`), so the answer is always empty | Changed to `request.form.get("status", "")` (T238) |
| B162 | C38 | The status dropdown is empty | ticket.html loops over `TICKET_STATUSES`, but that name only exists in app.py. `render_template` sends the list to the page as `statuses`, and Jinja shows nothing for a name it doesn't know | Changed to `{% for status in statuses %}` (T238) |
| B163 | C38 | Dropdowns are small (19px tall) and don't use the site's font (minor; also on the scheduler) | The CSS rule `input, textarea` gives the boxes their padding, border and font, but `select` was never added to it | Changed to `input, textarea, select` (T241) |
| B164 | C38 | Every tier 1 and tier 2 ticket page crashes (500) | Typo in ticket.html: `url_for('esalate_ticket', …)` is missing a "c". Flask looks for a function with exactly that name and stops when there isn't one | Changed to `'escalate_ticket'` (T243) |
| B165 | C38 | Every reason is refused with "Give a reason between 10 and 500 characters" | `request.form.get("escalate.html", "")` asks for a form field called escalate.html, but the text box is called `reason` (same mistake as B161) | Changed to `request.form.get("reason", "")` (T243) |
| B166 | C38 | A tier 1 ticket would jump straight to tier 3, and a tier 2 ticket to tier 4, which doesn't exist | `ticket["tier"] + 2` goes up two tiers instead of one | Changed to `+ 1` (T243) |
| B167 | C38 | The reason box starts with the word "None" in it, and shows the error message instead of what was typed | escalate.html puts `{{ error }}` inside the `<textarea>` instead of `{{ reason }}`. `error` is `None` until something goes wrong | Changed to `{{ reason }}` (T243) |
| B168 | C38 | Changing a ticket's status crashes (500) and nothing is saved | The new INSERT in `ticket_details` uses `status`, but there is no variable with that name in app.py. The chosen status is in `new_status` | Changed to `new_status` (T246) |
| B169 | C36 | Customers can't send a new request: the page crashes (500) | Two practice lines from C36, `MAX_FAILED_LOGINS = ____` and `LOCK_MINUTES = ____`, were left inside `new_request()`. The finished lines are at the top of app.py. Claude's checks after C36 missed it | Deleted both lines (T249) |
| B170 | C39 | "Yes, it's fixed" goes back to step 1 instead of showing "Problem fixed" | The link sends `result='answers'`, which is the name of the CSS class. The page only checks for `"fixed"` and `"not-fixed"`, so it falls through to the `else` and shows the first step | Changed to `result='fixed'` (T252) |
| B171 | C39 | Every ticket page crashes (500) when it's opened | The last line of `ticket_details` has 8 spaces in front of it instead of 4, so it's inside `if request.method == "POST":`. Opening a page is a GET, so Python skips it and the function ends without returning a page | Moved the line left to 4 spaces (T254) |
| B172 | C40 | The app won't start: No module named 'flask_wtf' | Flask-WTF is listed in requirements.txt but hasn't been installed in the project's venv yet | Ran `pip install -r requirements.txt` in the venv (T259) |
| B173 | C41 | The app won't start: 'module' object is not callable | app.py has `os()` instead of `load_dotenv()`. `os` is a module (a box of tools), not a function, so it can't be run with brackets. `.env` is also never read | Changed to `load_dotenv()` (T261) |
| B174 | C41 | `.env.example` had my own text in it instead of the example text | The file goes on GitHub, so nothing private should be in it. Found before it was committed | Replaced with `put-your-own-long-random-key-here` (T261) |
| B175 | C42 | The 403 page crashes (500) instead of showing "Access denied", and nothing is recorded | The 403 handler calls `db.fetchall()`. `fetchall` belongs to the cursor and is for reading rows after a SELECT. After an INSERT the change has to be saved with `db.commit()` | Changed to `db.commit()` (T264) |
| B176 | C43 | Debug mode is off on my PC, so the app doesn't restart by itself after a change or show what went wrong | The line `FLASK_DEBUG=1` isn't in `.env`. It's a setting for my PC only, so the website isn't affected | Added `FLASK_DEBUG=1` to `.env` and checked that debug mode is on |
| B177 | C44 | The browser's check on the log in and new request forms has stopped working | Two blanks, `____();`, were left in validation.js. JavaScript looks for a function called `____`, can't find it and stops before `event.preventDefault()` | Both changed to `markErrors();` (T270) |
| B178 | C45 | Every test stops with "fixture 'login' not found" | The set-up file is called `confest.py`. pytest only reads a file called exactly `conftest.py`, so it never finds `client` or `login` | Renamed to `conftest.py`, and the folder `Tests` to `tests` (T272) |
| B179 | C45 | The right password test fails: expected `/dashboard`, got `/queue` | Blank 1 was `/dashboard`. In app.py tier 1, 2 and 3 go to the queue; only the manager and admin go to the dashboard | Claude changed it to `/queue` when I asked (T272) |
| B180 | C45 | The wrong password test fails | Claude's hint said line 77 of app.py, but line 77 is the lock-out message. The wrong password message is on line 80: "Incorrect email or password". The blank was copied correctly from the wrong line | Claude changed it to `Incorrect email or password` (T272) |
| B181 | C45 | The customer test fails: expected 1, got 403 | Blank 4 was `1`. "Access denied" is status code 403 | Claude changed it to `403` when I asked (T272) |
| B182 | C46 | The scheduler crashes (500) if the form sends a ticket number that doesn't exist | `cursor.fetchone()` gives `None` for a missing ticket, and `None["title"]` crashes. Only possible if someone changes the form by hand. Found by Claude while testing C46 | The ticket is looked up first; if it's missing, an error message shows and nothing is booked (C47, T279) |
| B183 | C46 | Every page that uses the database crashes: "name 'db' is not defined" | Blank 1 was `conections`, so the connection is saved under that name, and the next line asks for `db`, which doesn't exist | Changed to `db = pymysql.connect(` (T276) |
| B184 | C46 | `get_db()` would hand back the wrong thing | Blank 2 was `return g.setdefault`, which sends back Flask's setdefault function instead of the connection. It should be `return db` | Changed to `return db` (T276) |
| B185 | C45 | The 20 tests passed even though `get_db()` was broken | conftest.py swaps the app's `get_db()` for its own connection, so the real `get_db()` is never run in the tests. Claude's design gap | When I said yes, Claude changed conftest.py so the tests run the real `get_db()` and only the database name is swapped for `servicehub_test` (T277) |
| B186 | C46 | The scheduler lets you book a customer, or an engineer that doesn't exist | Nothing checks that `engineer_id` belongs to a tier 2 or tier 3 user. A customer's number gets booked as the engineer; a number that doesn't exist crashes with a database error. Only possible if someone changes the form by hand. Found by Claude while testing the B182 fix | The engineer must be a tier 2 or tier 3 user, or the same error message shows (C47, T279) |
| B187 | C47 | A missing ticket still crashes the scheduler, and a customer can still be booked as the engineer | Blank 2 was `and`, so the error only shows when the ticket and the engineer are both missing. If only one is missing, the code carries on and tries to book. Found by reading the code | Changed to `or` (T279) |
| B188 | C47 | The new test would fail even when the app is right | Blank 4 was `0`. The test database starts with 3 jobs and nothing is booked, so there are still 3. Found by reading the code | Changed to `3` (T279) |
| B189 | C48 | The red error border goes through the question text on the radio button groups | The red border also uses a shadow, and a shadow doesn't leave a gap for the question like a normal border does. Seen in a screenshot by Claude | Radio groups use a thicker border and no shadow (T280) |
| B190 | C31 | The job brief says "Bring these: None" for every visit booked in the Scheduler | The Scheduler doesn't ask what to bring, so the database has no value, and Jinja shows that as "None". Found by Claude while building C52 | Shows "Nothing listed" instead (C52, T288) |
| B191 | C31 | Dropdown lists get a thin 1px outline instead of the green one when they're reached with the keyboard (minor; also on the scheduler and the ticket page) | `select` was missing from the `:focus-visible` rule in style.css. Found by Claude in T287 | Added `select:focus-visible` (C51, T287) |
| B192 | C52 | All jobs is too wide for a tablet (up to 103px between 701 and 800px wide) | The new Engineer and Date columns need more room, and the cards only started at 700px. Found by Claude in T292 | Cards now start at 1000px (C53, T294) |
| B193 | C32 | The dashboard chart doesn't shrink when the window gets narrower or a tablet is turned, so the page is up to 114px too wide | The page area couldn't get narrower than the chart. Found by Claude in T293 | `overflow-x: auto` on `.layout main` (C53, T294) |
| B194 | C34 | With larger text or the dyslexia font, tables and the customer menu are too wide on a tablet, and the search box is 16px too wide on a 320px phone | Wider letters, and the same 700px limit. Only phone and computer widths had been tested. Found by Claude in T293 | Cards and the Menu button start at 1000px, and the search box can't be wider than the screen (C53, T294) |
| B195 | C24 | The ticket queue takes 884 ms when 50 staff open it at the same moment (the target is 500 ms) | It lists every ticket on one page. Found by Claude in T291 | **Open.** Show 50 tickets at a time in a later version |
| B196 | C54, C56 | Four sentences in the first screencast, and one in the Change Log, weren't quite true. They said that every role opens on its own page, that nobody can find out who has an account, that everything is filmed in the app, and that the logs list every test | Claude wrote them without checking each one first. Tiers 1 to 3 share the ticket queue, the lock-out message does show that an account exists (a known limit, see C36), the code is shown in a viewer, and the Test Log only has the main tests. Found by Claude in T300 | Corrected, and every other caption was checked against the code and these notes (C56, T301) |
| B197 | C31 | When a booking is refused, the Scheduler empties the date and times, and both lists go back to their first choice. Everything has to be filled in again. Somebody who only types a new time could book the wrong ticket and engineer | The page is sent back without the values that were chosen. The request form and the job sheet do keep them. Found by Claude in T300 and checked in T303 | **Open.** Keep the values in a later version. Until then, check both lists before booking again |
| B198 | C55 | `Start here.pdf` said "Open a ticket and follow a guide", but not every ticket has one | Guides are matched by category, and the ticket at the top of the queue is in a category without guides. Claude wrote it without trying the first ticket | It now says "Open NET-00001 and follow its guide" (T303) |
