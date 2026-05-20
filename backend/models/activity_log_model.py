from database.db import db


class ActivityLog(db.Model):

    __tablename__ = 'activity_logs'

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(
        db.Integer,
        db.ForeignKey('students.id'),
        nullable=True
    )
    admin_id = db.Column(
        db.Integer,
        db.ForeignKey('admins.id'),
        nullable=True
    )
    action = db.Column(db.String(100), nullable=False)
    entity_type = db.Column(db.String(50), nullable=False)
    entity_id = db.Column(db.Integer, nullable=False)
    details = db.Column(db.Text)
    timestamp = db.Column(db.DateTime, server_default=db.func.now())

    student = db.relationship('Student', backref='activity_logs')
    admin = db.relationship('Admin', backref='activity_logs')

    def __repr__(self):
        return f'<ActivityLog {self.action} - {self.entity_type}:{self.entity_id}>'
