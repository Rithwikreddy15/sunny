import io
from datetime import datetime
from flask import jsonify, request, send_file
from database.db import db
from models.course_registration_model import CourseRegistration
from models.student_model import Student
from models.course_model import Course
from models.activity_log_model import ActivityLog
from models.payment_model import Payment
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

VALID_REGISTRATION_STATUSES = {
    'Pending Review',
    'Approved - Payment Pending',
    'Payment Submitted',
    'Payment Verified',
    'Fully Approved',
    'Rejected',
    'Dropped'
}


def generate_pdf_buffer(student, course, registration):
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)

    c.setFont("Helvetica-Bold", 24)
    c.drawString(100, 750, "Online Course Registration System")

    c.setFont("Helvetica-Bold", 16)
    if registration.registration_status == 'Fully Approved':
        c.drawString(100, 710, "OFFER LETTER - Registration Approved")
        c.setFont("Helvetica-Oblique", 12)
        msg = ("Congratulations! Your registration has been "
               "approved and payment verified.")
        c.drawString(100, 690, msg)
    else:
        msg = "Course Registration Submitted Successfully"
        c.drawString(100, 710, msg)

    c.setFont("Helvetica", 12)
    c.drawString(100, 670, f"Registration ID: {registration.id}")
    reg_date = registration.registration_date.strftime('%Y-%m-%d %H:%M')
    c.drawString(100, 650, f"Submission Date: {reg_date}")
    c.drawString(100, 630, f"Status: {registration.registration_status}")

    if registration.admin_remarks:
        c.drawString(100, 610, f"Remarks: {registration.admin_remarks}")

    c.drawString(100, 590, "Student Details:")
    c.drawString(120, 570, f"Name: {student.full_name}")
    c.drawString(120, 550, f"Email: {student.email}")
    c.drawString(120, 530, f"Phone: {student.phone}")

    c.drawString(100, 490, "Course Details:")
    c.drawString(120, 470, f"Course Name: {course.course_name}")
    c.drawString(120, 450, f"Instructor: {course.instructor}")
    c.drawString(120, 430, f"Duration: {course.duration}")
    c.drawString(120, 410, f"Fees: ${course.fees}")

    if registration.registration_status == 'Fully Approved':
        c.drawString(100, 200, "_________________________")
        c.drawString(100, 180, "Authorized Administrator Signature")

    c.save()
    buffer.seek(0)
    return buffer


def log_activity(student_id=None, admin_id=None, action=None,
                 entity_type=None, entity_id=None, details=None):
    activity = ActivityLog(
        student_id=student_id,
        admin_id=admin_id,
        action=action,
        entity_type=entity_type,
        entity_id=entity_id,
        details=details
    )
    db.session.add(activity)


def create_registration():
    data = request.get_json() or {}

    student_id = data.get('student_id')
    course_id = data.get('course_id')

    if not student_id or not course_id:
        msg = "student_id and course_id are required"
        return jsonify({"success": False, "message": msg}), 400

    student = Student.query.get(student_id)
    if not student:
        return jsonify(
            {"success": False, "message": "Student not found"}
        ), 404

    course = Course.query.get(course_id)
    if not course:
        return jsonify(
            {"success": False, "message": "Course not found"}
        ), 404

    # Check deadline
    if course.registration_deadline:
        if datetime.now() > course.registration_deadline:
            return jsonify({
                "success": False,
                "message": "Registration deadline has passed"
            }), 400

    # Check for existing active registration
    existing = CourseRegistration.query.filter(
        CourseRegistration.student_id == student_id,
        CourseRegistration.course_id == course_id,
        CourseRegistration.registration_status.in_(
            ['Pending Review', 'Approved - Payment Pending',
             'Payment Submitted', 'Payment Verified', 'Fully Approved']
        )
    ).first()
    if existing:
        msg = "You are already registered for this course"
        return jsonify({"success": False, "message": msg}), 400

    registration = CourseRegistration(
        student_id=student_id,
        course_id=course_id,
        registration_status='Pending Review'
    )

    db.session.add(registration)
    db.session.commit()

    # Log activity
    log_activity(
        student_id=student_id,
        action='registered',
        entity_type='course',
        entity_id=course_id,
        details=f"Student registered for {course.course_name}"
    )
    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Registration submitted successfully",
        "registration_id": registration.id
    }), 201


def get_registrations():
    student_id = request.args.get('student_id', type=int)
    course_id = request.args.get('course_id', type=int)
    status = request.args.get('registration_status')

    query = CourseRegistration.query
    if student_id:
        query = query.filter(CourseRegistration.student_id == student_id)
    if course_id:
        query = query.filter(CourseRegistration.course_id == course_id)
    if status:
        query = query.filter(CourseRegistration.registration_status == status)

    registrations = query.order_by(CourseRegistration.id.desc()).all()

    response = []
    for reg in registrations:
        reg_date = reg.registration_date.isoformat() \
            if reg.registration_date else None
        approved_at = reg.approved_at.isoformat() \
            if reg.approved_at else None
        latest_payment = Payment.query.filter_by(
            registration_id=reg.id
        ).order_by(Payment.id.desc()).first()
        payment_status = (
            latest_payment.payment_status if latest_payment else None
        )
        response.append({
            "id": reg.id,
            "student_id": reg.student_id,
            "student_name": reg.student.full_name if reg.student
            else None,
            "course_id": reg.course_id,
            "course_name": reg.course.course_name if reg.course
            else None,
            "course_fee": reg.course.fees if reg.course else None,
            "registration_status": reg.registration_status,
            "registration_date": reg_date,
            "approved_at": approved_at,
            "payment_status": payment_status,
            "admin_remarks": reg.admin_remarks,
            "remarks": reg.remarks
        })

    return jsonify(response), 200


def get_registration_by_id(registration_id):
    reg = CourseRegistration.query.get(registration_id)
    if not reg:
        msg = "Registration not found"
        return jsonify({"success": False, "message": msg}), 404

    reg_date = reg.registration_date.isoformat() \
        if reg.registration_date else None
    approved_at = reg.approved_at.isoformat() if reg.approved_at \
        else None
    latest_payment = Payment.query.filter_by(
        registration_id=reg.id
    ).order_by(Payment.id.desc()).first()
    payment_status = (
        latest_payment.payment_status if latest_payment else None
    )

    return jsonify({
        "id": reg.id,
        "student_id": reg.student_id,
        "student_name": reg.student.full_name if reg.student
        else None,
        "course_id": reg.course_id,
        "course_name": reg.course.course_name if reg.course
        else None,
        "course_fee": reg.course.fees if reg.course else None,
        "registration_status": reg.registration_status,
        "registration_date": reg_date,
        "approved_at": approved_at,
        "payment_status": payment_status,
        "admin_remarks": reg.admin_remarks,
        "remarks": reg.remarks
    }), 200


def update_registration(registration_id):
    reg = CourseRegistration.query.get(registration_id)
    if not reg:
        msg = "Registration not found"
        return jsonify({"success": False, "message": msg}), 404

    data = request.get_json() or {}
    new_status = data.get(
        'registration_status',
        data.get('application_status', reg.registration_status)
    )
    remarks = data.get('remarks', reg.remarks)
    admin_remarks = data.get('admin_remarks', reg.admin_remarks)

    if new_status == 'Approved':
        new_status = 'Approved - Payment Pending'

    if new_status not in VALID_REGISTRATION_STATUSES:
        msg = "Invalid registration_status"
        return jsonify({"success": False, "message": msg}), 400

    approval_statuses = {
        'Approved - Payment Pending', 'Payment Submitted',
        'Payment Verified', 'Fully Approved'
    }
    if new_status in approval_statuses and \
            reg.registration_status not in approval_statuses:
        course = Course.query.get(reg.course_id)
        if course.available_seats <= 0:
            return jsonify({
                "success": False,
                "message": "No seats available for this course"
            }), 400

        course.available_seats -= 1
        if not reg.approved_at:
            reg.approved_at = datetime.now()

        log_activity(
            action='approved',
            entity_type='registration',
            entity_id=reg.id,
            details=f"Registration approved for student {reg.student_id}"
        )

    reg.registration_status = new_status
    reg.remarks = remarks
    reg.admin_remarks = admin_remarks
    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Registration updated successfully"
    }), 200


def download_registration_pdf(registration_id):
    reg = CourseRegistration.query.get(registration_id)
    if not reg:
        msg = "Registration not found"
        return jsonify({"success": False, "message": msg}), 404

    if reg.registration_status != 'Fully Approved':
        return jsonify({
            "success": False,
            "message": ("Offer letter is available only after "
                        "payment verification and final approval")
        }), 400

    student = Student.query.get(reg.student_id)
    course = Course.query.get(reg.course_id)

    buffer = generate_pdf_buffer(student, course, reg)
    filename = f"Registration_{reg.id}.pdf"

    return send_file(
        buffer,
        as_attachment=True,
        download_name=filename,
        mimetype='application/pdf'
    )
