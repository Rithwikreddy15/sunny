from flask import jsonify

from models.student_model import Student
from models.course_model import Course
from models.admission_application_model import AdmissionApplication


def get_dashboard_summary():
    total_students = Student.query.count()
    total_courses = Course.query.count()
    total_applications = AdmissionApplication.query.count()
    approved_applications = AdmissionApplication.query.filter_by(
        application_status='Approved'
    ).count()

    return jsonify({
        "total_students": total_students,
        "total_courses": total_courses,
        "total_applications": total_applications,
        "approved_applications": approved_applications
    }), 200
