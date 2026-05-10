from flask import Blueprint

from controllers.admission_application_controller import (
    create_application,
    get_applications,
    get_application_by_id,
    update_application,
    delete_application
)


application_bp = Blueprint('application_bp', __name__)

application_bp.route('/applications', methods=['POST'])(create_application)
application_bp.route('/applications', methods=['GET'])(get_applications)
application_bp.route('/applications/<int:application_id>', methods=['GET'])(get_application_by_id)
application_bp.route('/applications/<int:application_id>', methods=['PUT'])(update_application)
application_bp.route('/applications/<int:application_id>', methods=['DELETE'])(delete_application)
