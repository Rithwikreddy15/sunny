from database.db import db


class CourseDropRequest(db.Model):
    __tablename__ = 'course_drop_requests'

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(
        db.Integer,
        db.ForeignKey('students.id'),
        nullable=False
    )
    course_registration_id = db.Column(
        db.Integer,
        db.ForeignKey('course_registrations.id'),
        nullable=False
    )
    reason = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(20), nullable=False, default='Pending')
    admin_remarks = db.Column(db.Text)
    requested_at = db.Column(db.DateTime, server_default=db.func.now())
    reviewed_at = db.Column(db.DateTime)

    student = db.relationship('Student', back_populates='drop_requests')
    registration = db.relationship('CourseRegistration', back_populates='drop_requests')

    def __repr__(self):
        return f'<CourseDropRequest {self.id} - {self.status}>'
