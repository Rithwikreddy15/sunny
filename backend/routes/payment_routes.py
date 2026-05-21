from flask import Blueprint
from controllers.payment_controller import (
    submit_payment_proof,
    get_payments,
    get_payment_by_id,
    verify_payment,
    download_payment_receipt
)

payment_bp = Blueprint('payment_bp', __name__)

payment_bp.route('/payments/submit', methods=['POST'])(submit_payment_proof)
payment_bp.route('/payments', methods=['GET'])(get_payments)
payment_bp.route('/payments/<int:payment_id>', methods=['GET'])(get_payment_by_id)
payment_bp.route('/payments/<int:payment_id>/verify', methods=['PUT'])(verify_payment)
payment_bp.route('/payments/<int:payment_id>/receipt', methods=['GET'])(download_payment_receipt)
