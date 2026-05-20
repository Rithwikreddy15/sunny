import csv
import io
from flask import send_file, jsonify
from models.student_model import Student
from models.course_registration_model import CourseRegistration

def export_students_csv():
    try:
        students = Student.query.all()
        si = io.StringIO()
        cw = csv.writer(si)
        cw.writerow(['ID', 'Full Name', 'Email', 'Phone', 'Gender', 'City', 'Status'])
        
        for student in students:
            cw.writerow([
                student.id,
                student.full_name,
                student.email,
                student.phone,
                student.gender,
                student.city,
                student.document_submission_status
            ])
            
        output = io.BytesIO()
        output.write(si.getvalue().encode('utf-8'))
        output.seek(0)
        
        return send_file(
            output,
            mimetype='text/csv',
            as_attachment=True,
            download_name='students_report.csv'
        )
    except Exception as e:
        return jsonify({"message": str(e)}), 500

def export_registrations_csv():
    try:
        registrations = CourseRegistration.query.all()
        si = io.StringIO()
        cw = csv.writer(si)
        cw.writerow(['Reg ID', 'Student ID', 'Student Name', 'Course ID', 'Course Name', 'Status', 'Date'])
        
        for reg in registrations:
            cw.writerow([
                reg.id,
                reg.student_id,
                reg.student.full_name if reg.student else 'N/A',
                reg.course_id,
                reg.course.course_name if reg.course else 'N/A',
                reg.registration_status,
                reg.registration_date.strftime("%Y-%m-%d") if reg.registration_date else 'N/A'
            ])
            
        output = io.BytesIO()
        output.write(si.getvalue().encode('utf-8'))
        output.seek(0)
        
        return send_file(
            output,
            mimetype='text/csv',
            as_attachment=True,
            download_name='registrations_report.csv'
        )
    except Exception as e:
        return jsonify({"message": str(e)}), 500
