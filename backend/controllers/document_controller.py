import os
import uuid

from flask import jsonify, request, current_app
from werkzeug.utils import secure_filename

from database.db import db
from models.student_model import Student
from models.document_model import Document


ALLOWED_EXTENSIONS = {'pdf', 'jpg', 'jpeg', 'png'}
ALLOWED_DOCUMENT_TYPES = {'ID Proof', 'Passport Photo', 'Previous Qualification Certificate', '10th Certificate', '12th Certificate'}
MAX_FILE_SIZE = 2 * 1024 * 1024 # 2MB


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
        
    uploaded_file.seek(0, os.SEEK_END)
    file_length = uploaded_file.tell()
    uploaded_file.seek(0, 0)
    
    if file_length > MAX_FILE_SIZE:
        return jsonify({
            "success": False,
            "message": "File size exceeds 2MB limit"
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

    documents = Document.query.filter_by(
        student_id=student_id).order_by(Document.id.desc()).all()

    response = []
    for doc in documents:
        # Extract actual saved filename with UUID from file_path
        saved_filename = os.path.basename(doc.file_path)

        upload_time = (doc.uploaded_at.isoformat()
                       if doc.uploaded_at else None)

        response.append({
            "id": doc.id,
            "student_id": doc.student_id,
            "document_type": doc.document_type,
            "file_name": doc.file_name,
            "file_path": doc.file_path,
            "saved_filename": saved_filename,
            "uploaded_at": upload_time
        })

    return jsonify(response), 200
