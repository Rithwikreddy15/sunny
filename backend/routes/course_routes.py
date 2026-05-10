from flask import Blueprint

from controllers.course_controller import (
    create_course,
    get_courses,
    get_course_by_id,
    update_course,
    delete_course
)


course_bp = Blueprint('course_bp', __name__)

course_bp.route('/courses', methods=['POST'])(create_course)
course_bp.route('/courses', methods=['GET'])(get_courses)
course_bp.route('/courses/<int:course_id>', methods=['GET'])(get_course_by_id)
course_bp.route('/courses/<int:course_id>', methods=['PUT'])(update_course)
course_bp.route('/courses/<int:course_id>', methods=['DELETE'])(delete_course)
