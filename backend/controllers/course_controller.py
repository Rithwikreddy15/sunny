from flask import jsonify, request

from database.db import db
from models.course_model import Course


def create_course():
    data = request.get_json() or {}

    course_name = (data.get('course_name') or '').strip()
    department = (data.get('department') or '').strip()
    duration = (data.get('duration') or '').strip()
    fees = data.get('fees')
    total_seats = data.get('total_seats')
    instructor = (data.get('instructor') or '').strip()
    description = (data.get('description') or '').strip()
    registration_deadline = data.get('registration_deadline')

    if not all([course_name, department, duration, instructor]) or \
            fees is None or total_seats is None:
        return jsonify({
            "success": False,
            "message": "Please fill all required fields"
        }), 400

    existing_course = Course.query.filter_by(
        course_name=course_name,
        department=department
    ).first()

    if existing_course:
        return jsonify({
            "success": False,
            "message": "Course already exists in this department"
        }), 400

    course = Course(
        course_name=course_name,
        department=department,
        duration=duration,
        fees=fees,
        total_seats=total_seats,
        available_seats=total_seats,
        instructor=instructor,
        description=description,
        registration_deadline=registration_deadline
    )

    db.session.add(course)
    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Course created successfully"
    }), 201


def get_courses():
    courses = Course.query.order_by(Course.id.desc()).all()

    course_list = []
    for course in courses:
        filled_seats = course.total_seats - course.available_seats
        deadline_str = course.registration_deadline.isoformat() \
            if course.registration_deadline else None
        course_list.append({
            "id": course.id,
            "course_name": course.course_name,
            "department": course.department,
            "duration": course.duration,
            "fees": course.fees,
            "total_seats": course.total_seats,
            "available_seats": course.available_seats,
            "filled_seats": filled_seats,
            "instructor": course.instructor,
            "description": course.description,
            "registration_deadline": deadline_str
        })

    return jsonify(course_list), 200


def get_course_by_id(course_id):
    course = Course.query.get(course_id)

    if not course:
        return jsonify({
            "success": False,
            "message": "Course not found"
        }), 404

    filled_seats = course.total_seats - course.available_seats
    deadline_str = course.registration_deadline.isoformat() \
        if course.registration_deadline else None

    return jsonify({
        "id": course.id,
        "course_name": course.course_name,
        "department": course.department,
        "duration": course.duration,
        "fees": course.fees,
        "total_seats": course.total_seats,
        "available_seats": course.available_seats,
        "filled_seats": filled_seats,
        "instructor": course.instructor,
        "description": course.description,
        "registration_deadline": deadline_str
    }), 200


def update_course(course_id):
    course = Course.query.get(course_id)

    if not course:
        return jsonify({
            "success": False,
            "message": "Course not found"
        }), 404

    data = request.get_json() or {}

    course_name = data.get('course_name', course.course_name)
    department = data.get('department', course.department)

    duplicate = Course.query.filter(
        Course.course_name == course_name,
        Course.department == department,
        Course.id != course.id
    ).first()

    if duplicate:
        msg = "Another course already exists with same " \
              "name and department"
        return jsonify({
            "success": False,
            "message": msg
        }), 400

    course.course_name = course_name
    course.department = department
    course.duration = data.get('duration', course.duration)
    course.fees = data.get('fees', course.fees)
    course.total_seats = data.get(
        'total_seats',
        course.total_seats
    )
    course.instructor = data.get('instructor', course.instructor)
    course.description = data.get('description', course.description)
    if 'registration_deadline' in data:
        course.registration_deadline = data.get(
            'registration_deadline'
        )

    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Course updated successfully"
    }), 200


def delete_course(course_id):
    course = Course.query.get(course_id)

    if not course:
        return jsonify({
            "success": False,
            "message": "Course not found"
        }), 404

    db.session.delete(course)
    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Course deleted successfully"
    }), 200
