from flask import request, jsonify
from database.db import db
from models.student_model import Student


def register_student():

    data = request.get_json()

    new_student = Student(
        full_name=data['full_name'],
        email=data['email'],
        phone=data['phone'],
        password=data['password'],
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
        "message": "Student registered successfully"
    }), 201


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