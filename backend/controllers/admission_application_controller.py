from flask import jsonify, request

from database.db import db
from models.admission_application_model import AdmissionApplication
from models.student_model import Student
from models.course_model import Course


VALID_APPLICATION_STATUSES = {'Pending', 'Approved', 'Rejected', 'Waitlisted'}
VALID_PAYMENT_STATUSES = {'Pending', 'Paid', 'Failed'}


def create_application():
    data = request.get_json() or {}

    student_id = data.get('student_id')
    course_id = data.get('course_id')
    remarks = (data.get('remarks') or '').strip()

    if not student_id or not course_id:
        return jsonify({
            "success": False,
            "message": "student_id and course_id are required"
        }), 400

    student = Student.query.get(student_id)
    if not student:
        return jsonify({
            "success": False,
            "message": "Student not found"
        }), 404

    course = Course.query.get(course_id)
    if not course:
        return jsonify({
            "success": False,
            "message": "Course not found"
        }), 404

    existing = AdmissionApplication.query.filter_by(
        student_id=student_id,
        course_id=course_id
    ).first()

    if existing:
        return jsonify({
            "success": False,
            "message": "Student already applied to this course"
        }), 400

    application = AdmissionApplication(
        student_id=student_id,
        course_id=course_id,
        application_status='Pending',
        payment_status='Pending',
        remarks=remarks
    )

    db.session.add(application)
    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Application submitted successfully"
    }), 201


def get_applications():
    student_id = request.args.get('student_id', type=int)
    course_id = request.args.get('course_id', type=int)

    query = AdmissionApplication.query
    if student_id:
        query = query.filter(AdmissionApplication.student_id == student_id)
    if course_id:
        query = query.filter(AdmissionApplication.course_id == course_id)

    applications = query.order_by(AdmissionApplication.id.desc()).all()

    response = []
    for application in applications:
        response.append({
            "id": application.id,
            "student_id": application.student_id,
            "student_name": application.student.full_name if application.student else None,
            "course_id": application.course_id,
            "course_name": application.course.course_name if application.course else None,
            "application_status": application.application_status,
            "application_date": application.application_date.isoformat() if application.application_date else None,
            "payment_status": application.payment_status,
            "remarks": application.remarks
        })

    return jsonify(response), 200


def get_application_by_id(application_id):
    application = AdmissionApplication.query.get(application_id)

    if not application:
        return jsonify({
            "success": False,
            "message": "Application not found"
        }), 404

    return jsonify({
        "id": application.id,
        "student_id": application.student_id,
        "student_name": application.student.full_name if application.student else None,
        "course_id": application.course_id,
        "course_name": application.course.course_name if application.course else None,
        "application_status": application.application_status,
        "application_date": application.application_date.isoformat() if application.application_date else None,
        "payment_status": application.payment_status,
        "remarks": application.remarks
    }), 200


def update_application(application_id):
    application = AdmissionApplication.query.get(application_id)

    if not application:
        return jsonify({
            "success": False,
            "message": "Application not found"
        }), 404

    data = request.get_json() or {}

    new_status = data.get('application_status', application.application_status)
    payment_status = data.get('payment_status', application.payment_status)

    if new_status not in VALID_APPLICATION_STATUSES:
        return jsonify({
            "success": False,
            "message": "Invalid application_status"
        }), 400

    if payment_status not in VALID_PAYMENT_STATUSES:
        return jsonify({
            "success": False,
            "message": "Invalid payment_status"
        }), 400

    application.application_status = new_status
    application.payment_status = payment_status
    application.remarks = data.get('remarks', application.remarks)

    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Application updated successfully"
    }), 200


def delete_application(application_id):
    application = AdmissionApplication.query.get(application_id)

    if not application:
        return jsonify({
            "success": False,
            "message": "Application not found"
        }), 404

    db.session.delete(application)
    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Application deleted successfully"
    }), 200
