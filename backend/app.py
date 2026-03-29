import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from visualizations.dept_charts import plot_department_avg_marks_dotplot
import matplotlib.pyplot as plt

from visualizations.sem_charts import plot_semester_performance_trend

from visualizations.sem_charts import plot_cumulative_attendance_vs_marks
from visualizations.sem_charts import plot_pass_fail_stats

from visualizations.subject_charts import plot_subject_difficulty_filtered

from visualizations.student_chart import plot_student_semester_trend

from visualizations.student_chart import plot_student_pass_fail

from visualizations.student_chart import plot_student_pass_fail_donut

from flask import render_template
from visualizations.student_chart import plot_student_attendance_vs_marks
from visualizations.student_chart import plot_student_weak_subjects
from backend.utils import validate_student_id, dataframe_to_json, error_response
from flask import Flask, jsonify, send_file
import io
from flask import request, session, redirect, url_for
from backend.data_access import (
    add_student_performance_record,
    create_student,
    get_department_avg_marks,
    get_departments,
    get_next_student_id,
    get_semester_performance,
    get_semesters,
    get_attendance_vs_marks,
    get_pass_fail_stats,
    get_subjects,
    get_subject_difficulty,
    get_student_semester_performance,
    get_student_overall_summary,
    get_student_weak_subjects,
    get_student_pass_fail_trend,
    get_student_attendance_vs_marks,
    get_time_entries,
    student_exists
)
from functools import wraps
from mysql.connector import Error

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TEACHER_USERNAME = "teacher"
TEACHER_PASSWORD = "teacher123"

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static")
)

# Secret key for session management
app.secret_key = 'your_secret_key_change_this_in_production'

# Login required decorators
def role_required(*roles):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if session.get("role") not in roles:
                return redirect(url_for('login'))
            return f(*args, **kwargs)
        return decorated_function
    return decorator


def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'role' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# combined data

@app.route("/", methods=["GET", "POST"])
def home():
    if 'role' not in session:
        return redirect(url_for('login'))

    message = None
    error = None
    role = session.get("role")
    suggested_student_id = None

    if role == "teacher":
        suggested_student_id = get_next_student_id()
        if request.method == "POST":
            form_type = request.form.get("form_type")
            try:
                if form_type == "student":
                    student_id = int(request.form["student_id"])
                    if student_exists(student_id):
                        error = (
                            f"Student ID {student_id} already exists. "
                            f"Try the next available ID: {suggested_student_id}."
                        )
                    else:
                        create_student(
                            student_id=student_id,
                            student_name=request.form["student_name"].strip(),
                            gender=request.form["gender"],
                            department_id=int(request.form["department_id"]),
                            admission_year=int(request.form["admission_year"])
                        )
                        message = "New student profile added successfully."
                        suggested_student_id = get_next_student_id()
                elif form_type == "performance":
                    add_student_performance_record(
                        student_id=int(request.form["student_id"]),
                        subject_id=int(request.form["subject_id"]),
                        semester_id=int(request.form["semester_id"]),
                        time_id=int(request.form["time_id"]),
                        attendance_percentage=int(request.form["attendance_percentage"]),
                        marks=int(request.form["marks"])
                    )
                    message = "Student performance record added successfully."
                else:
                    error = "Unsupported form submission."
            except Error as exc:
                error = f"Database error: {exc.msg}"
            except ValueError:
                error = "Please enter valid numeric values in the required fields."

    requested_student_id = request.args.get("student_id", "").strip()
    active_student_id = session.get("student_id")
    student_summary = None
    student_error = None

    if role == "student":
        if requested_student_id:
            try:
                active_student_id = int(requested_student_id)
            except ValueError:
                student_error = "Enter a valid numeric student ID."

        if active_student_id and student_error is None:
            student_summary = get_student_overall_summary(active_student_id)

    return render_template(
        "portal_single_page.html",
        role=role,
        current_student_id=session.get("student_id"),
        active_student_id=active_student_id,
        student_summary=student_summary,
        student_error=student_error,
        departments=get_departments().to_dict(orient="records") if role == "teacher" else [],
        subjects=get_subjects().to_dict(orient="records") if role == "teacher" else [],
        semesters=get_semesters().to_dict(orient="records") if role == "teacher" else [],
        time_entries=get_time_entries().to_dict(orient="records") if role == "teacher" else [],
        suggested_student_id=suggested_student_id,
        message=message,
        error=error
    )


@app.route("/branch-analysis")
@login_required
def branch_analysis():
    return redirect(url_for("home") + "#branch-analysis")


@app.route("/department-performance")
def department_performance():
    df = get_department_avg_marks()
    return jsonify(df.to_dict(orient="records"))

@app.route("/semester-performance")
def semester_performance():
    df = get_semester_performance()
    return jsonify(df.to_dict(orient="records"))

@app.route("/attendance-vs-marks")
def attendance_vs_marks():
    df= get_attendance_vs_marks()
    return jsonify(df.to_dict(orient="records"))

@app.route("/pass-fail-stats")
def pass_fail_stats():
    df = get_pass_fail_stats()
    return jsonify(df.to_dict(orient="records"))

@app.route("/subject-difficulty")
def subject_difficulty():
    df = get_subject_difficulty()
    return jsonify(df.to_dict(orient="records"))

# student individual data  

@app.route("/student/<int:student_id>/semester-performance")
def student_semester(student_id):
    if not validate_student_id(student_id):
        return jsonify(error_response("Invalid student ID")), 400
    
    df = get_student_semester_performance(student_id)
    return jsonify(df.to_dict(orient="records"))

@app.route("/student/<int:student_id>/overall-summary")
def student_overall_summary(student_id): 
    if not validate_student_id(student_id):
        return jsonify(error_response("Invalid student ID")), 400
       
    df = get_student_overall_summary(student_id)
    return jsonify(df.to_dict(orient="records"))

@app.route("/student/<int:student_id>/weak-subjects")
def student_weak_subjects(student_id):
    if not validate_student_id(student_id):
        return jsonify(error_response("Invalid student ID")), 400
    
    df = get_student_weak_subjects(student_id)
    return jsonify(df.to_dict(orient="records"))

@app.route("/student/<int:student_id>/pass-fail-trend")
def student_pass_fail_trend(student_id):
    if not validate_student_id(student_id):
        return jsonify(error_response("Invalid student ID")), 400
    
    df = get_student_pass_fail_trend(student_id)
    return jsonify(df.to_dict(orient="records"))

@app.route("/student/<int:student_id>/attendance-vs-marks")
def student_attendance_vs_marks(student_id):  
    if not validate_student_id(student_id):
        return jsonify(error_response("Invalid student ID")), 400
      
    df = get_student_attendance_vs_marks(student_id)
    return jsonify(df.to_dict(orient="records"))


# ROUTES FOR THE CHARTS COMBINED 

@app.route("/charts/department-avg-dotplot")
def department_avg_dotplot():
    fig = plot_department_avg_marks_dotplot()
    img = io.BytesIO()
    fig.savefig(img, format="png", bbox_inches="tight")
    img.seek(0)
    plt.close(fig)
    return send_file(img, mimetype="image/png")

@app.route("/charts/semester-performance")
def semester_performance_chart():
    fig = plot_semester_performance_trend()
    img = io.BytesIO()
    fig.savefig(img, format="png", bbox_inches="tight")
    img.seek(0)
    plt.close(fig)
    return send_file(img, mimetype="image/png")

@app.route("/charts/attendance-vs-marks")
def attendance_vs_marks_chart():
    fig = plot_cumulative_attendance_vs_marks()
    img = io.BytesIO()
    fig.savefig(img, format="png", bbox_inches="tight")
    img.seek(0)
    plt.close(fig)
    return send_file(img, mimetype="image/png")

@app.route("/charts/subjects")
def subject_difficulty_filtered_chart():
    mode = request.args.get("mode", "all")     # hard / easy / all
    limit = request.args.get("limit")

    limit = int(limit) if limit else None

    fig = plot_subject_difficulty_filtered(mode=mode, limit=limit)

    img = io.BytesIO()
    fig.savefig(img, format="png", bbox_inches="tight")
    img.seek(0)
    plt.close(fig)

    return send_file(img, mimetype="image/png")

@app.route("/charts/branch-department-analysis")
def branch_department_analysis_chart():
    fig = plot_department_avg_marks_dotplot()
    img = io.BytesIO()
    fig.savefig(img, format="png", bbox_inches="tight")
    img.seek(0)
    plt.close(fig)
    return send_file(img, mimetype="image/png")


@app.route("/charts/pass-fail-stats-visual")
def pass_fail_stats_chart():
    fig = plot_pass_fail_stats()
    img = io.BytesIO()
    fig.savefig(img, format="png", bbox_inches="tight")
    img.seek(0)
    plt.close(fig)
    return send_file(img, mimetype="image/png")

# ROUTES FOR INDIVIDUAL STUDENT CHARTS

@app.route("/charts/student/<int:student_id>/semester-performance")
def student_semester_chart(student_id):
    fig = plot_student_semester_trend(student_id)
    img = io.BytesIO()
    fig.savefig(img, format="png", bbox_inches="tight")
    img.seek(0)
    plt.close(fig)
    return send_file(img, mimetype="image/png")

@app.route("/charts/student/<int:student_id>/attendance-vs-marks")
def student_attendance_vs_marks_chart(student_id):
    fig = plot_student_attendance_vs_marks(student_id)

    img = io.BytesIO()
    fig.savefig(img, format="png", bbox_inches="tight")
    img.seek(0)
    plt.close(fig)

    return send_file(img, mimetype="image/png")

@app.route("/charts/student/<int:student_id>/weak-subjects")
def student_weak_subjects_chart(student_id):
    fig = plot_student_weak_subjects(student_id)
    img = io.BytesIO()
    fig.savefig(img, format="png", bbox_inches="tight")
    img.seek(0)
    plt.close(fig)
    return send_file(img, mimetype="image/png")

# for pass fail trend chart
@app.route("/charts/student/<int:student_id>/pass-fail")
def student_pass_fail_chart(student_id):
    fig = plot_student_pass_fail(student_id)

    img = io.BytesIO()
    fig.savefig(img, format="png", bbox_inches="tight")
    img.seek(0)
    plt.close(fig)

    return send_file(img, mimetype="image/png")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        role = request.form.get("role")
        login_id = request.form.get("login_id", "").strip()
        password = request.form.get("password")

        if role == "student":
            try:
                student_id = int(login_id)
            except ValueError:
                return render_template(
                    "login_portal.html",
                    error="Enter a valid student ID for student login."
                )

            # Demo authentication for students.
            if password == "password" and validate_student_id(student_id):
                session.clear()
                session['role'] = 'student'
                session['student_id'] = student_id
                return redirect(url_for('select_student'))
            return render_template(
                "login_portal.html",
                error="Invalid student login. Use a numeric student ID and the student password."
            )

        if role == "teacher":
            if login_id.lower() == TEACHER_USERNAME and password == TEACHER_PASSWORD:
                session.clear()
                session['role'] = 'teacher'
                session['teacher_name'] = "Teacher"
                return redirect(url_for('teacher_add_student'))
            return render_template(
                "login_portal.html",
                error="Invalid teacher login. Check the teacher username and password."
            )

        return render_template("login_portal.html", error="Choose whether you are logging in as a student or teacher.")
    
    return render_template("login_portal.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route("/select-student")
@login_required
def select_student():
    return redirect(url_for("home") + "#student-analytics")


@app.route("/teacher/add-student", methods=["GET", "POST"])
@role_required("teacher")
def teacher_add_student():
    return redirect(url_for("home") + "#teacher-tools")


@app.route("/go-to-dashboard", methods=["POST"])
@login_required
def go_to_dashboard():
    student_id = request.form["student_id"]
    return redirect(url_for("home", student_id=student_id) + "#student-analytics")

@app.route("/student/<int:student_id>/dashboard")
@login_required
def student_dashboard(student_id):
    return redirect(url_for("home", student_id=student_id) + "#student-analytics")

if __name__ == "__main__":
    app.run(debug=True)
