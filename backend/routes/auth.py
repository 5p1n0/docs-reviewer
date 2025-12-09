from flask import Blueprint, request, jsonify
from app import db, mail
from flask_mail import Message
from models import User
import jwt
import os
import secrets
from datetime import datetime, timedelta

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-change-in-production')
FRONTEND_URL = os.getenv('FRONTEND_URL', 'http://localhost:5173')

@auth_bp.route('/send-login-link', methods=['POST'])
def send_login_link():
    """Send magic login link to user email."""
    data = request.get_json()
    
    if not data or not data.get('email'):
        return jsonify({'error': 'Email is required'}), 400
    
    email = data['email']
    user = User.query.filter_by(email=email).first()
    
    if not user:
        # For security, don't reveal if email exists
        return jsonify({'message': 'If email exists, a login link has been sent'}), 200
    
    # Generate magic token
    magic_token = secrets.token_urlsafe(32)
    token_expiry = datetime.utcnow() + timedelta(hours=24)
    
    # Store token in user record (create a migration for this field if needed)
    user.magic_token = magic_token
    user.magic_token_expiry = token_expiry
    db.session.commit()
    
    # Create login link
    login_link = f"{FRONTEND_URL}/auth/verify?token={magic_token}"
    
    # Send email via MailHog
    try:
        msg = Message(
            subject='Your Docs Reviewer Login Link',
            recipients=[email],
            html=f"""
            <h2>Welcome to Docs Reviewer</h2>
            <p>Click the link below to log in:</p>
            <a href="{login_link}" style="background-color: #3b82f6; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; display: inline-block;">
                Login to Docs Reviewer
            </a>
            <p>This link expires in 24 hours.</p>
            <p>If you didn't request this link, you can safely ignore this email.</p>
            """
        )
        mail.send(msg)
    except Exception as e:
        return jsonify({'error': f'Failed to send email: {str(e)}'}), 500
    
    return jsonify({'message': 'Login link sent to email'}), 200

@auth_bp.route('/verify', methods=['GET'])
def verify_login_link():
    """Verify magic token and log in user."""
    token = request.args.get('token')
    
    if not token:
        return jsonify({'error': 'Token is required'}), 400
    
    user = User.query.filter_by(magic_token=token).first()
    
    if not user or not user.magic_token_expiry or datetime.utcnow() > user.magic_token_expiry:
        return jsonify({'error': 'Invalid or expired token'}), 401
    
    # Clear token
    user.magic_token = None
    user.magic_token_expiry = None
    db.session.commit()
    
    # Generate JWT token
    jwt_token = jwt.encode(
        {
            'user_id': user.user_id,
            'email': user.email,
            'exp': datetime.utcnow() + timedelta(hours=24)
        },
        SECRET_KEY,
        algorithm='HS256'
    )
    
    return jsonify({
        'token': jwt_token,
        'user': user.to_dict()
    }), 200

@auth_bp.route('/logout', methods=['POST'])
def logout():
    """Logout user."""
    return jsonify({'message': 'Logged out successfully'}), 200
