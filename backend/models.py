from app import db
from datetime import datetime

class User(db.Model):
    __tablename__ = 'users'
    
    user_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=True)
    role = db.Column(db.String(50), nullable=False)
    magic_token = db.Column(db.String(255), nullable=True)
    magic_token_expiry = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    assigned_courses = db.relationship('AssignedCourse', backref='user', cascade='all, delete-orphan')
    consumptions = db.relationship('Consumption', backref='user', cascade='all, delete-orphan')
    course_consumptions = db.relationship('CourseConsumption', backref='user', cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'user_id': self.user_id,
            'name': self.name,
            'email': self.email,
            'role': self.role,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
        }


class Video(db.Model):
    __tablename__ = 'videos'
    
    video_id = db.Column(db.Integer, primary_key=True)
    content_id = db.Column(db.Integer, db.ForeignKey('contents.content_id'), nullable=False)
    url = db.Column(db.String(500), nullable=False)
    filename = db.Column(db.String(255), nullable=True)
    
    content = db.relationship('Content', backref='video', uselist=False)
    
    def to_dict(self):
        return {
            'video_id': self.video_id,
            'content_id': self.content_id,
            'url': self.url,
            'filename': self.filename,
        }


class Attachment(db.Model):
    __tablename__ = 'attachments'
    
    attachment_id = db.Column(db.Integer, primary_key=True)
    content_id = db.Column(db.Integer, db.ForeignKey('contents.content_id'), nullable=False)
    filename = db.Column(db.String(255), nullable=False)
    url = db.Column(db.String(500), nullable=False)
    mime_type = db.Column(db.String(100), nullable=False)
    
    content = db.relationship('Content', backref='attachments')
    
    def to_dict(self):
        return {
            'attachment_id': self.attachment_id,
            'content_id': self.content_id,
            'filename': self.filename,
            'url': self.url,
            'mime_type': self.mime_type,
        }


class Content(db.Model):
    __tablename__ = 'contents'
    
    content_id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey('courses.course_id'), nullable=False)
    title = db.Column(db.String(255), nullable=False)
    type = db.Column(db.String(50), nullable=False)
    
    course = db.relationship('Course', backref='contents')
    consumptions = db.relationship('Consumption', backref='content', cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'content_id': self.content_id,
            'course_id': self.course_id,
            'title': self.title,
            'type': self.type,
        }


class Course(db.Model):
    __tablename__ = 'courses'
    
    course_id = db.Column(db.Integer, primary_key=True)
    video_id = db.Column(db.Integer, db.ForeignKey('videos.video_id'), nullable=True)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    video = db.relationship('Video', backref='courses')
    assigned_courses = db.relationship('AssignedCourse', backref='course', cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'course_id': self.course_id,
            'video_id': self.video_id,
            'title': self.title,
            'description': self.description,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
        }


class AssignedCourse(db.Model):
    __tablename__ = 'assigned_courses'
    
    assigned_course_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey('courses.course_id'), nullable=False)
    visible = db.Column(db.Boolean, default=True)
    
    course_consumptions = db.relationship('CourseConsumption', backref='assigned_course', cascade='all, delete-orphan')
    
    __table_args__ = (
        db.UniqueConstraint('user_id', 'course_id', name='uq_user_course'),
    )
    
    def to_dict(self):
        return {
            'assigned_course_id': self.assigned_course_id,
            'user_id': self.user_id,
            'course_id': self.course_id,
            'visible': self.visible,
        }


class Consumption(db.Model):
    __tablename__ = 'consumptions'
    
    consumption_id = db.Column(db.Integer, primary_key=True)
    course_consumption_id = db.Column(db.Integer, db.ForeignKey('course_consumptions.course_consumption_id'), nullable=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=False)
    content_id = db.Column(db.Integer, db.ForeignKey('contents.content_id'), nullable=False)
    start_ts = db.Column(db.DateTime, nullable=True)
    last_seen_ts = db.Column(db.DateTime, nullable=True)
    completed_ts = db.Column(db.DateTime, nullable=True)
    progress_percent = db.Column(db.Float, default=0.0)
    
    __table_args__ = (
        db.UniqueConstraint('user_id', 'content_id', name='uq_user_content'),
    )
    
    def to_dict(self):
        return {
            'consumption_id': self.consumption_id,
            'user_id': self.user_id,
            'content_id': self.content_id,
            'start_ts': self.start_ts.isoformat() if self.start_ts else None,
            'last_seen_ts': self.last_seen_ts.isoformat() if self.last_seen_ts else None,
            'completed_ts': self.completed_ts.isoformat() if self.completed_ts else None,
            'progress_percent': self.progress_percent,
        }


class CourseConsumption(db.Model):
    __tablename__ = 'course_consumptions'
    
    course_consumption_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=False)
    assigned_course_id = db.Column(db.Integer, db.ForeignKey('assigned_courses.assigned_course_id'), nullable=False)
    start_ts = db.Column(db.DateTime, nullable=True)
    completed_ts = db.Column(db.DateTime, nullable=True)
    progress_percent = db.Column(db.Float, default=0.0)
    
    __table_args__ = (
        db.UniqueConstraint('user_id', 'assigned_course_id', name='uq_user_assigned_course'),
    )
    
    def to_dict(self):
        return {
            'course_consumption_id': self.course_consumption_id,
            'user_id': self.user_id,
            'assigned_course_id': self.assigned_course_id,
            'start_ts': self.start_ts.isoformat() if self.start_ts else None,
            'completed_ts': self.completed_ts.isoformat() if self.completed_ts else None,
            'progress_percent': self.progress_percent,
        }
