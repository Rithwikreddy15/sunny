from flask import jsonify, request
from datetime import datetime
from database.db import db
from models.course_drop_request_model import CourseDropRequest
from models.student_model import Student
from models.course_registration_model import CourseRegistration
from models.course_model import Course
from models.activity_log_model import ActivityLog

VALID_DROP_REQUEST_STATUSES = {'Pending', 'Approved', 'Rejected'}


def create_drop_request():
    data = request.get_json() or {}
    student_id = data.get('student_id')
    course_registration_id = data.get('course_registration_id')
    reason = (data.get('reason') or '').strip()

    if not student_id or not course_registration_id or not reason:
        return jsonify({"success": False, "message": "student_id, course_registration_id and reason are required"}), 400

    if len(reason) < 10:
        return jsonify({"success": False, "message": "Drop reason must be at least 10 characters"}), 400

    student = Student.query.get(student_id)
    if not student:
        return jsonify({"success": False, "message": "Student not found"}), 404

    registration = CourseRegistration.query.get(course_registration_id)
    if not registration:
        return jsonify({"success": False, "message": "Course registration not found"}), 404

    if registration.student_id != student_id:
        return jsonify({"success": False, "message": "This registration does not belong to the specified student"}), 403

    if registration.registration_status not in {
        'Approved - Payment Pending',
        'Payment Submitted',
        'Payment Verified',
        'Fully Approved'
    }:
        return jsonify({
            "success": False,
            "message": "Only approved registrations can be dropped"
        }), 400

    pending_request = CourseDropRequest.query.filter_by(
        course_registration_id=course_registration_id,
        status='Pending'
    ).first()
    if pending_request:
        return jsonify({
            "success": False,
            "message": "A drop request for this registration is already pending"
        }), 400

    drop_request = CourseDropRequest(
        student_id=student_id,
        course_registration_id=course_registration_id,
        reason=reason,
        status='Pending'
    )

    db.session.add(drop_request)
    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Course Drop Request Submitted Successfully",
        "drop_request_id": drop_request.id
    }), 201


def get_drop_requests():
    student_id = request.args.get('student_id', type=int)

    query = CourseDropRequest.query
    if student_id:
        query = query.filter(CourseDropRequest.student_id == student_id)

    drop_requests = query.order_by(CourseDropRequest.id.desc()).all()
    response = []
    for dr in drop_requests:
        registration = dr.registration
        course_name = registration.course.course_name if registration and registration.course else None
        response.append({
            "id": dr.id,
            "student_id": dr.student_id,
            "student_name": dr.student.full_name if dr.student else None,
            "course_registration_id": dr.course_registration_id,
            "course_name": course_name,
            "reason": dr.reason,
            "status": dr.status,
            "admin_remarks": dr.admin_remarks,
            "requested_at": dr.requested_at.isoformat() if dr.requested_at else None,
            "reviewed_at": dr.reviewed_at.isoformat() if dr.reviewed_at else None,
            "registration_status": registration.registration_status if registration else None,
            "registration_date": registration.registration_date.isoformat() if registration and registration.registration_date else None
        })

    return jsonify(response), 200


def review_drop_request(drop_request_id):
    drop_request = CourseDropRequest.query.get(drop_request_id)
    if not drop_request:
        return jsonify(
            {"success": False, "message": "Drop request not found"}
        ), 404

    data = request.get_json() or {}
    status = data.get('status')
    admin_remarks = data.get('admin_remarks', '').strip()

    if status not in {'Approved', 'Rejected'}:
        msg = "Invalid status. Use Approved or Rejected."
        return jsonify({"success": False, "message": msg}), 400

    drop_request.status = status
    drop_request.admin_remarks = admin_remarks
    drop_request.reviewed_at = datetime.now()

    registration = drop_request.registration
    if status == 'Approved' and registration:
        registration.registration_status = 'Dropped'

        # Restore seat
        course = Course.query.get(registration.course_id)
        if course:
            course.available_seats += 1

        # Log activity
        activity = ActivityLog(
            student_id=drop_request.student_id,
            action='dropped',
            entity_type='course',
            entity_id=registration.course_id,
            details="Student dropped course"
        )
        db.session.add(activity)

    db.session.commit()

    if status == 'Approved':
        msg = "Drop request approved and seat restored"
    elif status == 'Rejected':
        msg = "Drop request rejected"
    else:
        msg = "Drop request reviewed successfully"

    return jsonify({"success": True, "message": msg}), 200
