from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, EmailField, SubmitField, TextAreaField
from wtforms.validators import Length, DataRequired, EqualTo




class RegisterForm(FlaskForm):
    username = StringField('Full Name', validators=[DataRequired()])
    email = EmailField('Email', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    confirm_password = PasswordField('Confirm-Password', validators=[DataRequired(), EqualTo('password', message='Password Must Be Same')])
    submit = SubmitField('Register')



class LoginForm(FlaskForm):
    email = EmailField('Email', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])

    submit = SubmitField('Login')


class ApplicationForm(FlaskForm):
    program = StringField('Program Applied For', validators=[DataRequired()])
    previous_education = TextAreaField('Previous Education', validators=[DataRequired()])
    submit = SubmitField('Submit Application')