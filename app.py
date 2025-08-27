from flask import Flask, render_template, request, redirect, session, url_for
import random, datetime

app = Flask(__name__)
app.secret_key = "change-me"

@app.route("/")
def index():
    session.setdefault("gold", 0)
    session.setdefault("log", [])
    return render_template("index.html", gold=session["gold"], log=list(reversed(session["log"])))

@app.route("/process_money", methods=["POST"])
def process_money():
    b = request.form.get("building")
    if b == "reset":
        session.clear()
        return redirect(url_for("index"))
    ranges = {"farm": (10, 20), "cave": (5, 10), "house": (2, 5), "casino": (-50, 50)}
    lo, hi = ranges[b]
    amount = random.randint(lo, hi)
    session["gold"] = session.get("gold", 0) + amount
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = {"text": (f"Earned {amount} golds from the {b}! ({ts})" if amount >= 0 else f"Entered a casino and lost {abs(amount)} golds... ({ts})"),
             "type": ("gain" if amount >= 0 else "loss")}
    log = session.get("log", [])
    log.append(entry)
    session["log"] = log
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)