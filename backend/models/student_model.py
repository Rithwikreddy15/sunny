from database.db import db

class Student(db.Model):

    __tablename__ = 'students'

    id = db.Column(db.Integer, primary_key=True)

    full_name = db.Column(db.String(100), nullable=False)

    email = db.Column(db.String(100), unique=True, nullable=False)

    phone = db.Column(db.String(15), unique=True, nullable=False)

    password = db.Column(db.String(200), nullable=False)

    gender = db.Column(db.String(10))

    date_of_birth = db.Column(db.String(20))

    address = db.Column(db.Text)

    city = db.Column(db.String(100))

    state = db.Column(db.String(100))

    pincode = db.Column(db.String(10))

    school_name_10th = db.Column(db.String(200))
    board_10th = db.Column(db.String(100))
    year_10th = db.Column(db.String(10))
    percentage_10th = db.Column(db.Float)

    college_name_12th = db.Column(db.String(200))
    board_12th = db.Column(db.String(100))
    year_12th = db.Column(db.String(10))
    percentage_12th = db.Column(db.Float)

    additional_qualification = db.Column(db.String(200))

    document_submission_status = db.Column(db.String(50), default='Pending')

    registrations = db.relationship(
        'CourseRegistration',
        back_populates='student',
        cascade='all, delete-orphan'
    )
    drop_requests = db.relationship(
        'CourseDropRequest',
        back_populates='student',
        cascade='all, delete-orphan'
    )
    documents = db.relationship(
        'Document',
        cascade='all, delete-orphan'
    )
    payments = db.relationship(
        'Payment',
        back_populates='student',
        cascade='all, delete-orphan'
    )

    created_at = db.Column(db.DateTime, server_default=db.func.now())

    def __repr__(self):
        return f'<Student {self.full_name}>'
