from flask import Blueprint
from controllers.report_controller import export_students_csv, export_registrations_csv

report_bp = Blueprint('report_bp', __name__)

report_bp.route('/reports/students/csv', methods=['GET'])(export_students_csv)
report_bp.route('/reports/registrations/csv', methods=['GET'])(export_registrations_csv)
