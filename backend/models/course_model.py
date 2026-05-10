from database.db import db


class Course(db.Model):

    __tablename__ = 'courses'

    id = db.Column(db.Integer, primary_key=True)

    course_name = db.Column(db.String(150), nullable=False)
    department = db.Column(db.String(100), nullable=False)
    duration = db.Column(db.String(50), nullable=False)
    fees = db.Column(db.Float, nullable=False)
    seats = db.Column(db.Integer, nullable=False)
    eligibility = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)

    applications = db.relationship(
        'AdmissionApplication',
        back_populates='course',
        cascade='all, delete-orphan'
    )

    created_at = db.Column(db.DateTime, server_default=db.func.now())

    def __repr__(self):
        return f'<Course {self.course_name}>'
