from flask import jsonify

from models.student_model import Student
from models.course_model import Course
from models.course_registration_model import CourseRegistration


def get_dashboard_summary():
    total_students = Student.query.count()
    total_courses = Course.query.count()
    total_registrations = CourseRegistration.query.count()
    approved_registrations = CourseRegistration.query.filter_by(
        registration_status='Approved'
    ).count()
    pending_registrations = CourseRegistration.query.filter_by(
        registration_status='Pending'
    ).count()
    rejected_registrations = CourseRegistration.query.filter_by(
        registration_status='Rejected'
    ).count()

    return jsonify({
        "total_students": total_students,
        "total_courses": total_courses,
        "total_applications": total_registrations,
        "approved_applications": approved_registrations,
        "pending_registrations": pending_registrations,
        "rejected_registrations": rejected_registrations
    }), 200
