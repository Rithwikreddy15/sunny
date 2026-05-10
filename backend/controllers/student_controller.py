from flask import request, jsonify
from sqlalchemy import or_

from database.db import db

from models.student_model import Student


# CREATE STUDENT
def register_student():

    data = request.get_json()

    # CHECK EMAIL
    existing_email = Student.query.filter_by(
        email=data.get('email')
    ).first()

    if existing_email:

        return jsonify({
            "success": False,
            "message": "Email already exists"
        }), 400

    # CHECK PHONE
    existing_phone = Student.query.filter_by(
        phone=data.get('phone')
    ).first()

    if existing_phone:

        return jsonify({
            "success": False,
            "message": "Phone number already exists"
        }), 400

    # CREATE STUDENT
    new_student = Student(

        full_name=data.get('full_name'),

        email=data.get('email'),

        phone=data.get('phone'),

        password=data.get('password'),

        gender=data.get('gender'),

        date_of_birth=data.get('date_of_birth'),

        category=data.get('category'),

        address=data.get('address'),

        city=data.get('city'),

        state=data.get('state'),

        pincode=data.get('pincode'),

        tenth_marks=data.get('tenth_marks'),

        twelfth_marks=data.get('twelfth_marks')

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

            "city": student.city,

            "state": student.state,

            "tenth_marks": student.tenth_marks,

            "twelfth_marks": student.twelfth_marks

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

            "city": student.city,

            "state": student.state,

            "tenth_marks": student.tenth_marks,

            "twelfth_marks": student.twelfth_marks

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

        "city": student.city,

        "state": student.state,

        "tenth_marks": student.tenth_marks,

        "twelfth_marks": student.twelfth_marks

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

    student.full_name = data.get(
        'full_name',
        student.full_name
    )

    student.email = data.get(
        'email',
        student.email
    )

    student.phone = data.get(
        'phone',
        student.phone
    )

    student.gender = data.get(
        'gender',
        student.gender
    )

    student.city = data.get(
        'city',
        student.city
    )

    student.state = data.get(
        'state',
        student.state
    )

    student.tenth_marks = data.get(
        'tenth_marks',
        student.tenth_marks
    )

    student.twelfth_marks = data.get(
        'twelfth_marks',
        student.twelfth_marks
    )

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