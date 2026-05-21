from flask import jsonify
from database.db import db

from models.student_model import Student
from models.course_model import Course
from models.course_registration_model import CourseRegistration


def get_dashboard_summary():
    total_students = Student.query.count()
    total_courses = Course.query.count()
    total_registrations = CourseRegistration.query.count()
    approved_registrations = CourseRegistration.query.filter(
        CourseRegistration.registration_status.in_(
            ['Approved - Payment Pending', 'Payment Submitted',
             'Payment Verified', 'Fully Approved']
        )
    ).count()
    pending_registrations = CourseRegistration.query.filter_by(
        registration_status='Pending Review'
    ).count()
    rejected_registrations = CourseRegistration.query.filter_by(
        registration_status='Rejected'
    ).count()
    pending_payments = 0
    verified_payments = 0
    rejected_payments = 0
    total_revenue = 0.0

    from models.payment_model import Payment
    pending_payments = Payment.query.filter_by(
        payment_status='Pending Verification'
    ).count()
    verified_payments = Payment.query.filter_by(
        payment_status='Verified'
    ).count()
    rejected_payments = Payment.query.filter_by(
        payment_status='Rejected'
    ).count()
    total_revenue = (
        db.session.query(db.func.sum(Payment.amount_paid))
        .filter_by(payment_status='Verified').scalar() or 0.0
    )

    return jsonify({
        "total_students": total_students,
        "total_courses": total_courses,
        "total_applications": total_registrations,
        "approved_applications": approved_registrations,
        "pending_registrations": pending_registrations,
        "rejected_registrations": rejected_registrations,
        "pending_payments": pending_payments,
        "verified_payments": verified_payments,
        "rejected_payments": rejected_payments,
        "total_revenue": float(total_revenue)
    }), 200
