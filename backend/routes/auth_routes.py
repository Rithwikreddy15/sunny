from flask import Blueprint

from controllers.auth_controller import (
    student_login,
    admin_register,
    admin_login
)


auth_bp = Blueprint('auth_bp', __name__)

auth_bp.route('/auth/student/login', methods=['POST'])(student_login)
auth_bp.route('/auth/admin/register', methods=['POST'])(admin_register)
auth_bp.route('/auth/admin/login', methods=['POST'])(admin_login)
