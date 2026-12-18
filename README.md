# Netheret ServiceHub

A help desk website for a small IT support company. Customers report problems, staff solve them, and engineers see their visits. This is my prototype for Task 2 of the T Level in Digital Software Development.

**Made with:** Python (Flask), JavaScript, HTML, CSS and a MySQL database

## Who can do what

| Role | What they can do |
|---|---|
| Customer | Report a problem and follow their own company's tickets |
| Tier 1 | Work on the ticket queue, log requests for customers, follow the guides, book visits, see the dashboard |
| Tier 2 and tier 3 | The same as tier 1, and see their own visits with a job brief and a job sheet |
| Manager | The same as tier 1, and see everyone's visits and the security log |
| Admin | See the dashboard and the security log |

## Set it up

You need **Python 3.11 or newer** and **XAMPP** (for the MySQL database).

1. Open the XAMPP Control Panel and start **Apache** and **MySQL**.
2. Go to http://localhost/phpmyadmin and click **Import** at the top. Choose `database/schema.sql` and click the **Import** button at the bottom. Then do the same with `database/seed.sql`.
3. Open a terminal in this folder. On Windows 11, right-click in the folder and choose **Open in Terminal**.
4. Make a virtual environment and install the libraries:

   ```
   python -m venv venv
   venv\Scripts\python -m pip install -r requirements.txt
   ```

5. Make the `.env` settings file with a new secret key:

   ```
   python -c "import secrets; open('.env', 'w').write('SECRET_KEY=' + secrets.token_hex(32))"
   ```

6. Start the app:

   ```
   venv\Scripts\python app.py
   ```

7. Open http://127.0.0.1:5000

Next time, you only need step 1 and step 6. To stop the app, press Ctrl + C in the terminal.

**On a Mac,** type `python3` instead of `python`, and `venv/bin/python` instead of `venv\Scripts\python`.

## Log in

There is one sample account for each role: `customer@netheret.com`, `tier1@netheret.com`, `tier2@netheret.com`, `tier3@netheret.com`, `manager@netheret.com` and `admin@netheret.com`. The people and companies are made up.

The password isn't written here, because this file is on GitHub. It's in the "Start here" file of my submission. To choose your own password, run this command and paste the result into `password_hash` in the `users` table:

```
venv\Scripts\python -c "from werkzeug.security import generate_password_hash; print(generate_password_hash('your-new-password'))"
```

## If something goes wrong

| What you see | What to do |
|---|---|
| "python is not recognized" | Install Python from python.org and tick **Add python.exe to PATH**, or type `py` instead of `python` |
| `KeyError: 'SECRET_KEY'` | The `.env` file is missing. Do step 5 again |
| "Can't connect to MySQL server" | Start MySQL in the XAMPP Control Panel |
| "Unknown database 'servicehub'" | Do step 2 again |
| "Table 'customers' already exists" | The database is already there, so go to step 3 |
| "Access denied for user 'root'" | Your MySQL has a password. Add it to `get_db()` in `app.py` |

## Where things are

| File or folder | What's in it |
|---|---|
| `app.py` | Every page, the checks and the database queries |
| `templates/` | The HTML of each page. `base.html` is the layout they all share |
| `static/css/style.css` | All the styles. The colours are at the top |
| `static/js/` | Form checks, accessibility settings, the phone menu and Chart.js |
| `database/` | `schema.sql` makes the tables and `seed.sql` adds the sample data |
| `tests/` | The automated tests |
| `evidence/` | Screenshots and results from testing |
| `log-notes.md` | A record of every change, test, bug and source |

## Change something

| To change | Go to |
|---|---|
| How many hours staff have to fix a ticket | `SLA_HOURS` at the top of `app.py` |
| How many wrong passwords lock an account, and for how long | `MAX_FAILED_LOGINS` and `LOCK_MINUTES` at the top of `app.py` |
| The colours | `:root` at the top of `style.css` |
| The guides | The `kb_articles` table. Each line of `steps` is one step |

Then run the tests. MySQL must be on. They use a temporary database, so your own data isn't changed.

```
venv\Scripts\python -m pytest
```

## Before real customers use it

The prototype only runs on your own computer. A real launch also needs:

- HTTPS, so that nobody can read passwords on their way to the server
- a database account with its own password, instead of `root` with no password
- a proper web server such as Waitress, because Flask's own one is only for development
- regular backups of the database
- fixes for the two bugs that are still open (B195 and B197 in `log-notes.md`)

## Credits

Flask, PyMySQL, Flask-WTF, python-dotenv, pytest, Chart.js, and the fonts Lexend and OpenDyslexic. Parts of the code and these instructions were written with Claude (AI). `log-notes.md` and my Change and Source Log show who wrote what.
