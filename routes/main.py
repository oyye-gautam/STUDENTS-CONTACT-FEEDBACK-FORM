from flask import Blueprint, render_template
from models import Feedback, Contact

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    total_feedback = Feedback.query.count()
    total_contacts = Contact.query.count()
    recent_feedback = Feedback.query.order_by(Feedback.submitted_at.desc()).limit(3).all()
    return render_template('index.html',
                           total_feedback=total_feedback,
                           total_contacts=total_contacts,
                           recent_feedback=recent_feedback)


@main_bp.route('/about')
def about():
    return render_template('about.html')
