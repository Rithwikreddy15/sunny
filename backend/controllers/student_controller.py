import re
from flask import request, jsonify
from sqlalchemy import or_

from database.db import db
from models.student_model import Student


def validate_password(password):
    if not password or len(password) < 8: return False
    if not re.search(r"[a-z]", password): return False
    if not re.search(r"[A-Z]", password): return False
    if not re.search(r"[0-9]", password): return False
    if not re.search(r"[@$!%*?&#]", password): return False
    return True

def validate_email(email):
    if not email: return False
    return re.match(r"[^@]+@[^@]+\.[^@]+", email) is not None

# CREATE STUDENT
def register_student():
    data = request.get_json()

    email = data.get('email', '')
    if not validate_email(email):
        return jsonify({"success": False, "message": "Invalid email format"}), 400

    phone = data.get('phone', '')
    if not re.fullmatch(r"\d{10}", phone):
        return jsonify({"success": False, "message": "Phone number must be exactly 10 digits"}), 400
        
    password = data.get('password', '')
    if not validate_password(password):
        return jsonify({"success": False, "message": "Password must be at least 8 chars, contain upper, lower, number, and special char"}), 400

    try:
        percentage_10th = float(data.get('percentage_10th') or 0)
        percentage_12th = float(data.get('percentage_12th') or 0)
        
        if not (0 <= percentage_10th <= 100) or not (0 <= percentage_12th <= 100):
            return jsonify({"success": False, "message": "Percentage must be between 0 and 100"}), 400
    except ValueError:
        return jsonify({"success": False, "message": "Invalid percentage format"}), 400

    # CHECK EMAIL
    existing_email = Student.query.filter_by(email=email).first()
    if existing_email:
        return jsonify({
            "success": False,
            "message": "Email already exists"
        }), 400

    # CHECK PHONE
    existing_phone = Student.query.filter_by(phone=phone).first()
    if existing_phone:
        return jsonify({
            "success": False,
            "message": "Phone number already exists"
        }), 400

    # CREATE STUDENT
    new_student = Student(
        full_name=data.get('full_name'),
        email=email,
        phone=phone,
        password=password,
        gender=data.get('gender'),
        date_of_birth=data.get('date_of_birth'),
        address=data.get('address'),
        city=data.get('city'),
        state=data.get('state'),
        pincode=data.get('pincode'),
        school_name_10th=data.get('school_name_10th'),
        board_10th=data.get('board_10th'),
        year_10th=data.get('year_10th'),
        percentage_10th=percentage_10th,
        college_name_12th=data.get('college_name_12th'),
        board_12th=data.get('board_12th'),
        year_12th=data.get('year_12th'),
        percentage_12th=percentage_12th,
        additional_qualification=data.get('additional_qualification')
    )

    db.session.add(new_student)
    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Student registered successfully"
    }), 201


# GET ALL STUDENTS
def get_all_students():
    students = Student.query.all()
    student_list = []
    for student in students:
        student_data = {
            "id": student.id,
            "full_name": student.full_name,
            "email": student.email,
            "phone": student.phone,
            "gender": student.gender,
            "date_of_birth": student.date_of_birth,
            "address": student.address,
            "city": student.city,
            "state": student.state,
            "pincode": student.pincode,
            "school_name_10th": student.school_name_10th,
            "board_10th": student.board_10th,
            "year_10th": student.year_10th,
            "percentage_10th": student.percentage_10th,
            "college_name_12th": student.college_name_12th,
            "board_12th": student.board_12th,
            "year_12th": student.year_12th,
            "percentage_12th": student.percentage_12th,
            "additional_qualification": student.additional_qualification,
            "document_submission_status": student.document_submission_status
        }
        student_list.append(student_data)
    return jsonify(student_list), 200


# SEARCH STUDENTS
def search_students():
    query = request.args.get('q', '').strip()
    if not query:
        return get_all_students()

    search_pattern = f"%{query}%"
    students = Student.query.filter(
        or_(
            Student.full_name.ilike(search_pattern),
            Student.email.ilike(search_pattern),
            Student.phone.ilike(search_pattern),
            Student.city.ilike(search_pattern)
        )
    ).all()

    student_list = []
    for student in students:
        student_data = {
            "id": student.id,
            "full_name": student.full_name,
            "email": student.email,
            "phone": student.phone,
            "gender": student.gender,
            "date_of_birth": student.date_of_birth,
            "address": student.address,
            "city": student.city,
            "state": student.state,
            "pincode": student.pincode,
            "school_name_10th": student.school_name_10th,
            "board_10th": student.board_10th,
            "year_10th": student.year_10th,
            "percentage_10th": student.percentage_10th,
            "college_name_12th": student.college_name_12th,
            "board_12th": student.board_12th,
            "year_12th": student.year_12th,
            "percentage_12th": student.percentage_12th,
            "additional_qualification": student.additional_qualification,
            "document_submission_status": student.document_submission_status
        }
        student_list.append(student_data)

    return jsonify(student_list), 200


# GET STUDENT BY ID
def get_student_by_id(student_id):
    student = Student.query.get(student_id)
    if not student:
        return jsonify({
            "message": "Student not found"
        }), 404

    student_data = {
        "id": student.id,
        "full_name": student.full_name,
        "email": student.email,
        "phone": student.phone,
        "gender": student.gender,
        "date_of_birth": student.date_of_birth,
        "address": student.address,
        "city": student.city,
        "state": student.state,
        "pincode": student.pincode,
        "school_name_10th": student.school_name_10th,
        "board_10th": student.board_10th,
        "year_10th": student.year_10th,
        "percentage_10th": student.percentage_10th,
        "college_name_12th": student.college_name_12th,
        "board_12th": student.board_12th,
        "year_12th": student.year_12th,
        "percentage_12th": student.percentage_12th,
        "additional_qualification": student.additional_qualification,
        "document_submission_status": student.document_submission_status
    }
    return jsonify(student_data), 200


# UPDATE STUDENT
def update_student(student_id):
    student = Student.query.get(student_id)
    if not student:
        return jsonify({
            "message": "Student not found"
        }), 404

    data = request.get_json()

    new_email = data.get('email')
    if new_email and new_email != student.email:
        existing_email = Student.query.filter_by(email=new_email).first()
        if existing_email:
            return jsonify({
                "success": False,
                "message": "Email already exists"
            }), 400

    new_phone = data.get('phone')
    if new_phone and new_phone != student.phone:
        existing_phone = Student.query.filter_by(phone=new_phone).first()
        if existing_phone:
            return jsonify({
                "success": False,
                "message": "Phone number already exists"
            }), 400

    student.full_name = data.get('full_name', student.full_name)
    student.email = data.get('email', student.email)
    student.phone = data.get('phone', student.phone)
    student.gender = data.get('gender', student.gender)
    student.date_of_birth = data.get('date_of_birth', student.date_of_birth)
    student.address = data.get('address', student.address)
    student.city = data.get('city', student.city)
    student.state = data.get('state', student.state)
    student.pincode = data.get('pincode', student.pincode)

    if 'percentage_10th' in data or 'percentage_12th' in data:
        try:
            p10 = float(data.get('percentage_10th', student.percentage_10th) or 0)
            p12 = float(data.get('percentage_12th', student.percentage_12th) or 0)
            if not (0 <= p10 <= 100) or not (0 <= p12 <= 100):
                return jsonify({"success": False, "message": "Percentage must be between 0 and 100"}), 400
            student.percentage_10th = p10
            student.percentage_12th = p12
        except ValueError:
            return jsonify({"success": False, "message": "Invalid percentage format"}), 400
            
    student.school_name_10th = data.get('school_name_10th', student.school_name_10th)
    student.board_10th = data.get('board_10th', student.board_10th)
    student.year_10th = data.get('year_10th', student.year_10th)
    
    student.college_name_12th = data.get('college_name_12th', student.college_name_12th)
    student.board_12th = data.get('board_12th', student.board_12th)
    student.year_12th = data.get('year_12th', student.year_12th)
    
    student.additional_qualification = data.get('additional_qualification', student.additional_qualification)
    student.document_submission_status = data.get('document_submission_status', student.document_submission_status)

    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Student updated successfully"
    }), 200


# DELETE STUDENT
def delete_student(student_id):
    student = Student.query.get(student_id)
    if not student:
        return jsonify({
            "message": "Student not found"
        }), 404

    db.session.delete(student)
    db.session.commit()

    return jsonify({
        "message": "Student deleted successfully"
    }), 200