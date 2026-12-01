# Log notes – 30/11/2026

Rough notes to copy into the Change/Source Log and Test Log.
Test account details are in dev-notes.md (never put the password in a log).

---

## Change / Source Log

### C1 – Log in and log out with sessions (commit 09415a8)
- **Files:** app.py, templates/base.html
- **What changed:**
  - Login form now checks the email and password against a stored user.
  - Passwords are stored as a **hash**, not plain text. The hash is made with Werkzeug `generate_password_hash` and checked with `check_password_hash`.
  - On success the email is saved in a Flask `session` (signed cookie) and the user is sent to the dashboard.
  - Added a `/logout` route that removes the user from the session with `session.pop("user", None)`.
  - The nav shows Dashboard + Log out when logged in, and Log in when logged out. The header shows "Logged in as …".
- **Why:** FR (log in / log out) and NFR security (no plain-text passwords).
- **Design change to record:** the design said **bcrypt**; I used Werkzeug's default **scrypt** instead. Reason: it comes with Flask, so there's no extra library, and it's just as secure for this prototype.
- **Sources:** Flask docs (sessions, `redirect`, `url_for`); Werkzeug docs (`werkzeug.security`); Claude (AI tutor) explained concepts and checked my code. I wrote the code myself.

### C2 – Protected dashboard page (commit dabf9e8)
- **Files:** app.py, templates/dashboard.html (new), templates/base.html
- **What changed:**
  - New `/dashboard` page that says "Welcome back, <email>".
  - If no one is logged in, it redirects to the login page.
  - The Dashboard nav link is highlighted when on that page.
- **Why:** pages for logged-in users must not be reachable by guests (security NFR).
- **Sources:** Flask docs; Claude (AI tutor).

### C3 – Server-side validation with per-field errors (commit a297579)
- **Files:** app.py, templates/login.html, static/css/style.css
- **What changed:**
  - Python checks each field and stores messages in an `errors` dictionary:
    - Empty email: "Enter your email address".
    - Email without `@` or `.`, or over 254 characters: "Enter an email address like name@company.co.uk".
    - Password under 12 characters: "Your password must be at least 12 characters".
  - Each message appears under its own field (`.field-error`, red text). It is linked to the input with `aria-describedby` so screen readers read it.
  - The username/password are only checked if there are no field errors. A wrong login shows one general message, "Incorrect email or password". It doesn't say which part was wrong, which is safer.
  - Added `novalidate` to the form, so my own messages show instead of the browser's.
  - The test user was given a new password of 12+ characters to meet the new rule.
- **Why:** validation rules from the design and accessibility NFRs (clear error messages linked to fields).
- **Sources:** Flask docs (`request.form`); Claude (AI tutor).

### C4 – Show/hide password button (commit 1f62271)
- **Files:** static/js/validation.js (new), templates/base.html, templates/login.html, static/css/style.css
- **What changed:**
  - First **JavaScript** file (my second programming language).
  - A "Show"/"Hide" button switches the password box between hidden and visible.
  - The button uses `aria-pressed` so screen readers know if it's on or off. `type="button"` stops it from submitting the form.
  - New `.button-secondary` style (white with a green border).
  - The script is linked in base.html with `url_for('static', filename='js/validation.js')`.
- **Why:** accessibility / usability (users can check what they typed).
- **Sources:** MDN docs (`getElementById`, `addEventListener`); Claude (AI tutor).

### C5 – Browser-side validation for the login form (commit 8a5b8c8)
- **Files:** static/js/validation.js, templates/login.html
- **What changed:**
  - JavaScript checks the form **before** it is sent. It uses the **same rules and messages** as the server.
  - If something is wrong, it stops the form being sent (`event.preventDefault()`), shows the messages and moves the cursor to the first problem (`.focus()`).
  - The form was given `id="login-form"`.
  - The error `<p>` tags now always exist, so JavaScript has somewhere to write.
  - The server checks are kept as a backup in case JavaScript is turned off.
- **Why:** faster feedback for users (no page reload); two layers of validation.
- **Sources:** MDN docs (submit event, `preventDefault`, `includes`); Claude (AI tutor).

### C6 – User roles saved at login (Step 3A)
- **Files:** app.py, templates/base.html
- **What changed:**
  - `USERS` is now a dictionary of dictionaries. Each email has a `"hash"` and a `"role"`.
  - There is one test user for each role from FR02: customer, tier1, tier2, tier3, manager, admin.
  - One test hash is stored in `TEST_HASH` and reused, so it isn't repeated six times. All test users share the same test password; this is OK for a prototype only.
  - At login the role is saved in the session (`session["role"]`). Only the role is saved, never the hash, because the session is a cookie sent to the browser.
  - Log out removes the role too.
  - The header shows "Logged in as <email> (<role>)".
- **Why:** FR02 role-based access control (first step).
- **Sources:** Claude (AI tutor).

---

## Test Log

| ID | What I tested | Input | Expected | Actual | Pass/Fail |
|----|---------------|-------|----------|--------|-----------|
| T1 | Log in with correct details | Test account email + password | Go to dashboard; nav shows Dashboard + Log out; header shows "Logged in as …" | As expected | Pass |
| T2 | Log in with wrong password | Test email + wrong password (12+ chars) | Stay on login, "Incorrect email or password" | As expected | Pass |
| T3 | Log in with unknown email | Email that isn't stored + any 12+ char password | "Incorrect email or password" | As expected | Pass |
| T4 | Log out | Click Log out | Back to home page; nav shows Log in again | As expected | Pass |
| T5 | Dashboard when logged out | Go straight to /dashboard | Redirected to login page | As expected | Pass |
| T6 | Server: empty form (JS off) | Both boxes empty | "Enter your email address" + "Your password must be at least 12 characters" under each field | As expected | Pass |
| T7 | Server: bad email | `abc` | "Enter an email address like name@company.co.uk" | As expected | Pass |
| T8 | Server: short password | Valid email + password under 12 chars | "Your password must be at least 12 characters" | As expected | Pass |
| T9 | Show/hide password | Type password, click Show, click again | Text visible + button says Hide; then hidden + says Show | *fill in* | |
| T10 | JS: empty form | Both boxes empty, press Log in | Both messages, no page reload, cursor in email box | *fill in* | |
| T11 | JS: bad email + short password | `abc` + short password | Both messages, no reload | *fill in* | |
| T12 | JS: good email, short password | Valid email + short password | Only the password message, cursor in password box | *fill in* | |
| T13 | JS: correct login still works | Test account | Go to dashboard | *fill in* | |

| T14 | Role saved at login | customer@netheret.com + test password | Header shows "Logged in as customer@netheret.com (customer)" | As expected | Pass |
| T15 | Different role | admin@netheret.com + test password | Header shows "(admin)" | As expected | Pass |
| T16 | Log out clears role | Log out, then go to /dashboard | Redirected to login | As expected | Pass |

**T9–T13:** tick these off after doing the browser tests.

### Bugs found and fixed today (good evidence for the Test Log)

| Bug | Cause | Fix |
|-----|-------|-----|
| 500 error (UnboundLocalError) when submitting login | The second `if` was indented wrongly, so a variable was used before it was set | Fixed the indentation |
| Correct password never accepted | `check_password_hash` was given the email instead of the stored hash | Pass `stored_hash` as the first argument |
| SyntaxError on login | Wrote `"user": session["user"] = email` | Changed to `session["user"] = email` |
| BuildError / TypeError on redirect | `url_for` was given a file name (`"home.html"`) or no quotes (`home`) | Use the function name in quotes: `url_for("home")` |
| Login didn't redirect | `redirect(...)` without `return` | Added `return` |
| KeyError on logout | Wrote `session.pop("user, None")` (one string) | `session.pop("user", None)` |
| Whole error dictionary printed on page | Used `{{ errors }}` | Use `{{ errors.email }}` / `{{ errors.password }}` |
| Password error showed under the wrong field | Password block checked `errors.email` | Changed to `errors.password` |
| JS file 404 (not found) | File was in `static/css/js/` | Moved to `static/js/` |
| Show button did nothing | Ids and values had no quotes, e.g. `getElementById(password)`, so JS read them as variable names | Added quotes, e.g. `"password"`, `"show-password"`, `"text"` |
| JS form check did nothing | Used `getElementById("post")`; "post" is the method, not an id | Added `id="login-form"` and used that |
| Typo stopped nav highlight working | `'dashbaord'` | `'dashboard'` |
| Every user had role "customer" | Copied the same line six times | Gave each user their own role |
| Password check would always fail | `check_password_hash(user, hash)`: passed the whole dictionary and Python's built-in `hash` | `check_password_hash(user["hash"], password)` |
| Correct login would crash (500 KeyError) | `session["hash"] = user["password"]`: there's no "password" key, and the hash shouldn't go in a cookie | `session["role"] = user["role"]` |
| Header email was blank | Read `session.email` but saved it as `session["user"]` | `session.user`; the name you save under is the name you read back |
