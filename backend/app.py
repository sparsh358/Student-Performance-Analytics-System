from visualizations.dept_charts import plot_department_avg_marks_dotplot
import matplotlib.pyplot as plt

from visualizations.sem_charts import plot_semester_performance_trend

from visualizations.sem_charts import plot_cumulative_attendance_vs_marks

from visualizations.subject_charts import plot_subject_difficulty_filtered

from backend.utils import validate_student_id, dataframe_to_json, error_response
from flask import Flask, jsonify, send_file
import io
from flask import request 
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

app = Flask(__name__)


@app.route("/")
def home():
    return "Student Performance Analytics Backend is Running"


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


# ROUTES FOR THE CHARTS 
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


if __name__ == "__main__":
    app.run(debug=True)
