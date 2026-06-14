from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from app import db
from app.models.seller import Seller
from datetime import datetime

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

@auth_bp.route('/signup', methods=['GET', 'POST'])
def signup():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.index'))

    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        shop_name = request.form.get('shop_name', '').strip()
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        confirm = request.form.get('confirm_password', '')

        # Validation
        if not all([name, shop_name, email, password]):
            flash('All fields are required.', 'danger')
            return render_template('auth/signup.html')

        if password != confirm:
            flash('Passwords do not match.', 'danger')
            return render_template('auth/signup.html')

        if len(password) < 6:
            flash('Password must be at least 6 characters.', 'danger')
            return render_template('auth/signup.html')

        if Seller.query.filter_by(email=email).first():
            flash('An account with this email already exists.', 'danger')
            return render_template('auth/signup.html')

        # Create seller
        seller = Seller(name=name, shop_name=shop_name, email=email)
        seller.set_password(password)
        db.session.add(seller)
        db.session.commit()

        login_user(seller)
        flash(f'Welcome to SellerSync, {name}! 🎉', 'success')
        return redirect(url_for('dashboard.index'))

    return render_template('auth/signup.html')


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.index'))

    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        remember = request.form.get('remember') == 'on'

        seller = Seller.query.filter_by(email=email).first()

        if not seller or not seller.check_password(password):
            flash('Invalid email or password.', 'danger')
            return render_template('auth/login.html')

        login_user(seller, remember=remember)
        seller.last_login = datetime.utcnow()
        db.session.commit()

        next_page = request.args.get('next')
        return redirect(next_page or url_for('dashboard.index'))

    return render_template('auth/login.html')


@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('auth.login'))