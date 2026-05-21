from database.db import db

class CourseRegistration(db.Model):
    __tablename__ = 'course_registrations'

    id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(
        db.Integer,
        db.ForeignKey('students.id'),
        nullable=False
    )
    course_id = db.Column(
        db.Integer,
        db.ForeignKey('courses.id'),
        nullable=False
    )

    registration_status = db.Column(
        db.String(100),
        nullable=False,
        default='Pending Review'
    )
    registration_date = db.Column(db.DateTime, server_default=db.func.now())
    approved_at = db.Column(db.DateTime, nullable=True)
    admin_remarks = db.Column(db.Text)
    remarks = db.Column(db.Text)

    student = db.relationship('Student', back_populates='registrations')
    course = db.relationship('Course', back_populates='registrations')
    drop_requests = db.relationship(
        'CourseDropRequest',
        back_populates='registration',
        cascade='all, delete-orphan'
    )
    payments = db.relationship(
        'Payment',
        back_populates='registration',
        cascade='all, delete-orphan'
    )

    def __repr__(self):
        return f'<CourseRegistration {self.id}>'
