from flask import Flask, render_template

app = Flask(__name__)

@app.route("/result")
def result():
    student_name = "Kala"
    subjects = [
        {"name": "Math", "marks": 95},
        {"name": "Science", "marks": 88},
        {"name": "English", "marks": 76},
        {"name": "History", "marks": 65}
    ]

    # Example: simple grading logic based on average
    average = sum(sub["marks"] for sub in subjects) / len(subjects)

    if average >= 85:
        grade = "A"
    elif average >= 70:
        grade = "B"
    else:
        grade = "C"

    return render_template("result.html",
                           student_name=student_name,
                           subjects=subjects,
                           grade=grade)


if __name__ == "__main__":
    app.run(debug=True)
