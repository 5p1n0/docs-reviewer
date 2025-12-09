from flask import Blueprint, jsonify, request
from app import db
from models import (
    User, Course, Content, Video, Attachment, 
    AssignedCourse, Consumption, CourseConsumption
)
from datetime import datetime

api_bp = Blueprint('api', __name__)

# User routes
@api_bp.route('/users', methods=['GET'])
def get_users():
    users = User.query.all()
    return jsonify([user.to_dict() for user in users])

@api_bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    
    if not data or not data.get('name') or not data.get('email'):
        return jsonify({'error': 'Missing required fields'}), 400
    
    user = User(name=data['name'], email=data['email'], role=data.get('role', 'student'))
    db.session.add(user)
    db.session.commit()
    
    return jsonify(user.to_dict()), 201

@api_bp.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = User.query.get_or_404(user_id)
    return jsonify(user.to_dict())

@api_bp.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    user = User.query.get_or_404(user_id)
    data = request.get_json()
    
    if 'name' in data:
        user.name = data['name']
    if 'email' in data:
        user.email = data['email']
    if 'role' in data:
        user.role = data['role']
    
    db.session.commit()
    return jsonify(user.to_dict())

@api_bp.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    return '', 204

# Course routes
@api_bp.route('/courses', methods=['GET'])
def get_courses():
    courses = Course.query.all()
    return jsonify([course.to_dict() for course in courses])

@api_bp.route('/courses', methods=['POST'])
def create_course():
    data = request.get_json()
    
    if not data or not data.get('title'):
        return jsonify({'error': 'Missing required fields'}), 400
    
    course = Course(
        title=data['title'],
        description=data.get('description'),
        video_id=data.get('video_id')
    )
    db.session.add(course)
    db.session.commit()
    
    return jsonify(course.to_dict()), 201

@api_bp.route('/courses/<int:course_id>', methods=['GET'])
def get_course(course_id):
    course = Course.query.get_or_404(course_id)
    return jsonify(course.to_dict())

@api_bp.route('/courses/<int:course_id>', methods=['PUT'])
def update_course(course_id):
    course = Course.query.get_or_404(course_id)
    data = request.get_json()
    
    if 'title' in data:
        course.title = data['title']
    if 'description' in data:
        course.description = data['description']
    
    db.session.commit()
    return jsonify(course.to_dict())

@api_bp.route('/courses/<int:course_id>', methods=['DELETE'])
def delete_course(course_id):
    course = Course.query.get_or_404(course_id)
    db.session.delete(course)
    db.session.commit()
    return '', 204

# Content routes
@api_bp.route('/contents', methods=['GET'])
def get_contents():
    contents = Content.query.all()
    return jsonify([content.to_dict() for content in contents])

@api_bp.route('/contents', methods=['POST'])
def create_content():
    data = request.get_json()
    
    if not data or not data.get('course_id') or not data.get('title') or not data.get('type'):
        return jsonify({'error': 'Missing required fields'}), 400
    
    content = Content(
        course_id=data['course_id'],
        title=data['title'],
        type=data['type']
    )
    db.session.add(content)
    db.session.commit()
    
    return jsonify(content.to_dict()), 201

@api_bp.route('/contents/<int:content_id>', methods=['GET'])
def get_content(content_id):
    content = Content.query.get_or_404(content_id)
    return jsonify(content.to_dict())

@api_bp.route('/contents/<int:content_id>', methods=['PUT'])
def update_content(content_id):
    content = Content.query.get_or_404(content_id)
    data = request.get_json()
    
    if 'title' in data:
        content.title = data['title']
    if 'type' in data:
        content.type = data['type']
    
    db.session.commit()
    return jsonify(content.to_dict())

@api_bp.route('/contents/<int:content_id>', methods=['DELETE'])
def delete_content(content_id):
    content = Content.query.get_or_404(content_id)
    db.session.delete(content)
    db.session.commit()
    return '', 204

# AssignedCourse routes
@api_bp.route('/assigned-courses', methods=['GET'])
def get_assigned_courses():
    assigned_courses = AssignedCourse.query.all()
    return jsonify([ac.to_dict() for ac in assigned_courses])

@api_bp.route('/assigned-courses', methods=['POST'])
def create_assigned_course():
    data = request.get_json()
    
    if not data or not data.get('user_id') or not data.get('course_id'):
        return jsonify({'error': 'Missing required fields'}), 400
    
    assigned_course = AssignedCourse(
        user_id=data['user_id'],
        course_id=data['course_id'],
        visible=data.get('visible', True)
    )
    db.session.add(assigned_course)
    db.session.commit()
    
    return jsonify(assigned_course.to_dict()), 201

@api_bp.route('/assigned-courses/<int:assigned_course_id>', methods=['GET'])
def get_assigned_course(assigned_course_id):
    assigned_course = AssignedCourse.query.get_or_404(assigned_course_id)
    return jsonify(assigned_course.to_dict())

@api_bp.route('/assigned-courses/<int:assigned_course_id>', methods=['PUT'])
def update_assigned_course(assigned_course_id):
    assigned_course = AssignedCourse.query.get_or_404(assigned_course_id)
    data = request.get_json()
    
    if 'visible' in data:
        assigned_course.visible = data['visible']
    
    db.session.commit()
    return jsonify(assigned_course.to_dict())

@api_bp.route('/assigned-courses/<int:assigned_course_id>', methods=['DELETE'])
def delete_assigned_course(assigned_course_id):
    assigned_course = AssignedCourse.query.get_or_404(assigned_course_id)
    db.session.delete(assigned_course)
    db.session.commit()
    return '', 204

# Consumption routes
@api_bp.route('/consumptions', methods=['GET'])
def get_consumptions():
    consumptions = Consumption.query.all()
    return jsonify([c.to_dict() for c in consumptions])

@api_bp.route('/consumptions', methods=['POST'])
def create_consumption():
    data = request.get_json()
    
    if not data or not data.get('user_id') or not data.get('content_id'):
        return jsonify({'error': 'Missing required fields'}), 400
    
    consumption = Consumption(
        user_id=data['user_id'],
        content_id=data['content_id'],
        progress_percent=data.get('progress_percent', 0.0)
    )
    db.session.add(consumption)
    db.session.commit()
    
    return jsonify(consumption.to_dict()), 201

@api_bp.route('/consumptions/<int:consumption_id>', methods=['PUT'])
def update_consumption(consumption_id):
    consumption = Consumption.query.get_or_404(consumption_id)
    data = request.get_json()
    
    if 'progress_percent' in data:
        consumption.progress_percent = data['progress_percent']
    if 'last_seen_ts' in data:
        consumption.last_seen_ts = datetime.fromisoformat(data['last_seen_ts'])
    if 'completed_ts' in data:
        consumption.completed_ts = datetime.fromisoformat(data['completed_ts'])
    
    db.session.commit()
    return jsonify(consumption.to_dict())

# CourseConsumption routes
@api_bp.route('/course-consumptions', methods=['GET'])
def get_course_consumptions():
    course_consumptions = CourseConsumption.query.all()
    return jsonify([cc.to_dict() for cc in course_consumptions])

@api_bp.route('/course-consumptions', methods=['POST'])
def create_course_consumption():
    data = request.get_json()
    
    if not data or not data.get('user_id') or not data.get('assigned_course_id'):
        return jsonify({'error': 'Missing required fields'}), 400
    
    course_consumption = CourseConsumption(
        user_id=data['user_id'],
        assigned_course_id=data['assigned_course_id'],
        progress_percent=data.get('progress_percent', 0.0)
    )
    db.session.add(course_consumption)
    db.session.commit()
    
    return jsonify(course_consumption.to_dict()), 201

@api_bp.route('/course-consumptions/<int:course_consumption_id>', methods=['PUT'])
def update_course_consumption(course_consumption_id):
    course_consumption = CourseConsumption.query.get_or_404(course_consumption_id)
    data = request.get_json()
    
    if 'progress_percent' in data:
        course_consumption.progress_percent = data['progress_percent']
    if 'completed_ts' in data:
        course_consumption.completed_ts = datetime.fromisoformat(data['completed_ts'])
    
    db.session.commit()
    return jsonify(course_consumption.to_dict())

# Video routes
@api_bp.route('/videos', methods=['GET'])
def get_videos():
    videos = Video.query.all()
    return jsonify([video.to_dict() for video in videos])

@api_bp.route('/videos', methods=['POST'])
def create_video():
    """Create a video reference with URL."""
    data = request.get_json()
    
    if not data or not data.get('content_id') or not data.get('url'):
        return jsonify({'error': 'Missing required fields'}), 400
    
    content = Content.query.get_or_404(data['content_id'])
    
    video = Video(
        content_id=data['content_id'],
        url=data['url'],
        filename=data.get('filename')
    )
    db.session.add(video)
    db.session.commit()
    
    return jsonify(video.to_dict()), 201

@api_bp.route('/videos/<int:video_id>', methods=['GET'])
def get_video(video_id):
    video = Video.query.get_or_404(video_id)
    return jsonify(video.to_dict())

@api_bp.route('/videos/<int:video_id>', methods=['PUT'])
def update_video(video_id):
    video = Video.query.get_or_404(video_id)
    data = request.get_json()
    
    if 'url' in data:
        video.url = data['url']
    if 'filename' in data:
        video.filename = data['filename']
    
    db.session.commit()
    return jsonify(video.to_dict())

@api_bp.route('/videos/<int:video_id>', methods=['DELETE'])
def delete_video(video_id):
    """Delete video reference from database."""
    video = Video.query.get_or_404(video_id)
    db.session.delete(video)
    db.session.commit()
    
    return '', 204

# Attachment routes
@api_bp.route('/attachments', methods=['GET'])
def get_attachments():
    attachments = Attachment.query.all()
    return jsonify([att.to_dict() for att in attachments])

@api_bp.route('/attachments', methods=['POST'])
def create_attachment():
    """Create an attachment reference with URL."""
    data = request.get_json()
    
    if not data or not data.get('content_id') or not data.get('filename') or not data.get('url'):
        return jsonify({'error': 'Missing required fields'}), 400
    
    content = Content.query.get_or_404(data['content_id'])
    
    attachment = Attachment(
        content_id=data['content_id'],
        filename=data['filename'],
        url=data['url'],
        mime_type=data.get('mime_type', 'application/octet-stream')
    )
    db.session.add(attachment)
    db.session.commit()
    
    return jsonify(attachment.to_dict()), 201

@api_bp.route('/attachments/<int:attachment_id>', methods=['GET'])
def get_attachment(attachment_id):
    attachment = Attachment.query.get_or_404(attachment_id)
    return jsonify(attachment.to_dict())

@api_bp.route('/attachments/<int:attachment_id>', methods=['PUT'])
def update_attachment(attachment_id):
    attachment = Attachment.query.get_or_404(attachment_id)
    data = request.get_json()
    
    if 'filename' in data:
        attachment.filename = data['filename']
    if 'url' in data:
        attachment.url = data['url']
    if 'mime_type' in data:
        attachment.mime_type = data['mime_type']
    
    db.session.commit()
    return jsonify(attachment.to_dict())

@api_bp.route('/attachments/<int:attachment_id>', methods=['DELETE'])
def delete_attachment(attachment_id):
    """Delete attachment reference from database."""
    attachment = Attachment.query.get_or_404(attachment_id)
    db.session.delete(attachment)
    db.session.commit()
    
    return '', 204
