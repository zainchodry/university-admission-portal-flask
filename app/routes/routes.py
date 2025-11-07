from flask import Blueprint, render_template, redirect, url_for, flash, request
from app.forms import RegisterForm, LoginForm, ApplicationForm
from app.models import User, Application
from app import db
from flask_login import login_user, logout_user, current_user, login_required

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return render_template('index.html')



@main.route('/dashboard')
@login_required
def dashboard():
    applications = Application.query.filter_by(user_id=current_user.id).all()
    return render_template('dashboard.html', applications=applications)

@main.route('/apply', methods=['GET', 'POST'])
@login_required
def apply():
    form = ApplicationForm()
    if form.validate_on_submit():
        app_obj = Application(
            user_id=current_user.id,
            program=form.program.data,
            previous_education=form.previous_education.data
        )
        db.session.add(app_obj)
        db.session.commit()
        flash('Application submitted!', 'success')
        return redirect(url_for('main.dashboard'))
    return render_template('apply.html', form=form)

@main.route('/admin')
@login_required
def admin_dashboard():
    if not current_user.is_admin:
        flash('Access denied!', 'danger')
        return redirect(url_for('main.dashboard'))
    applications = Application.query.all()
    return render_template('admin_dashboard.html', applications=applications)

@main.route('/application/<int:id>')
@login_required
def view_application(id):
    application = Application.query.get_or_404(id)
    return render_template('view_application.html', application=application)
