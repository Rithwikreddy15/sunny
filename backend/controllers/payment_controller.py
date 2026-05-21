import io
import os
import uuid
from datetime import datetime
from flask import jsonify, request, current_app, send_file
from werkzeug.utils import secure_filename
from database.db import db
from models.student_model import Student
from models.course_registration_model import CourseRegistration
from models.course_model import Course
from models.payment_model import Payment
from models.activity_log_model import ActivityLog
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

ALLOWED_EXTENSIONS = {'pdf', 'jpg', 'jpeg', 'png'}
MAX_FILE_SIZE = 2 * 1024 * 1024


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def build_file_url(filename):
    if not filename:
        return None
    base = request.host_url.rstrip('/')
    return f"{base}/uploads/{filename}"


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


def submit_payment_proof():
    student_id = request.form.get('student_id', type=int)
    registration_id = request.form.get('registration_id', type=int)
    transaction_id = (request.form.get('transaction_id') or '').strip()
    payment_method = (request.form.get('payment_method') or '').strip()
    amount_paid = request.form.get('amount_paid', type=float)
    remarks = request.form.get('remarks', '').strip()
    uploaded_file = request.files.get('screenshot')

    if not student_id or not registration_id or not transaction_id or not payment_method or amount_paid is None or not uploaded_file:
        return jsonify({
            "success": False,
            "message": "student_id, registration_id, transaction_id, payment_method, amount_paid and screenshot are required"
        }), 400

    if payment_method not in {'UPI', 'Bank Transfer'}:
        return jsonify({
            "success": False,
            "message": "Invalid payment method"
        }), 400

    if not allowed_file(uploaded_file.filename):
        return jsonify({
            "success": False,
            "message": "Only JPG, PNG, PDF files are allowed"
        }), 400

    uploaded_file.seek(0, os.SEEK_END)
    file_length = uploaded_file.tell()
    uploaded_file.seek(0)
    if file_length > MAX_FILE_SIZE:
        return jsonify({
            "success": False,
            "message": "File size exceeds 2MB limit"
        }), 400

    student = Student.query.get(student_id)
    if not student:
        return jsonify({"success": False, "message": "Student not found"}), 404

    registration = CourseRegistration.query.get(registration_id)
    if not registration or registration.student_id != student_id:
        return jsonify({"success": False, "message": "Registration not found for this student"}), 404

    if registration.registration_status not in {'Approved - Payment Pending', 'Payment Submitted'}:
        return jsonify({
            "success": False,
            "message": "Payment proof can only be submitted after preliminary approval"
        }), 400

    upload_dir = current_app.config.get('UPLOAD_FOLDER', 'uploads')
    os.makedirs(upload_dir, exist_ok=True)

    original_name = secure_filename(uploaded_file.filename)
    saved_name = f"{uuid.uuid4().hex}_{original_name}"
    save_path = os.path.join(upload_dir, saved_name)
    uploaded_file.save(save_path)

    payment = Payment(
        student_id=student_id,
        registration_id=registration_id,
        transaction_id=transaction_id,
        payment_method=payment_method,
        amount_paid=amount_paid,
        screenshot_file=saved_name,
        remarks=remarks,
        payment_status='Pending Verification'
    )
    db.session.add(payment)

    registration.registration_status = 'Payment Submitted'
    db.session.commit()

    log_activity(
        student_id=student_id,
        action='payment_submitted',
        entity_type='payment',
        entity_id=payment.id,
        details=f"Payment proof submitted for registration {registration_id}"
    )
    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Payment submitted successfully",
        "payment_id": payment.id
    }), 201


def get_payments():
    student_id = request.args.get('student_id', type=int)
    registration_id = request.args.get('registration_id', type=int)
    status = request.args.get('payment_status')

    query = Payment.query
    if student_id:
        query = query.filter(Payment.student_id == student_id)
    if registration_id:
        query = query.filter(Payment.registration_id == registration_id)
    if status:
        query = query.filter(Payment.payment_status == status)

    payments = query.order_by(Payment.id.desc()).all()
    response = []
    for p in payments:
        response.append({
            "id": p.id,
            "student_id": p.student_id,
            "student_name": p.student.full_name if p.student else None,
            "registration_id": p.registration_id,
            "course_name": p.registration.course.course_name if p.registration else None,
            "transaction_id": p.transaction_id,
            "payment_method": p.payment_method,
            "amount_paid": p.amount_paid,
            "screenshot_file": p.screenshot_file,
            "screenshot_url": build_file_url(p.screenshot_file),
            "remarks": p.remarks,
            "admin_remarks": p.admin_remarks,
            "payment_status": p.payment_status,
            "submitted_at": p.submitted_at.isoformat() if p.submitted_at else None,
            "verified_at": p.verified_at.isoformat() if p.verified_at else None
        })

    return jsonify(response), 200


def get_payment_by_id(payment_id):
    payment = Payment.query.get(payment_id)
    if not payment:
        return jsonify({"success": False, "message": "Payment record not found"}), 404

    return jsonify({
        "id": payment.id,
        "student_id": payment.student_id,
        "student_name": payment.student.full_name if payment.student else None,
        "registration_id": payment.registration_id,
        "course_name": payment.registration.course.course_name if payment.registration else None,
        "transaction_id": payment.transaction_id,
        "payment_method": payment.payment_method,
        "amount_paid": payment.amount_paid,
        "screenshot_file": payment.screenshot_file,
        "screenshot_url": build_file_url(payment.screenshot_file),
        "remarks": payment.remarks,
        "admin_remarks": payment.admin_remarks,
        "payment_status": payment.payment_status,
        "submitted_at": payment.submitted_at.isoformat() if payment.submitted_at else None,
        "verified_at": payment.verified_at.isoformat() if payment.verified_at else None
    }), 200


def verify_payment(payment_id):
    payment = Payment.query.get(payment_id)
    if not payment:
        return jsonify({"success": False, "message": "Payment record not found"}), 404

    data = request.get_json() or {}
    action = (data.get('action') or '').strip().lower()
    admin_remarks = data.get('admin_remarks', '').strip()

    if action not in {'verify', 'reject'}:
        return jsonify({
            "success": False,
            "message": "Action must be either verify or reject"
        }), 400

    registration = CourseRegistration.query.get(payment.registration_id)

    if action == 'verify':
        payment.payment_status = 'Verified'
        payment.verified_at = datetime.now()
        payment.admin_remarks = admin_remarks
        if registration:
            registration.registration_status = 'Fully Approved'
            if not registration.approved_at:
                registration.approved_at = datetime.now()

        log_activity(
            action='payment_verified',
            entity_type='payment',
            entity_id=payment.id,
            details=f"Payment verified for registration {payment.registration_id}"
        )
    else:
        payment.payment_status = 'Rejected'
        payment.admin_remarks = admin_remarks
        if registration:
            registration.registration_status = 'Approved - Payment Pending'

        log_activity(
            action='payment_rejected',
            entity_type='payment',
            entity_id=payment.id,
            details=f"Payment rejected for registration {payment.registration_id}"
        )

    db.session.commit()

    return jsonify({
        "success": True,
        "message": f"Payment {action}ed successfully"
    }), 200


def download_payment_receipt(payment_id):
    payment = Payment.query.get(payment_id)
    if not payment:
        return jsonify({"success": False, "message": "Payment record not found"}), 404

    if payment.payment_status != 'Verified':
        return jsonify({"success": False, "message": "Receipt is available only after payment verification"}), 400

    student = Student.query.get(payment.student_id)
    registration = CourseRegistration.query.get(payment.registration_id)
    course = Course.query.get(registration.course_id) if registration else None

    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)

    c.setFont("Helvetica-Bold", 24)
    c.drawString(100, 750, "Payment Receipt")

    c.setFont("Helvetica", 12)
    c.drawString(100, 720, f"Student Name: {student.full_name if student else 'N/A'}")
    c.drawString(100, 700, f"Course Name: {course.course_name if course else 'N/A'}")
    c.drawString(100, 680, f"Registration ID: {payment.registration_id}")
    c.drawString(100, 660, f"Transaction ID: {payment.transaction_id}")
    c.drawString(100, 640, f"Amount Paid: ${payment.amount_paid}")
    c.drawString(100, 620, f"Payment Method: {payment.payment_method}")
    c.drawString(100, 600, f"Payment Status: {payment.payment_status}")
    c.drawString(100, 580, f"Payment Date: {payment.verified_at.strftime('%Y-%m-%d %H:%M') if payment.verified_at else 'N/A'}")

    if payment.admin_remarks:
        c.drawString(100, 560, f"Admin Remarks: {payment.admin_remarks}")

    c.save()
    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name=f"PaymentReceipt_{payment.id}.pdf",
        mimetype='application/pdf'
    )
