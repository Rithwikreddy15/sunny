from flask import Blueprint

from controllers.document_controller import (
    upload_document,
    get_student_documents
)


document_bp = Blueprint('document_bp', __name__)

document_bp.route('/documents/upload', methods=['POST'])(upload_document)
document_bp.route('/students/<int:student_id>/documents', methods=['GET'])(get_student_documents)
