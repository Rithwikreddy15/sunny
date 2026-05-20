from flask import Blueprint

from controllers.course_drop_request_controller import (
    create_drop_request,
    get_drop_requests,
    review_drop_request
)

course_drop_request_bp = Blueprint('course_drop_request_bp', __name__)

course_drop_request_bp.route('/drop-requests', methods=['POST'])(create_drop_request)
course_drop_request_bp.route('/drop-requests', methods=['GET'])(get_drop_requests)
course_drop_request_bp.route('/drop-requests/<int:drop_request_id>', methods=['PUT'])(review_drop_request)
