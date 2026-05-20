from flask import Blueprint
from controllers.chatbot_controller import ask_chatbot

chatbot_bp = Blueprint('chatbot_bp', __name__)

chatbot_bp.route('/chatbot/ask', methods=['POST'])(ask_chatbot)
