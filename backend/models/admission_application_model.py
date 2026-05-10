from database.db import db


class AdmissionApplication(db.Model):

    __tablename__ = 'admission_applications'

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

    application_status = db.Column(db.String(20), nullable=False, default='Pending')
    application_date = db.Column(db.DateTime, server_default=db.func.now())
    payment_status = db.Column(db.String(20), nullable=False, default='Pending')
    remarks = db.Column(db.Text)

    student = db.relationship('Student', back_populates='applications')
    course = db.relationship('Course', back_populates='applications')

    def __repr__(self):
        return f'<AdmissionApplication {self.id}>'
