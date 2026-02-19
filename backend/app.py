from visualizations.dept_charts import plot_department_avg_marks_dotplot
import matplotlib.pyplot as plt

from visualizations.sem_charts import plot_semester_performance_trend

from visualizations.sem_charts import plot_cumulative_attendance_vs_marks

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
    get_department_avg_marks,
    get_semester_performance,
    get_attendance_vs_marks,
    get_pass_fail_stats,
    get_subject_difficulty,
    get_student_semester_performance,
    get_student_overall_summary,
    get_student_weak_subjects,
    get_student_pass_fail_trend,
    get_student_attendance_vs_marks
)

from flask import Flask
import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static")
)

# Secret key for session management
app.secret_key = 'your_secret_key_change_this_in_production'

# Login required decorator
def login_required(f):
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'student_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# combined data

@app.route("/")
def home():
    if 'student_id' not in session:
        return redirect(url_for('login'))
    return render_template("index.html")


@app.route("/branch-analysis")
@login_required
def branch_analysis():
    return render_template("branch_analysis.html")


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

from flask import request, redirect, url_for

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        student_id = request.form.get("student_id")
        password = request.form.get("password")
        
        # Simple authentication (in production, use proper database and hashing)
        # For demo: any student_id with password "password" is valid
        if student_id and password == "password":
            # Validate if student exists in database
            if validate_student_id(int(student_id)):
                session['student_id'] = int(student_id)
                return redirect(url_for('select_student'))
            else:
                return render_template("login.html", error="Student ID not found in system")
        else:
            return render_template("login.html", error="Invalid credentials")
    
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route("/select-student")
@login_required
def select_student():
    return render_template("select_student.html")


@app.route("/go-to-dashboard", methods=["POST"])
@login_required
def go_to_dashboard():
    student_id = request.form["student_id"]
    return redirect(url_for("student_dashboard", student_id=student_id))

@app.route("/student/<int:student_id>/dashboard")
@login_required
def student_dashboard(student_id):
    summary = get_student_overall_summary(student_id)
    return render_template(
        "student_dashboard.html",
        student_id=student_id,
        summary=summary
    )

if __name__ == "__main__":
    app.run(debug=True)
