from flask import Blueprint

from controllers.course_registration_controller import (
    create_registration,
    get_registrations,
    get_registration_by_id,
    update_registration,
    download_registration_pdf
)

registration_bp = Blueprint('registration_bp', __name__)

registration_bp.route('/registrations', methods=['POST'])(create_registration)
registration_bp.route('/registrations', methods=['GET'])(get_registrations)
registration_bp.route('/registrations/<int:registration_id>', methods=['GET'])(get_registration_by_id)
registration_bp.route('/registrations/<int:registration_id>', methods=['PUT'])(update_registration)
registration_bp.route('/registrations/<int:registration_id>/pdf', methods=['GET'])(download_registration_pdf)
