import os
import uuid

from flask import jsonify, request, current_app
from werkzeug.utils import secure_filename

from database.db import db
from models.student_model import Student
from models.document_model import Document


ALLOWED_EXTENSIONS = {'pdf', 'jpg', 'jpeg', 'png'}
ALLOWED_DOCUMENT_TYPES = {'Aadhaar', '10th Memo', '12th Memo', 'Photo', 'Signature'}


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def upload_document():
    student_id = request.form.get('student_id', type=int)
    document_type = (request.form.get('document_type') or '').strip()
    uploaded_file = request.files.get('file')

    if not student_id or not document_type or not uploaded_file:
        return jsonify({
            "success": False,
            "message": "student_id, document_type and file are required"
        }), 400

    if document_type not in ALLOWED_DOCUMENT_TYPES:
        return jsonify({
            "success": False,
            "message": "Invalid document type"
        }), 400

    if not allowed_file(uploaded_file.filename):
        return jsonify({
            "success": False,
            "message": "Only pdf, jpg, jpeg, png files are allowed"
        }), 400

    student = Student.query.get(student_id)
    if not student:
        return jsonify({
            "success": False,
            "message": "Student not found"
        }), 404

    upload_dir = current_app.config.get('UPLOAD_FOLDER', 'uploads')
    os.makedirs(upload_dir, exist_ok=True)

    original_name = secure_filename(uploaded_file.filename)
    unique_name = f"{uuid.uuid4().hex}_{original_name}"
    save_path = os.path.join(upload_dir, unique_name)

    uploaded_file.save(save_path)

    document = Document(
        student_id=student_id,
        document_type=document_type,
        file_name=original_name,
        file_path=save_path
    )

    db.session.add(document)
    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Document uploaded successfully",
        "document_id": document.id
    }), 201


def get_student_documents(student_id):
    student = Student.query.get(student_id)
    if not student:
        return jsonify({
            "success": False,
            "message": "Student not found"
        }), 404

    documents = Document.query.filter_by(student_id=student_id).order_by(Document.id.desc()).all()

    response = []
    for doc in documents:
        response.append({
            "id": doc.id,
            "student_id": doc.student_id,
            "document_type": doc.document_type,
            "file_name": doc.file_name,
            "file_path": doc.file_path,
            "uploaded_at": doc.uploaded_at.isoformat() if doc.uploaded_at else None
        })

    return jsonify(response), 200
