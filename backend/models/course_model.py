from database.db import db


class Course(db.Model):

    __tablename__ = 'courses'

    id = db.Column(db.Integer, primary_key=True)

    course_name = db.Column(db.String(150), nullable=False)
    department = db.Column(db.String(100), nullable=False)
    duration = db.Column(db.String(50), nullable=False)
    fees = db.Column(db.Float, nullable=False)
    total_seats = db.Column(db.Integer, nullable=False, default=50)
    available_seats = db.Column(db.Integer, nullable=False, default=50)
    registration_deadline = db.Column(db.DateTime, nullable=True)
    instructor = db.Column(db.String(150), nullable=False, default="To Be Announced")
    description = db.Column(db.Text)

    registrations = db.relationship(
        'CourseRegistration',
        back_populates='course',
        cascade='all, delete-orphan'
    )

    created_at = db.Column(db.DateTime, server_default=db.func.now())

    def __repr__(self):
        return f'<Course {self.course_name}>'
