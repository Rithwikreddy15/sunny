from flask import Flask
from flask_cors import CORS
from config import Config
import os
from flask import send_from_directory
from database.db import db
from models.student_model import Student
from models.course_model import Course
from models.course_registration_model import CourseRegistration
from models.admin_model import Admin
from models.document_model import Document
from models.activity_log_model import ActivityLog
from routes.student_routes import student_bp
from routes.course_routes import course_bp
from routes.course_registration_routes import registration_bp
from routes.dashboard_routes import dashboard_bp
from routes.auth_routes import auth_bp
from routes.document_routes import document_bp
from routes.report_routes import report_bp
from routes.chatbot_routes import chatbot_bp
from routes.course_drop_request_routes import course_drop_request_bp

app = Flask(__name__)

app.config.from_object(Config)
app.config['UPLOAD_FOLDER'] = os.path.join(os.getcwd(), 'uploads')

CORS(app)

db.init_app(app)

app.register_blueprint(student_bp)
app.register_blueprint(course_bp)
app.register_blueprint(registration_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(document_bp)
app.register_blueprint(report_bp)
app.register_blueprint(chatbot_bp)
app.register_blueprint(course_drop_request_bp)


@app.route('/')
def home():
    return {
        "message": "Online Course Registration Backend Running"
    }


@app.route('/uploads/<path:filename>')
def serve_upload(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)


if __name__ == '__main__':

    with app.app_context():
        db.create_all()

    app.run(debug=True)
