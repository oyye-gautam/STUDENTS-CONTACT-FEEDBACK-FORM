from flask_wtf import FlaskForm
from wtforms import (StringField, TextAreaField, SelectField, IntegerField,
                     BooleanField, PasswordField, EmailField, TelField, SubmitField)
from wtforms.validators import (DataRequired, Email, Length, NumberRange,
                                Optional, EqualTo, ValidationError)
from models import User


# ─── AUTH FORMS ────────────────────────────────────────────────────────────────

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(3, 80)])
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Login')


class RegisterForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(3, 80)])
    email = EmailField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[
        DataRequired(), Length(min=6, message='Password must be at least 6 characters')
    ])
    confirm_password = PasswordField('Confirm Password', validators=[
        DataRequired(), EqualTo('password', message='Passwords must match')
    ])
    submit = SubmitField('Register')

    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('Username already taken. Please choose another.')

    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError('Email already registered.')


# ─── FEEDBACK FORM ──────────────────────────────────────────────────────────────

DEPARTMENT_CHOICES = [
    ('', '-- Select Department --'),
    ('Computer Science', 'Computer Science & Engineering'),
    ('Information Technology', 'Information Technology'),
    ('Electronics', 'Electronics & Communication'),
    ('Mechanical', 'Mechanical Engineering'),
    ('Civil', 'Civil Engineering'),
    ('Electrical', 'Electrical Engineering'),
    ('MBA', 'MBA'),
    ('MCA', 'MCA'),
    ('Other', 'Other'),
]

YEAR_CHOICES = [
    ('', '-- Select Year --'),
    ('1st Year', '1st Year'),
    ('2nd Year', '2nd Year'),
    ('3rd Year', '3rd Year'),
    ('4th Year', '4th Year'),
    ('PG', 'Post Graduate'),
]

CATEGORY_CHOICES = [
    ('', '-- Select Category --'),
    ('Curriculum', 'Curriculum & Syllabus'),
    ('Teaching Quality', 'Teaching Quality & Faculty'),
    ('Infrastructure', 'Infrastructure & Facilities'),
    ('Library', 'Library Resources'),
    ('Hostel', 'Hostel & Accommodation'),
    ('Sports', 'Sports & Extra-Curricular'),
    ('Canteen', 'Canteen & Food'),
    ('Overall', 'Overall College Experience'),
]

RATING_CHOICES = [
    (1, '1 - Poor'),
    (2, '2 - Below Average'),
    (3, '3 - Average'),
    (4, '4 - Good'),
    (5, '5 - Excellent'),
]


class FeedbackForm(FlaskForm):
    # Student Information
    student_name = StringField('Full Name', validators=[DataRequired(), Length(2, 100)])
    student_email = EmailField('Email Address', validators=[DataRequired(), Email()])
    student_id = StringField('Student ID / Enrollment No.', validators=[DataRequired(), Length(3, 50)])
    department = SelectField('Department', choices=DEPARTMENT_CHOICES, validators=[DataRequired()])
    year_of_study = SelectField('Year of Study', choices=YEAR_CHOICES, validators=[DataRequired()])
    semester = SelectField('Semester', choices=[
        ('', '-- Select Semester --'),
        ('1', 'Semester 1'), ('2', 'Semester 2'),
        ('3', 'Semester 3'), ('4', 'Semester 4'),
        ('5', 'Semester 5'), ('6', 'Semester 6'),
        ('7', 'Semester 7'), ('8', 'Semester 8'),
    ], validators=[DataRequired()])

    # Feedback Category
    category = SelectField('Feedback Category', choices=CATEGORY_CHOICES, validators=[DataRequired()])
    subject_name = StringField('Subject Name (if applicable)', validators=[Optional(), Length(max=150)])
    teacher_name = StringField('Teacher / Faculty Name (if applicable)', validators=[Optional(), Length(max=100)])

    # Ratings
    curriculum_rating = SelectField('Curriculum Quality Rating', coerce=int,
                                    choices=[(0, 'N/A')] + RATING_CHOICES, validators=[Optional()])
    teaching_quality_rating = SelectField('Teaching Quality Rating', coerce=int,
                                          choices=[(0, 'N/A')] + RATING_CHOICES, validators=[Optional()])
    infrastructure_rating = SelectField('Infrastructure Rating', coerce=int,
                                        choices=[(0, 'N/A')] + RATING_CHOICES, validators=[Optional()])
    library_rating = SelectField('Library Resources Rating', coerce=int,
                                 choices=[(0, 'N/A')] + RATING_CHOICES, validators=[Optional()])
    overall_rating = SelectField('Overall Experience Rating', coerce=int,
                                 choices=RATING_CHOICES, validators=[DataRequired()])

    # Written Feedback
    strengths = TextAreaField('What do you like most? (Strengths)', validators=[Optional(), Length(max=1000)])
    improvements = TextAreaField('What needs improvement?', validators=[DataRequired(), Length(min=10, max=2000)])
    suggestions = TextAreaField('Your Suggestions & Recommendations', validators=[Optional(), Length(max=1000)])

    # Anonymous option
    is_anonymous = BooleanField('Submit Anonymously (your name will be hidden from admin)')

    submit = SubmitField('Submit Feedback')


# ─── CONTACT FORM ───────────────────────────────────────────────────────────────

QUERY_TYPE_CHOICES = [
    ('', '-- Select Query Type --'),
    ('Admission', 'Admission Inquiry'),
    ('Academic', 'Academic / Examination'),
    ('Fees', 'Fees & Scholarships'),
    ('Hostel', 'Hostel & Accommodation'),
    ('Placement', 'Placement & Career'),
    ('Event', 'Events & Activities'),
    ('Technical', 'Technical Support'),
    ('Other', 'Other'),
]


class ContactForm(FlaskForm):
    name = StringField('Full Name', validators=[DataRequired(), Length(2, 100)])
    email = EmailField('Email Address', validators=[DataRequired(), Email()])
    phone = TelField('Phone Number (Optional)', validators=[Optional(), Length(max=20)])
    subject = StringField('Subject', validators=[DataRequired(), Length(5, 200)])
    query_type = SelectField('Query Type', choices=QUERY_TYPE_CHOICES, validators=[DataRequired()])
    department_query = SelectField('Related Department', choices=DEPARTMENT_CHOICES, validators=[Optional()])
    message = TextAreaField('Your Message', validators=[DataRequired(), Length(min=20, max=3000)])
    submit = SubmitField('Send Message')


# ─── ADMIN REPLY FORM ───────────────────────────────────────────────────────────

class AdminReplyForm(FlaskForm):
    admin_notes = TextAreaField('Admin Notes / Reply', validators=[Optional(), Length(max=2000)])
    status = SelectField('Update Status', choices=[
        ('pending', 'Pending'),
        ('reviewed', 'Reviewed'),
        ('resolved', 'Resolved'),
    ])
    submit = SubmitField('Update')


class ContactReplyForm(FlaskForm):
    admin_reply = TextAreaField('Reply to Student', validators=[Optional(), Length(max=2000)])
    status = SelectField('Update Status', choices=[
        ('unread', 'Unread'),
        ('read', 'Read'),
        ('replied', 'Replied'),
    ])
    submit = SubmitField('Update')
