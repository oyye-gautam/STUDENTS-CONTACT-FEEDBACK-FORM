from flask import Blueprint, render_template, redirect, url_for, flash
from extensions import db, limiter
from models import Contact
from forms import ContactForm

contact_bp = Blueprint('contact', __name__)


@contact_bp.route('/', methods=['GET', 'POST'])
@limiter.limit("5 per minute")
def submit():
    form = ContactForm()
    if form.validate_on_submit():
        contact = Contact(
            name=form.name.data,
            email=form.email.data,
            phone=form.phone.data,
            subject=form.subject.data,
            query_type=form.query_type.data,
            department_query=form.department_query.data,
            message=form.message.data,
        )
        db.session.add(contact)
        db.session.commit()
        flash('Message sent successfully! We will get back to you soon.', 'success')
        return redirect(url_for('contact.success'))
    return render_template('contact.html', form=form)


@contact_bp.route('/success')
def success():
    return render_template('success.html',
                           title='Message Sent!',
                           message='Your message has been received. Our team will respond within 2-3 working days.',
                           icon='envelope-check',
                           back_url=url_for('main.index'))
