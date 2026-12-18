# Netheret ServiceHub: a help desk website for an IT support company.
# This file has the settings, the pages (routes) and the error pages.

from flask import Flask, render_template, request, session, redirect, url_for, abort, flash, g
from flask_wtf.csrf import CSRFProtect, CSRFError
from werkzeug.security import check_password_hash 
import pymysql
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

# Read the secret settings from the .env file, which never goes on GitHub
load_dotenv()

# The customer's answer to "Can you still work?" decides the priority
PRIORITY_FROM_ANSWER = {"No": "High", "Slowly": "Medium", "Yes": "Low"}
# How many hours we have to fix a ticket (SLA = service level agreement)
SLA_HOURS = {"High": 4, "Medium": 8, "Low": 24}
# Wrong passwords allowed before an account is locked, and for how long
MAX_FAILED_LOGINS = 5
LOCK_MINUTES = 15
# The only statuses a ticket can have
TICKET_STATUSES = ["New", "In progress", "Scheduled", "Resolved", "Closed"]

app = Flask(__name__)

# The secret key signs the session cookie, so nobody can change it
app.secret_key = os.environ["SECRET_KEY"]
app.config["WTF_CSRF_TIME_LIMIT"] = None
# Every form must send a hidden token, so other websites can't send our forms
CSRFProtect(app)

# Open a connection to the MySQL database
def get_db():
    db = pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="servicehub",
        cursorclass=pymysql.cursors.DictCursor,
    )
    # Remember the connection, so close_db() can close it if the page crashes
    g.setdefault("connections", []).append(db)
    return db

# Flask runs this after every request, even one that crashed.
# A connection left open could keep rows locked
@app.teardown_request
def close_db(error):
    for db in g.pop("connections", []):
        if db.open:
            db.close()

# Save how many wrong passwords a user has had, and when their lock ends
def save_login_attempt(user_id, failed_logins, locked_until):
    db = get_db()
    with db.cursor() as cursor:
        cursor.execute(
            "UPDATE users SET failed_logins = %s, locked_until = %s WHERE user_id = %s",
            (failed_logins, locked_until, user_id),
        )
    db.commit()
    db.close()

# ---------- Home, log in and log out ----------

# The home page is open to everyone
@app.route("/")
def home():
    return render_template("home.html")

# Check the email and password, then open the right page for the user's role
@app.route("/login", methods=["GET","POST"])
def login():
    # error is for the whole form; errors has one message for each field
    error = None
    errors = {}
    if request.method == "POST":
        email = request.form.get("email","").strip()
        password = request.form.get("password","")

        # Check the form here too, because JavaScript can be switched off
        if not email:
            errors["email"] = "Enter your email address"
        elif "@" not in email or "." not in email or len(email) > 254:
            errors["email"] = "Enter an email address like name@company.co.uk"

        if len(password) < 12:
            errors["password"] = "Your password must be at least 12 characters"

        if not errors:
            db = get_db()
            with db.cursor() as cursor:
                # %s keeps what the user typed out of the SQL, which stops SQL injection
                cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
                user = cursor.fetchone()
            db.close()
        
            # Same message as a wrong password, so nobody can find out which emails exist
            if user is None:
                error = "Incorrect email or password"
            elif user["locked_until"] and user["locked_until"] > datetime.now():
                error = "Too many wrong passwords. Try again in 15 minutes."
            # Passwords are only stored as hashes, so compare with the hash
            elif not check_password_hash(user["password_hash"], password):
                fails = user["failed_logins"] + 1
                if fails >= MAX_FAILED_LOGINS:
                    save_login_attempt(user["user_id"], 0, datetime.now() + timedelta(minutes=LOCK_MINUTES))
                    error = "Too many wrong passwords. Try again in 15 minutes."
                else:
                    save_login_attempt(user["user_id"], fails, None)
                    error = "Incorrect email or password"
            else:
                # Right password: clear the count and remember who is logged in
                save_login_attempt(user["user_id"], 0, None)
                session["user"] = email
                session["role"] = user["role"]
                session["user_id"] = user["user_id"]
                session["customer_id"] = user["customer_id"]

                # Send each role to the page they use most
                if user["role"] == "customer":
                    return redirect(url_for("my_tickets"))
                elif user["role"] in ["tier1", "tier2", "tier3"]:
                    return redirect(url_for('queue'))
                else:
                    return redirect(url_for("dashboard"))

    return render_template("login.html", error=error, errors=errors)

# Forget who was logged in
@app.route("/logout")
def logout():
    session.pop("user", None)
    session.pop("role", None)
    session.pop("user_id", None)
    session.pop("customer_id", None)
    return redirect(url_for("home"))

# ---------- Dashboard ----------

# From here on, most pages start with the same two checks:
# 1. Not logged in: go to the log in page
# 2. Wrong role: 403, "Access denied"

# Ticket numbers and a chart for all staff
@app.route("/dashboard")
def dashboard():
    if "role" not in session:
        return redirect(url_for("login"))

    if session["role"] == "customer":
        abort(403)

    db = get_db()
    with db.cursor() as cursor:
        # SUM counts the rows where the test is true, because true is 1 in MySQL
        cursor.execute("""
            SELECT COUNT(*) AS logged,
                   SUM(status NOT IN ('Resolved', 'Closed')) AS open_tickets,
                   SUM(priority = 'High' AND status NOT IN ('Resolved', 'Closed')) AS high_open
            FROM tickets
        """)
        stats = cursor.fetchone()
        cursor.execute("""
            SELECT category, COUNT(*) AS total
            FROM tickets
            GROUP BY category
            ORDER BY total DESC
        """)
        by_type = cursor.fetchall()
    db.close()

    return render_template("dashboard.html", stats=stats,
            chart_labels=[row["category"] for row in by_type],
            chart_values=[row["total"] for row in by_type])

# ---------- My tickets and new requests ----------

# A customer only sees their own company's tickets
@app.route("/my-tickets")
def my_tickets():
    if "role" not in session:
        return redirect(url_for("login"))

    if session["role"] != "customer":
        abort(403)

    db = get_db()
    with db.cursor() as cursor:
        cursor.execute("""
            SELECT ticket_ref, title, status
            FROM tickets
            WHERE customer_id = %s
            ORDER BY created_at DESC
        """, (session["customer_id"],))
        tickets = cursor.fetchall()
    db.close()

    return render_template("customer/my_tickets.html", tickets=tickets)

# The form to report a problem. Customers use it for their own company,
# and staff use it for a customer who phones or emails
@app.route("/new-request", methods=["GET", "POST"])
def new_request():

    if "role" not in session:
        return redirect(url_for("login"))

    if session["role"] not in ["customer", "tier1", "tier2", "tier3", "manager"]:
        abort(403)

    # A customer's own company comes from their log in, never from the form
    customer_id = session["customer_id"]
    customers = []

    # Staff choose the customer from a list
    if session["role"] != "customer":
        db = get_db()
        with db.cursor() as cursor:
            cursor.execute("SELECT customer_id, company_name FROM customers ORDER BY company_name")
            customers = cursor.fetchall()
        db.close()

    errors = {}
    # Keep what was typed, so it's still there if the form has an error
    title = ""
    description = ""
    category = ""
    can_work = ""

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()

        category = request.form.get("category", "")
        can_work = request.form.get("can_work", "")

        if session["role"] != "customer":
            customer_id = request.form.get("customer_id", type=int)

            if customer_id not in [customer["customer_id"] for customer in customers]:
                errors["customer"] = "Choose the customer"

        # Only accept the real options, because a form can be changed in the browser
        if category not in ["Printer", "Email", "Network", "Accounts", "Other"]:
            errors["category"] = "Choose what the problem is about"

        if can_work not in PRIORITY_FROM_ANSWER:
            errors["can_work"] = "Choose Yes, Slowly or No"

        if len(title) < 5 or len(title) > 80:
            errors["title"] = "Give your request a short title"

        if len(description) < 20:
            errors["description"] = "Please add a little more detail (at least 20 characters)"
        elif len(description) > 2000:
            errors["description"] = "Your description must be 2000 characters or fewer"
    
        if not errors:
            # Work out the priority and the deadline from the customer's answer
            priority = PRIORITY_FROM_ANSWER[can_work]
            sla_due_at = datetime.now() + timedelta(hours=SLA_HOURS[priority])

            db = get_db()
            with db.cursor() as cursor:
                # Make the next ticket number, like NET-00005 (COALESCE gives 0 if there are none)
                cursor.execute("SELECT COALESCE(MAX(ticket_id), 0) + 1 AS next_id FROM tickets")
                next_id = cursor.fetchone()["next_id"]
                ticket_ref = "NET-" + str(next_id).zfill(5)

                cursor.execute("""
                    INSERT INTO tickets (ticket_ref, customer_id, title, description, category, priority, sla_due_at)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                """, (ticket_ref, customer_id, title, description, category, priority, sla_due_at))
                ticket_id = cursor.lastrowid

                # Show who logged it in the ticket's history
                if session["role"] != "customer":
                    cursor.execute(
                        "INSERT INTO ticket_updates (ticket_id, user_id, message) VALUES (%s, %s, %s)",
                        (ticket_id, session["user_id"], "Logged for the customer"),
                    )
            db.commit()
            db.close()

            # Go to another page after saving, so refreshing doesn't send the form twice
            if session["role"] != "customer":
                flash(ticket_ref + " has been logged")
                return redirect(url_for("ticket_details", ticket_id=ticket_id))

            flash("Thanks – your request has been sent. Your ticket number is " + ticket_ref)
            return redirect(url_for("my_tickets"))

    return render_template("customer/new_request.html", errors=errors, title=title, description=description, category=category, can_work=can_work, customers=customers, customer_id=customer_id)

# ---------- Tickets (staff only) ----------

# Every ticket, with the nearest deadline first
@app.route("/queue")
def queue():
    if "role" not in session:
        return redirect(url_for("login"))

    if session["role"] not in ["tier1", "tier2", "tier3", "manager"]:
        abort(403)

    db = get_db()
    with db.cursor() as cursor:
        cursor.execute("""
            SELECT t.ticket_id, t.ticket_ref AS ref, t.title, c.company_name AS customer,
                   t.priority, t.status, t.tier
            FROM tickets t
            JOIN customers c ON t.customer_id = c.customer_id
            ORDER BY t.sla_due_at
        """)
        tickets = cursor.fetchall()
    db.close()

    return render_template("staff/queue.html", tickets=tickets)

# One ticket: its details, history, matching guides and the status form
@app.route("/tickets/<int:ticket_id>", methods=["GET", "POST"])
def ticket_details(ticket_id):
    if "role" not in session:
        return redirect(url_for("login"))

    if session["role"] not in ["tier1", "tier2", "tier3", "manager"]:
        abort(403)

    db = get_db()
    with db.cursor() as cursor:
        # LEFT JOIN keeps the ticket even if nobody is assigned to it
        cursor.execute("""
            SELECT t.ticket_id, t.ticket_ref AS ref, t.title, t.description, t.category,
                   t.priority, t.status, t.tier, t.sla_due_at, t.created_at, t.resolved_at, t.assigned_to,
                   c.company_name AS customer, c.contact_phone AS phone,
                   u.full_name AS assigned_name
            FROM tickets t
            JOIN customers c ON t.customer_id = c.customer_id
            LEFT JOIN users u ON t.assigned_to = u.user_id
            WHERE t.ticket_id = %s
        """, (ticket_id,))
        ticket = cursor.fetchone()
        
        # The ticket's history, newest first
        cursor.execute("""
            SELECT tu.message, tu.created_at, u.full_name
            FROM ticket_updates tu
            JOIN users u ON tu.user_id = u.user_id
            WHERE tu.ticket_id = %s
            ORDER BY tu.update_id DESC
        """, (ticket_id,))
        updates = cursor.fetchall()

        # Approved guides in the same category as the ticket
        cursor.execute("""
            SELECT a.article_id, a.title
            FROM kb_articles a
            JOIN tickets t ON a.category = t.category
            WHERE t.ticket_id = %s AND a.approved = TRUE
            ORDER BY a.title
        """, (ticket_id,))
        guides = cursor.fetchall()

    db.close()

    if ticket is None:
        abort(404)

    error = None

    if request.method == "POST":
        new_status = request.form.get("status", "")

        if new_status not in TICKET_STATUSES:
            error = "Choose a status from the list"
        else:
            # Save when it was fixed, keeping the first time if there already is one.
            # Clear it if the ticket is opened again
            if new_status in ["Resolved", "Closed"]:
                resolved_at = ticket["resolved_at"] or datetime.now()
            else:
                resolved_at = None

            db = get_db()
            with db.cursor() as cursor:
                cursor.execute(
                    "UPDATE tickets SET status = %s, resolved_at = %s WHERE ticket_id = %s",
                    (new_status, resolved_at, ticket_id),
                )
            
                # Add the change to the ticket's history
                cursor.execute(
                    "INSERT INTO ticket_updates (ticket_id, user_id, message) VALUES (%s, %s, %s)",
                    (ticket_id, session["user_id"], "Status changed from " + ticket["status"] + " to " + new_status),
                )

            db.commit()
            db.close()

            flash(ticket["ref"] + " is now " + new_status)
            return redirect(url_for("ticket_details", ticket_id=ticket_id))

    return render_template("staff/ticket.html", ticket=ticket, statuses=TICKET_STATUSES, error=error, updates=updates, guides=guides)

# Assign the ticket to the person who is logged in.
# Only POST is allowed, because this changes the database
@app.route("/tickets/<int:ticket_id>/assign", methods=["POST"])
def assign_ticket(ticket_id):
    if "role" not in session:
        return redirect(url_for("login"))

    if session["role"] not in ["tier1", "tier2", "tier3", "manager"]:
        abort(403)

    db = get_db()
    with db.cursor() as cursor:
        cursor.execute("SELECT ticket_ref FROM tickets WHERE ticket_id = %s", (ticket_id,))
        ticket = cursor.fetchone()

        if ticket is None:
            db.close()
            abort(404)

        cursor.execute(
            "UPDATE tickets SET assigned_to = %s WHERE ticket_id = %s",
            (session["user_id"], ticket_id),
        )
    
        cursor.execute(
            "INSERT INTO ticket_updates (ticket_id, user_id, message, is_internal) VALUES (%s, %s, %s, TRUE)",
            (ticket_id, session["user_id"], "Assigned to themselves"),
        )

    db.commit()
    db.close()

    flash(ticket["ticket_ref"] + " is now assigned to you")
    return redirect(url_for("ticket_details", ticket_id=ticket_id))

# Pass a ticket up to the next tier, with a reason
@app.route("/tickets/<int:ticket_id>/escalate", methods=["GET", "POST"])
def escalate_ticket(ticket_id):
    if "role" not in session:
        return redirect(url_for("login"))

    if session["role"] not in ["tier1", "tier2", "tier3", "manager"]:
        abort(403)

    db = get_db()
    with db.cursor() as cursor:
        cursor.execute("SELECT ticket_id, ticket_ref AS ref, title, tier FROM tickets WHERE ticket_id = %s", (ticket_id,))
        ticket = cursor.fetchone()
    db.close()

    # Tier 3 is the highest, so it can't go any further
    if ticket is None or ticket["tier"] >= 3:
        abort(404)

    next_tier = ticket["tier"] + 1
    error = None
    reason = ""

    if request.method == "POST":
        reason = request.form.get("reason", "").strip()

        if len(reason) < 10 or len(reason) > 500:
            error = "Give a reason between 10 and 500 characters"
        else:
            message = "Escalated to tier " + str(next_tier) + ": " + reason

            db = get_db()
            with db.cursor() as cursor:
                # Nobody in the new tier has taken it yet, so clear assigned_to
                cursor.execute(
                    "UPDATE tickets SET tier = %s, assigned_to = NULL WHERE ticket_id = %s",
                    (next_tier, ticket_id),
                )
                cursor.execute(
                    "INSERT INTO ticket_updates (ticket_id, user_id, message, is_internal) VALUES (%s, %s, %s, TRUE)",
                    (ticket_id, session["user_id"], message),
                )
            db.commit()
            db.close()

            flash(ticket["ref"] + " has been escalated to tier " + str(next_tier))
            return redirect(url_for("ticket_details", ticket_id=ticket_id))

    return render_template("staff/escalate.html", ticket=ticket, next_tier=next_tier, error=error, reason=reason)

# ---------- Knowledge base and guided diagnosis ----------

# Search the approved articles by title
@app.route("/knowledge-base")
def knowledge_base():
    if "role" not in session:
        return redirect(url_for("login"))

    if session["role"] not in ["tier1", "tier2", "tier3", "manager"]:
        abort(403)

    search = request.args.get("q", "").strip()

    db = get_db()
    with db.cursor() as cursor:
        # % means "any text", so an empty search shows every article
        cursor.execute("""
            SELECT article_id, title, category, steps AS summary
            FROM kb_articles
            WHERE approved = TRUE AND title LIKE %s
            ORDER BY title
        """, ("%" + search + "%",))
        results = cursor.fetchall()
    db.close()

    return render_template("staff/knowledge_base.html", articles=results, search=search)


# Show one step of a guide at a time and ask if it fixed the problem
@app.route("/knowledge-base/<int:article_id>/guide")
def guide(article_id):
    if "role" not in session:
        return redirect(url_for("login"))

    if session["role"] not in ["tier1", "tier2", "tier3", "manager"]:
        abort(403)

    db = get_db()
    with db.cursor() as cursor:
        cursor.execute("""
            SELECT article_id, title, steps
            FROM kb_articles
            WHERE article_id = %s AND approved = TRUE
        """, (article_id,))
        article = cursor.fetchone()
    db.close()

    if article is None:
        abort(404)

    # Each line of the article is one step. The step and the result come from
    # the address, like ?step=2 or ?result=fixed
    steps = article["steps"].splitlines()
    step = request.args.get("step", 1, type=int)
    result = request.args.get("result", "")

    if step < 1 or step > len(steps):
        abort(404)

    return render_template("staff/guide.html", article=article, step=step, total=len(steps), instruction=steps[step - 1], result=result)

# ---------- Accessibility settings ----------

# The choices are saved in the browser by settings.js, not in the database
@app.route("/settings")
def settings():
    if "role" not in session:
        return redirect(url_for("login"))

    return render_template("settings.html")

# ---------- Engineer jobs ----------

# Visits that haven't been finished yet. Engineers see their own, managers see everyone's
@app.route("/jobs")
def jobs():
    if "role" not in session:
        return redirect(url_for("login"))

    if session["role"] not in ["tier2", "tier3", "manager"]:
        abort(403)

    db = get_db()
    with db.cursor() as cursor:
        # The AND line lets a manager see every job, and an engineer only their own
        cursor.execute("""
            SELECT j.job_id, j.start_time, j.end_time, c.company_name AS customer,
                   c.site_address AS address, j.task, u.full_name AS engineer
            FROM jobs j
            JOIN tickets t ON j.ticket_id = t.ticket_id
            JOIN customers c ON t.customer_id = c.customer_id
            JOIN users u ON j.engineer_id = u.user_id
            WHERE j.completed = FALSE
              AND (%s = 'manager' OR j.engineer_id = %s)
            ORDER BY j.start_time
        """, (session["role"], session["user_id"]))
        job_list = cursor.fetchall()
    db.close()

    return render_template("staff/jobs.html", jobs=job_list)

# The details for one visit, and the job sheet to fill in afterwards
@app.route("/jobs/<int:job_id>", methods=["GET", "POST"])
def job_brief(job_id):
    if "role" not in session:
        return redirect(url_for("login"))

    if session["role"] not in ["tier2", "tier3", "manager"]:
        abort(403)

    db = get_db()
    with db.cursor() as cursor:
        cursor.execute("""
            SELECT j.job_id, j.engineer_id, j.start_time, j.end_time, j.task, j.bring,
                   t.ticket_id, t.ticket_ref AS ticket,
                   c.company_name AS customer, c.site_address AS address
            FROM jobs j
            JOIN tickets t ON j.ticket_id = t.ticket_id
            JOIN customers c ON t.customer_id = c.customer_id
            WHERE j.job_id = %s
        """, (job_id,))
        job = cursor.fetchone()
    db.close()

    if job is None:
        abort(404)

    # Engineers can only open their own jobs, even if they type the address
    if session["role"] != "manager" and job["engineer_id"] != session["user_id"]:
        abort(403)

    errors = {}
    work = ""
    minutes = ""

    if request.method == "POST":
        work = request.form.get("work", "").strip()
        minutes = request.form.get("minutes", "").strip()

        if len(work) < 20:
            errors["work"] = "Describe the work in at least 20 characters"

        # isdigit() is checked first, because int() crashes if it isn't a number
        if not minutes.isdigit() or int(minutes) < 1 or int(minutes) > 600:
            errors["minutes"] = "Enter the time in minutes, from 1 to 600"

        if not errors:
            db = get_db()
            with db.cursor() as cursor:
                cursor.execute("""
                    UPDATE jobs
                    SET work_done = %s, minutes_spent = %s, completed = TRUE
                    WHERE job_id = %s
                """, (work, int(minutes),job_id ))
            db.commit()
            db.close()

            flash("Job sheet saved for job " + str(job["job_id"]))
            return redirect(url_for("jobs"))

    return render_template("staff/job_brief.html", job=job, errors=errors, work=work, minutes=minutes)

# ---------- Scheduler ----------

# See the booked visits and book an engineer
@app.route("/scheduler", methods=["GET", "POST"])
def scheduler():
    if "role" not in session:
        return redirect(url_for("login"))

    if session["role"] not in ["tier1", "tier2", "tier3", "manager"]:
        abort(403)

    error = None

    if request.method == "POST":
        ticket_id = request.form.get("ticket_id", "")
        engineer_id = request.form.get("engineer_id", "")
        date = request.form.get("date", "")
        start = request.form.get("start", "")
        end = request.form.get("end", "")

        # Times look like 09:30, so comparing them as text gives the right order
        if not date or not start or not end:
            error = "Choose a date, a start time and an end time"
        elif end <= start:
            error = "The end time must be after the start time"
        else:
            start_time = date + " " + start
            end_time = date + " " + end

            db = get_db()
            with db.cursor() as cursor:
                # Two visits clash if each one starts before the other one ends
                cursor.execute("""
                    SELECT COUNT(*) AS clashes
                    FROM jobs
                    WHERE engineer_id = %s AND completed = FALSE
                      AND start_time < %s AND end_time > %s
                """, (engineer_id, end_time, start_time))
                clashes = cursor.fetchone()["clashes"]

                # Check that the ticket and the engineer are real (only tier 2 and 3 do visits)
                cursor.execute("SELECT title FROM tickets WHERE ticket_id = %s", (ticket_id,))
                ticket = cursor.fetchone()

                cursor.execute("SELECT user_id FROM users WHERE user_id = %s AND role IN ('tier2', 'tier3')", (engineer_id,))
                engineer = cursor.fetchone()

                if ticket is None or engineer is None:
                    error = "Choose a ticket and an engineer from the lists"
                elif clashes > 0:
                    error = "This clashes with another job for this engineer"
                else:
                    task = ticket["title"]

                    cursor.execute("""
                        INSERT INTO jobs (ticket_id, engineer_id, start_time, end_time, task)
                        VALUES (%s, %s, %s, %s, %s)
                    """, (ticket_id, engineer_id, start_time, end_time, task))

                    cursor.execute("UPDATE tickets SET status = 'Scheduled' WHERE ticket_id = %s", (ticket_id,))
            db.commit()
            db.close()

            if error is None:
                # Show the date the UK way, like 11/01/2027
                booked_date = datetime.strptime(date, "%Y-%m-%d").strftime("%d/%m/%Y")
                flash("Engineer booked for " + booked_date + " " + start + "–" + end)
                return redirect(url_for("scheduler"))

    db = get_db()
    with db.cursor() as cursor:
        # The booked visits, then the choices for the two dropdown lists
        cursor.execute("""
            SELECT j.job_id, j.start_time, j.end_time, u.full_name AS engineer,
                   t.ticket_ref AS ticket, c.company_name AS customer
            FROM jobs j
            JOIN users u ON j.engineer_id = u.user_id
            JOIN tickets t ON j.ticket_id = t.ticket_id
            JOIN customers c ON t.customer_id = c.customer_id
            WHERE j.completed = FALSE
            ORDER BY u.full_name, j.start_time
        """)
        bookings = cursor.fetchall()

        cursor.execute("""
            SELECT ticket_id, ticket_ref, title
            FROM tickets
            WHERE status NOT IN ('Resolved', 'Closed')
            ORDER BY ticket_ref
        """)
        open_tickets = cursor.fetchall()

        cursor.execute("""
            SELECT user_id, full_name
            FROM users
            WHERE role IN ('tier2', 'tier3')
            ORDER BY full_name
        """)
        engineers = cursor.fetchall()
    db.close()

    return render_template("staff/scheduler.html", bookings=bookings, open_tickets=open_tickets, engineers=engineers, error=error)

# ---------- Security log ----------

# The last 100 times someone was refused a page, newest first
@app.route("/access-log")
def access_log():
    if "role" not in session:
        return redirect(url_for("login"))

    if session["role"] not in ["manager", "admin"]:
        abort(403)

    db = get_db()
    with db.cursor() as cursor:
        cursor.execute("""
            SELECT a.created_at, a.path, u.full_name, u.role
            FROM access_log a
            JOIN users u ON a.user_id = u.user_id
            ORDER BY a.log_id DESC
            LIMIT 100
        """)
        entries = cursor.fetchall()
    db.close()

    return render_template("staff/access_log.html", entries=entries)

# ---------- Error pages ----------

# Wrong role: save who tried to open which page, then show "Access denied"
@app.errorhandler(403)
def access_denied(error):
    db = get_db()
    with db.cursor() as cursor:
        cursor.execute(
            "INSERT INTO access_log (user_id, path) VALUES (%s, %s)",
            (session["user_id"], request.path[:255]),
        )
    db.commit()
    db.close()

    return render_template("403.html"), 403

# The page, or the ticket, job or guide, doesn't exist
@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404

# The form's hidden token was missing or wrong
@app.errorhandler(CSRFError)
def form_refused(error):
    return render_template("400.html"), 400

# Something crashed: show a friendly page with no technical details
@app.errorhandler(500)
def something_went_wrong(error):
    return render_template("500.html"), 500

# Start the app. Debug mode is only on if .env says FLASK_DEBUG=1
if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")