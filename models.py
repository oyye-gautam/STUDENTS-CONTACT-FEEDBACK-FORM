from extensions import db, login_manager
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


class User(UserMixin, db.Model):
    """Admin/Staff user model"""
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(20), default='admin')  # admin, superadmin
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'


class Feedback(db.Model):
    """Student feedback model"""
    __tablename__ = 'feedbacks'

    id = db.Column(db.Integer, primary_key=True)

    # Student Info
    student_name = db.Column(db.String(100), nullable=False)
    student_email = db.Column(db.String(120), nullable=False)
    student_id = db.Column(db.String(50), nullable=False)
    department = db.Column(db.String(100), nullable=False)
    year_of_study = db.Column(db.String(20), nullable=False)
    semester = db.Column(db.String(10), nullable=False)

    # Feedback Category
    category = db.Column(db.String(50), nullable=False)  # curriculum, teaching, infrastructure, etc.

    # Ratings (1-5)
    curriculum_rating = db.Column(db.Integer)
    teaching_quality_rating = db.Column(db.Integer)
    infrastructure_rating = db.Column(db.Integer)
    library_rating = db.Column(db.Integer)
    overall_rating = db.Column(db.Integer, nullable=False)

    # Written Feedback
    subject_name = db.Column(db.String(150))
    teacher_name = db.Column(db.String(100))
    strengths = db.Column(db.Text)
    improvements = db.Column(db.Text, nullable=False)
    suggestions = db.Column(db.Text)
    is_anonymous = db.Column(db.Boolean, default=False)

    # Status
    status = db.Column(db.String(20), default='pending')  # pending, reviewed, resolved
    admin_notes = db.Column(db.Text)

    # Timestamps
    submitted_at = db.Column(db.DateTime, default=datetime.utcnow)
    reviewed_at = db.Column(db.DateTime)

    def get_overall_stars(self):
        return '★' * self.overall_rating + '☆' * (5 - self.overall_rating)

    def __repr__(self):
        return f'<Feedback {self.id} by {self.student_name}>'


class Contact(db.Model):
    """Contact form submissions"""
    __tablename__ = 'contacts'

    id = db.Column(db.Integer, primary_key=True)

    # Contact Info
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(20))
    subject = db.Column(db.String(200), nullable=False)
    department_query = db.Column(db.String(100))
    message = db.Column(db.Text, nullable=False)

    # Query type
    query_type = db.Column(db.String(50))  # admission, academic, hostel, fees, other

    # Status
    status = db.Column(db.String(20), default='unread')  # unread, read, replied
    admin_reply = db.Column(db.Text)
    replied_at = db.Column(db.DateTime)

    # Timestamps
    submitted_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Contact {self.id} from {self.name}>'
