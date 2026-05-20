from flask import jsonify, request

from database.db import db
from models.student_model import Student
from models.admin_model import Admin


def student_login():
    data = request.get_json() or {}
    email = (data.get('email') or '').strip()
    password = data.get('password') or ''

    if not email or not password:
        return jsonify({
            "success": False,
            "message": "Email and password are required"
        }), 400

    student = Student.query.filter_by(email=email).first()
    if not student or student.password != password:
        return jsonify({
            "success": False,
            "message": "Invalid credentials"
        }), 401

    return jsonify({
        "success": True,
        "message": "Student login successful",
        "user": {
            "id": student.id,
            "name": student.full_name,
            "email": student.email,
            "role": "student"
        }
    }), 200


def admin_login():
    data = request.get_json() or {}
    email = (data.get('email') or '').strip()
    password = data.get('password') or ''

    if not email or not password:
        return jsonify({
            "success": False,
            "message": "Email and password are required"
        }), 400

    if email == 'admin@gmail.com' and password == 'Admin@123':
        return jsonify({
            "success": True,
            "message": "Admin login successful",
            "user": {
                "id": 1,
                "name": "Super Admin",
                "email": "admin@gmail.com",
                "role": "admin"
            }
        }), 200

    return jsonify({
        "success": False,
        "message": "Invalid admin credentials"
    }), 401
