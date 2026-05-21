from app import app
from database.db import db
from models.student_model import Student
from models.course_model import Course
from models.course_registration_model import CourseRegistration
from models.admin_model import Admin
from models.document_model import Document
from models.payment_model import Payment

from sqlalchemy import text

with app.app_context():
    with db.engine.connect() as conn:
        conn.execute(text("DROP TABLE IF EXISTS notifications;"))
        conn.execute(text("DROP TABLE IF EXISTS admission_applications;"))
        conn.execute(text("DROP TABLE IF EXISTS document_uploads;"))
        conn.execute(text("DROP TABLE IF EXISTS course_drop_requests;"))
        conn.execute(text("DROP TABLE IF EXISTS payments;"))
        conn.commit()

    db.drop_all()
    db.create_all()
    
    # Create an admin user
    admin = Admin(
        email="admin@example.com",
        password="password123",
        name="System Admin"
    )
    db.session.add(admin)
    
    # Pre-seed some courses
    courses = [
        Course(course_name="Full Stack Web Development", department="Computer Science", duration="6 Months", fees=500, seats=50, instructor="John Doe", description="Learn MERN and MEAN stacks."),
        Course(course_name="Python Programming", department="Computer Science", duration="3 Months", fees=200, seats=100, instructor="Jane Smith", description="Master Python from basics to advanced."),
        Course(course_name="Data Science", department="Data Analytics", duration="6 Months", fees=600, seats=40, instructor="Alan Turing", description="Learn Pandas, NumPy, and Scikit-Learn."),
        Course(course_name="AI & Machine Learning", department="Artificial Intelligence", duration="8 Months", fees=800, seats=30, instructor="Geoffrey Hinton", description="Deep learning, neural networks and more."),
        Course(course_name="Cyber Security", department="Information Technology", duration="5 Months", fees=450, seats=50, instructor="Kevin Mitnick", description="Learn ethical hacking and network security."),
        Course(course_name="Cloud Computing", department="Information Technology", duration="4 Months", fees=400, seats=60, instructor="Jeff Bezos", description="AWS, Azure, and Google Cloud basics."),
        Course(course_name="UI/UX Design", department="Design", duration="3 Months", fees=250, seats=40, instructor="Don Norman", description="Figma, Adobe XD, and User Research."),
        Course(course_name="Java Development", department="Computer Science", duration="5 Months", fees=350, seats=80, instructor="James Gosling", description="Enterprise Java development with Spring Boot.")
    ]
    db.session.bulk_save_objects(courses)
    db.session.commit()
    print("Database reset and seeded successfully.")
