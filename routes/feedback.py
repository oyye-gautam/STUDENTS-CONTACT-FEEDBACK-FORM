from flask import Blueprint, render_template, redirect, url_for, flash, request
from extensions import db, limiter
from models import Feedback
from forms import FeedbackForm

feedback_bp = Blueprint('feedback', __name__)


@feedback_bp.route('/', methods=['GET', 'POST'])
@limiter.limit("5 per minute")
def submit():
    form = FeedbackForm()
    if form.validate_on_submit():
        fb = Feedback(
            student_name=form.student_name.data,
            student_email=form.student_email.data,
            student_id=form.student_id.data,
            department=form.department.data,
            year_of_study=form.year_of_study.data,
            semester=form.semester.data,
            category=form.category.data,
            subject_name=form.subject_name.data,
            teacher_name=form.teacher_name.data,
            curriculum_rating=form.curriculum_rating.data or None,
            teaching_quality_rating=form.teaching_quality_rating.data or None,
            infrastructure_rating=form.infrastructure_rating.data or None,
            library_rating=form.library_rating.data or None,
            overall_rating=form.overall_rating.data,
            strengths=form.strengths.data,
            improvements=form.improvements.data,
            suggestions=form.suggestions.data,
            is_anonymous=form.is_anonymous.data,
        )
        db.session.add(fb)
        db.session.commit()
        flash('Thank you! Your feedback has been submitted successfully.', 'success')
        return redirect(url_for('feedback.success'))
    return render_template('feedback.html', form=form)


@feedback_bp.route('/success')
def success():
    return render_template('success.html',
                           title='Feedback Submitted!',
                           message='Your feedback has been recorded. Thank you for helping us improve!',
                           icon='check-circle',
                           back_url=url_for('main.index'))
