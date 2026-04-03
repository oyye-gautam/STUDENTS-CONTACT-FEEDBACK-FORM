from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required
from datetime import datetime
from extensions import db
from models import Feedback, Contact
from forms import AdminReplyForm, ContactReplyForm

admin_bp = Blueprint('admin', __name__)


def _stats():
    return {
        'total_feedback': Feedback.query.count(),
        'pending_feedback': Feedback.query.filter_by(status='pending').count(),
        'resolved_feedback': Feedback.query.filter_by(status='resolved').count(),
        'total_contacts': Contact.query.count(),
        'unread_contacts': Contact.query.filter_by(status='unread').count(),
    }


@admin_bp.route('/')
@login_required
def dashboard():
    stats = _stats()
    recent_feedback = Feedback.query.order_by(Feedback.submitted_at.desc()).limit(5).all()
    recent_contacts = Contact.query.order_by(Contact.submitted_at.desc()).limit(5).all()

    # Rating averages
    feedbacks = Feedback.query.all()
    avg_overall = 0
    if feedbacks:
        avg_overall = round(sum(f.overall_rating for f in feedbacks) / len(feedbacks), 1)

    # Department-wise count
    dept_counts = {}
    for f in feedbacks:
        dept_counts[f.department] = dept_counts.get(f.department, 0) + 1

    return render_template('admin/dashboard.html',
                           stats=stats,
                           recent_feedback=recent_feedback,
                           recent_contacts=recent_contacts,
                           avg_overall=avg_overall,
                           dept_counts=dept_counts)


@admin_bp.route('/feedback')
@login_required
def feedback_list():
    page = request.args.get('page', 1, type=int)
    status_filter = request.args.get('status', '')
    dept_filter = request.args.get('dept', '')

    query = Feedback.query
    if status_filter:
        query = query.filter_by(status=status_filter)
    if dept_filter:
        query = query.filter_by(department=dept_filter)

    feedbacks = query.order_by(Feedback.submitted_at.desc()).paginate(page=page, per_page=10)
    return render_template('admin/feedback_list.html', feedbacks=feedbacks,
                           status_filter=status_filter, dept_filter=dept_filter)


@admin_bp.route('/feedback/<int:feedback_id>', methods=['GET', 'POST'])
@login_required
def feedback_detail(feedback_id):
    fb = Feedback.query.get_or_404(feedback_id)
    form = AdminReplyForm(obj=fb)
    if form.validate_on_submit():
        fb.admin_notes = form.admin_notes.data
        fb.status = form.status.data
        fb.reviewed_at = datetime.utcnow()
        db.session.commit()
        flash('Feedback updated successfully.', 'success')
        return redirect(url_for('admin.feedback_list'))
    return render_template('admin/feedback_detail.html', fb=fb, form=form)


@admin_bp.route('/feedback/<int:feedback_id>/delete', methods=['POST'])
@login_required
def feedback_delete(feedback_id):
    fb = Feedback.query.get_or_404(feedback_id)
    db.session.delete(fb)
    db.session.commit()
    flash('Feedback deleted.', 'info')
    return redirect(url_for('admin.feedback_list'))


@admin_bp.route('/contacts')
@login_required
def contact_list():
    page = request.args.get('page', 1, type=int)
    status_filter = request.args.get('status', '')
    query = Contact.query
    if status_filter:
        query = query.filter_by(status=status_filter)
    contacts = query.order_by(Contact.submitted_at.desc()).paginate(page=page, per_page=10)
    return render_template('admin/contact_list.html', contacts=contacts, status_filter=status_filter)


@admin_bp.route('/contacts/<int:contact_id>', methods=['GET', 'POST'])
@login_required
def contact_detail(contact_id):
    contact = Contact.query.get_or_404(contact_id)
    # Mark as read if unread
    if contact.status == 'unread':
        contact.status = 'read'
        db.session.commit()
    form = ContactReplyForm(obj=contact)
    if form.validate_on_submit():
        contact.admin_reply = form.admin_reply.data
        contact.status = form.status.data
        contact.replied_at = datetime.utcnow()
        db.session.commit()
        flash('Contact updated successfully.', 'success')
        return redirect(url_for('admin.contact_list'))
    return render_template('admin/contact_detail.html', contact=contact, form=form)


@admin_bp.route('/contacts/<int:contact_id>/delete', methods=['POST'])
@login_required
def contact_delete(contact_id):
    contact = Contact.query.get_or_404(contact_id)
    db.session.delete(contact)
    db.session.commit()
    flash('Contact deleted.', 'info')
    return redirect(url_for('admin.contact_list'))


@admin_bp.route('/api/stats')
@login_required
def api_stats():
    return jsonify(_stats())
