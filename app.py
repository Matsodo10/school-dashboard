from flask import Flask, render_template, request, session
from grades import final_grade, status

app = Flask(__name__)
app.secret_key = "schule"

subjects = [
    "Mathematik", "Deutsch", "Latein", "Englisch", "Physik",
    "Chemie", "Politik/Wirtschaft", "Sport",
    "Religion", "Informatik", "Kunst", "Geschichte"
]

@app.before_request
def init_data():
    if "grades" not in session:
        session["grades"] = {
            s: {"written": [], "oral": []} for s in subjects
        }

@app.route("/", methods=["GET", "POST"])
def dashboard():

    if request.method == "POST":
        subject = request.form["subject"]
        kind = request.form["kind"]
        note = request.form["note"]

        session["grades"][subject][kind].append(note)
        session.modified = True

    results = {}
    for s, g in session["grades"].items():
        grade = final_grade(g["written"], g["oral"])
        if grade:
            results[s] = {
                "grade": grade,
                "status": status(grade)
            }

    return render_template(
        "dashboard.html",
        subjects=subjects,
        grades=session["grades"],
        results=results
    )

@app.route("/subject/<name>")
def subject_detail(name):
    data = session["grades"][name]
    grade = final_grade(data["written"], data["oral"])

    return render_template(
        "subject.html",
        subject=name,
        data=data,
        grade=grade,
        status=status(grade)
    )

app.run(host="0.0.0.0", port=81, debug=True)
