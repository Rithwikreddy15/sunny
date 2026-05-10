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


def admin_register():
    data = request.get_json() or {}
    name = (data.get('name') or '').strip()
    email = (data.get('email') or '').strip()
    password = data.get('password') or ''

    if not name or not email or not password:
        return jsonify({
            "success": False,
            "message": "Name, email and password are required"
        }), 400

    existing = Admin.query.filter_by(email=email).first()
    if existing:
        return jsonify({
            "success": False,
            "message": "Admin email already exists"
        }), 400

    admin = Admin(name=name, email=email, password=password)
    db.session.add(admin)
    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Admin registered successfully"
    }), 201


def admin_login():
    data = request.get_json() or {}
    email = (data.get('email') or '').strip()
    password = data.get('password') or ''

    if not email or not password:
        return jsonify({
            "success": False,
            "message": "Email and password are required"
        }), 400

    admin = Admin.query.filter_by(email=email).first()
    if not admin or admin.password != password:
        return jsonify({
            "success": False,
            "message": "Invalid credentials"
        }), 401

    return jsonify({
        "success": True,
        "message": "Admin login successful",
        "user": {
            "id": admin.id,
            "name": admin.name,
            "email": admin.email,
            "role": "admin"
        }
    }), 200
