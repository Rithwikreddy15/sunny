from flask import Blueprint

from controllers.student_controller import (
    register_student,
    get_all_students,
    search_students,
    get_student_by_id,
    update_student,
    delete_student
)

student_bp = Blueprint('student_bp', __name__)

# CREATE
student_bp.route('/register', methods=['POST'])(register_student)

# READ ALL
student_bp.route('/students', methods=['GET'])(get_all_students)

# SEARCH
student_bp.route('/students/search', methods=['GET'])(search_students)

# READ ONE
student_bp.route('/students/<int:student_id>', methods=['GET'])(get_student_by_id)

# UPDATE
student_bp.route('/students/<int:student_id>', methods=['PUT'])(update_student)

# DELETE
student_bp.route('/students/<int:student_id>', methods=['DELETE'])(delete_student)