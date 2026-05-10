from flask import jsonify, request

from database.db import db
from models.course_model import Course


def create_course():
    data = request.get_json() or {}

    course_name = (data.get('course_name') or '').strip()
    department = (data.get('department') or '').strip()
    duration = (data.get('duration') or '').strip()
    fees = data.get('fees')
    seats = data.get('seats')
    eligibility = (data.get('eligibility') or '').strip()
    description = (data.get('description') or '').strip()

    if not all([course_name, department, duration, eligibility]) or fees is None or seats is None:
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
        seats=seats,
        eligibility=eligibility,
        description=description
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
        course_list.append({
            "id": course.id,
            "course_name": course.course_name,
            "department": course.department,
            "duration": course.duration,
            "fees": course.fees,
            "seats": course.seats,
            "eligibility": course.eligibility,
            "description": course.description
        })

    return jsonify(course_list), 200


def get_course_by_id(course_id):
    course = Course.query.get(course_id)

    if not course:
        return jsonify({
            "success": False,
            "message": "Course not found"
        }), 404

    return jsonify({
        "id": course.id,
        "course_name": course.course_name,
        "department": course.department,
        "duration": course.duration,
        "fees": course.fees,
        "seats": course.seats,
        "eligibility": course.eligibility,
        "description": course.description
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
        return jsonify({
            "success": False,
            "message": "Another course already exists with same name and department"
        }), 400

    course.course_name = course_name
    course.department = department
    course.duration = data.get('duration', course.duration)
    course.fees = data.get('fees', course.fees)
    course.seats = data.get('seats', course.seats)
    course.eligibility = data.get('eligibility', course.eligibility)
    course.description = data.get('description', course.description)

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
