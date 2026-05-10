from flask import Blueprint

from controllers.dashboard_controller import get_dashboard_summary


dashboard_bp = Blueprint('dashboard_bp', __name__)

dashboard_bp.route('/dashboard/summary', methods=['GET'])(get_dashboard_summary)
