from database.db import db


class Payment(db.Model):
    __tablename__ = 'payments'

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(
        db.Integer,
        db.ForeignKey('students.id'),
        nullable=False
    )
    registration_id = db.Column(
        db.Integer,
        db.ForeignKey('course_registrations.id'),
        nullable=False
    )
    transaction_id = db.Column(db.String(100), nullable=False)
    payment_method = db.Column(db.String(50), nullable=False)
    amount_paid = db.Column(db.Float, nullable=False)
    screenshot_file = db.Column(db.String(255), nullable=False)
    remarks = db.Column(db.Text)
    admin_remarks = db.Column(db.Text)
    payment_status = db.Column(db.String(50), nullable=False, default='Pending Verification')
    submitted_at = db.Column(db.DateTime, server_default=db.func.now())
    verified_at = db.Column(db.DateTime, nullable=True)

    student = db.relationship('Student', back_populates='payments')
    registration = db.relationship('CourseRegistration', back_populates='payments')

    def __repr__(self):
        return f'<Payment {self.id} {self.payment_status}>'
