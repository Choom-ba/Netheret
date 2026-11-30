from flask import Flask, render_template, request, session, redirect, url_for
from werkzeug.security import check_password_hash

app = Flask(__name__)

app.secret_key = "7t3rxnop§o2rm3r§p3[]rtmtoin3[§2nt2i§[nt3gme,tp'kto3[rtmr[§23mtr[23r§omrt2t0§84p7"

USERS = {
    "user@netheret.com": "scrypt:32768:8:1$ZhOdjjCLxK3zxgsi$8f477c39b5d5341219a304d5366945a71031a42c2e53d34c763c0da3b87adb3c16dd97f68e1c2e3f7ac0bdea2e163441587536e48b325312c9be724f6bfbfd16"
}

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/login", methods=["GET","POST"])
def login():
    error = None
    if request.method == "POST":
        email = request.form.get("email","").strip()
        password = request.form.get("password","").strip()

        if not email or not password:
            error = ("Please enter your email and password")
        else:
            stored_hash = USERS.get(email)
        
            if stored_hash is None or not check_password_hash(stored_hash, password):
                error = ("Incorrect email or password")
            else:
                session["user"] = email
                return redirect(url_for("dashboard"))

    return render_template("login.html", error=error)

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("home"))

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template ("dashboard.html")


if __name__ == "__main__":
    app.run(debug=True)

