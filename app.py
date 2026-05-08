from flask import Flask, render_template

app = Flask(__name__)

# =========================
# HOME / DASHBOARD
# =========================
@app.route("/")
def home():
    return render_template("dashboard.html")


# =========================
# LOGIN
# =========================
@app.route("/login")
def login():
    return render_template("login.html")


# =========================
# LA NOSTRA UNIVERSITÀ
# =========================
@app.route("/universita")
def universita():
    return render_template("universita.html")


# =========================
# AVVIO SERVER FLASK
# =========================
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)