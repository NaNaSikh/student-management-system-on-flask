import json

from flask import Flask, render_template, request, redirect, jsonify

from Model import Student
from StudentService import get_students, get_student_with_id, add_student , delete_student, update_student

app = Flask(__name__)

@app.route("/")
def index():
    students = get_students()
    return render_template("index.html", students=students)


@app.route("/student/<int:id>")
def student_details(id):
    student = get_student_with_id(id)
    if student is None:
        return "Student not found", 404

    grades = json.loads(student["grades_json"])

    return render_template("student.html", student=student,  grades=grades)

@app.route("/add", methods=["GET"])
def add_student_form():
    return render_template("add_student.html")


@app.route("/add", methods=["POST"])
def add_new_student():
    first_name = request.form["name"]
    last_name = request.form["last_name"]
    date_of_birth = request.form["dob"]
    major = request.form["major"]
    personal_number = request.form["personal_number"]

    # grade as dictionary
    grade = {
        "math": request.form["math_grade"],
        "physics": request.form["physics_grade"]
    }

    try:
        student = Student(first_name, last_name, date_of_birth, major, personal_number, grade)
        add_student(student)
        return redirect("/")
    except ValueError as e:
        return jsonify({"message": str(e)}), 400


@app.route("/students" ,  methods=["GET"])
def get_all_student():
    students = get_students()

    student_list = []
    for s in students:
        student_list.append({
            "id": s["id"],
            "name": s["first_name"],
            "last_name": s["last_name"],
            "major": s["major"],
            "grades": json.loads(s["grades_json"])
        })

    return render_template("students_list.html", students=student_list)

@app.route("/student/delete/<int:id>" ,  methods=["DELETE"] )
def delete_student_by_id(id):
    delete_student(id)
    return jsonify({"message": "Student deleted successfully"}), 200


@app.route("/student/updateform/<int:id>")
def update_student_form(id):
    student = get_student_with_id(id)
    grades = json.loads(student["grades_json"])

    return render_template("edit_student.html", student=student, grades =  grades)


@app.route("/student/update/<int:id>", methods=["PUT"])
def update_student_data(id):  # need the id param here
    first_name = request.form["first_name"]
    last_name = request.form["last_name"]
    date_of_birth = request.form["date_of_birth"]
    major = request.form["major"]
    personal_number = request.form["personal_number"]

    grade = {
        "math": request.form["math_grade"],
        "physics": request.form["physics_grade"]
    }

    student = Student( first_name, last_name, date_of_birth, major, personal_number, grade)
    update_student(student, id)
    return jsonify({"message": "Student Updated successfully"}), 200



if __name__ == "__main__":
    app.run(debug=True)
