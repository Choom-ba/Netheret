from flask import Flask, render_template, request, session, redirect, url_for, abort, flash
from werkzeug.security import check_password_hash 
import pymysql

app = Flask(__name__)

app.secret_key = "7t3rxnop§o2rm3r§p3[]rtmtoin3[§2nt2i§[nt3gme,tp'kto3[rtmr[§23mtr[23r§omrt2t0§84p7"

def get_db():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="servicehub",
        cursorclass=pymysql.cursors.DictCursor,
    )

TEST_HASH = "scrypt:32768:8:1$y026LMitqHTCUFGQ$310a10afc661dbe516c385fbbb3f94ee6d6c8d0a48fdbcb983701b2101eef36e16aa3f2d80e6533405f99a4c3c25bd52075ca65c636387c8fd44f9834a8920e7"

USERS = {
    "customer@netheret.com": {"hash": TEST_HASH, "role": "customer"},
    "tier1@netheret.com": {"hash": TEST_HASH, "role": "tier1"},
    "tier2@netheret.com": {"hash": TEST_HASH, "role": "tier2"},
    "tier3@netheret.com": {"hash": TEST_HASH, "role": "tier3"},
    "manager@netheret.com": {"hash": TEST_HASH, "role": "manager"},
    "admin@netheret.com": {"hash": TEST_HASH, "role": "admin"}
}

TICKETS = [
    {"ref": "NH-1001", "title": "Printer offline", "customer": "Acme Dental", "priority": "High", "status": "Open", "tier": 1},
    {"ref": "NH-1002", "title": "Email not syncing", "customer": "Bolton Builders", "priority": "Medium", "status": "In progress", "tier": 2},
    {"ref": "NH-1003", "title": "New starter needs an account", "customer": "Acme Dental", "priority": "Low", "status": "Open", "tier": 1},
    {"ref": "NH-1004", "title": "Server room switch failing", "customer": "Carter & Co Solicitors", "priority": "High", "status": "Escalated", "tier": 3},
]
ARTICLES = [
    {"title": "Reset a user's password", "category": "Accounts", "summary": "Steps to reset a password in the admin portal."},
    {"title": "Printer shows offline", "category": "Printers", "summary": "Check the cable, restart the print spooler, re-add the printer."},
    {"title": "Email not syncing on phone", "category": "Email", "summary": "Remove and re-add the account; check the server settings."},
]

JOBS = [
    {"ref": "JB-201", "ticket": "NH-1004", "customer": "Carter & Co Solicitors", "address": "14 King Street, Manchester M2 4LQ", "time": "09:00", "task": "Replace failing server room switch", "bring": "Spare 24-port switch, patch cables"},
    {"ref": "JB-202", "ticket": "NH-1001", "customer": "Acme Dental", "address": "3 Oak Road, Salford M6 8BT", "time": "11:30", "task": "Printer offline after remote fixes failed", "bring": "USB cable, printer drivers on USB stick"},
    {"ref": "JB-203", "ticket": "NH-1002", "customer": "Bolton Builders", "address": "Unit 7, Mill Lane, Bolton BL1 2EH", "time": "14:00", "task": "Set up email on site phones", "bring": "Account details sheet"},
]

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/login", methods=["GET","POST"])
def login():
    error = None
    errors = {}
    if request.method == "POST":
        email = request.form.get("email","").strip()
        password = request.form.get("password","").strip()

        if not email:
            errors["email"] = "Enter your email address"
        elif "@" not in email or "." not in email or len(email) > 254:
            errors["email"] = "Enter an email address like name@company.co.uk"

        if len(password) < 12:
            errors["password"] = "Your password must be at least 12 characters"

        if not errors:
            db = get_db()
            with db.cursor() as cursor:
                cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
                user = cursor.fetchone()
            db.close()
        
            if user is None or not check_password_hash(user["password_hash"], password):
                error = ("Incorrect email or password")
            else:
                session["user"] = email
                session["role"] = user["role"]

                if user["role"] == "customer":
                    return redirect(url_for("my_tickets"))
                elif user["role"] in ["tier1", "tier2", "tier3"]:
                    return redirect(url_for('queue'))
                else:
                    return redirect(url_for("dashboard"))

    return render_template("login.html", error=error, errors=errors)

@app.route("/logout")
def logout():
    session.pop("user", None)
    session.pop("role", None)
    return redirect(url_for("home"))

@app.route("/dashboard")
def dashboard():
    if "role" not in session:
        return redirect(url_for("login"))

    if session["role"] == "customer":
        abort(403)

    return render_template ("dashboard.html")

@app.route("/my-tickets")
def my_tickets():
    if "role" not in session:
        return redirect(url_for("login"))

    if session["role"] != "customer":
        abort(403)

    return render_template ("customer/my_tickets.html")

@app.route("/new-request", methods=["GET", "POST"])
def new_request():

    if "role" not in session:
        return redirect(url_for("login"))

    if session["role"] != "customer":
        abort(403)

    errors = {}
    title = ""
    description = ""

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()

        if len(title) < 5 or len(title) > 80:
            errors["title"] = "Give your request a short title"

        if len(description) < 20:
            errors["description"] = "Please add a little more detail (at least 20 characters)"
        elif len(description) > 2000:
            errors["description"] = "Your description must be 2000 characters or fewer"
    
        if not errors:
            flash("Your request has been sent")
            return redirect(url_for("my_tickets"))

    return render_template("customer/new_request.html", errors=errors, title=title, description=description)

@app.route("/queue")
def queue():
    if "role" not in session:
        return redirect(url_for("login"))

    if session["role"] not in ["tier1", "tier2", "tier3", "manager"]:
        abort(403)

    return render_template("staff/queue.html", tickets=TICKETS)

@app.route("/knowledge-base")
def knowledge_base():
    if "role" not in session:
        return redirect(url_for("login"))

    if session["role"] not in ["tier1", "tier2", "tier3", "manager"]:
        abort(403)

    search = request.args.get("q", "").strip()

    results = []
    for article in ARTICLES:
        if search.lower() in article["title"].lower():
            results.append(article)

    return render_template("staff/knowledge_base.html", articles=results, search=search)

@app.route("/settings")
def settings():
    if "role" not in session:
        return redirect(url_for("login"))

    return render_template("settings.html")

@app.route("/jobs")
def jobs():
    if "role" not in session:
        return redirect(url_for("login"))

    if session["role"] not in ["tier3", "manager"]:
        abort(403)

    return render_template("staff/jobs.html", jobs=JOBS)

@app.route("/jobs/<ref>", methods=["GET", "POST"])
def job_brief(ref):
    if "role" not in session:
        return redirect(url_for("login"))

    if session["role"] not in ["tier3", "manager"]:
        abort(403)

    for job in JOBS:
        if job["ref"] == ref:
            errors = {}
            work = ""
            minutes = ""

            if request.method == "POST":
                work = request.form.get("work", "").strip()
                minutes = request.form.get("minutes", "").strip()

                if len(work) < 20:
                    errors["work"] = "Describe the work in at least 20 characters"

                if not minutes.isdigit() or int(minutes) < 1 or int(minutes) > 600:
                    errors["minutes"] = "Enter the time in minutes, from 1 to 600"

                if not errors:
                    flash("Job sheet saved for " + job["ref"])
                    return redirect(url_for("jobs"))
                
            return render_template("staff/job_brief.html", job=job, errors=errors, work=work, minutes=minutes)

    abort(404)

@app.errorhandler(403)
def access_denied(error):
    return render_template("403.html"), 403

@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404

if __name__ == "__main__":
    app.run(debug=True)