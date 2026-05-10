from flask import Flask
from flask_cors import CORS
from config import Config
import os
from database.db import db
from models.student_model import Student
from models.course_model import Course
from models.admission_application_model import AdmissionApplication
from models.admin_model import Admin
from models.document_model import Document
from routes.student_routes import student_bp
from routes.course_routes import course_bp
from routes.admission_application_routes import application_bp
from routes.dashboard_routes import dashboard_bp
from routes.auth_routes import auth_bp
from routes.document_routes import document_bp

app = Flask(__name__)

app.config.from_object(Config)
app.config['UPLOAD_FOLDER'] = os.path.join(os.getcwd(), 'uploads')

CORS(app)

db.init_app(app)

app.register_blueprint(student_bp)
app.register_blueprint(course_bp)
app.register_blueprint(application_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(document_bp)

@app.route('/')
def home():
    return {
        "message": "College Admission Backend Running"
    }

if __name__ == '__main__':

    with app.app_context():
        db.create_all()

    app.run(debug=True)