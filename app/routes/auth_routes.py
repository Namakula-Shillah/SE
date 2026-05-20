from flask import render_template, request, redirect, url_for, flash, session
from functools import wraps
from flask import Blueprint

auth_bp = Blueprint('auth', __name__)


def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user' not in session:
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function


@auth_bp.route('/')
def login():
    return render_template('login.html', title='Login')


@auth_bp.route('/login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']
    if username == 'admin' and password == 'admin':
        session['user'] = 'admin'
        return redirect(url_for('admin.owner_dashboard'))
    elif username == 'cashier' and password == 'cashier':
        session['user'] = 'cashier'
        return redirect(url_for('cashier.cashier_dashboard'))
    elif username == 'supplier' and password == 'supplier':
        session['user'] = 'supplier'
        return redirect(url_for('supplier.supplier_dashboard'))
    elif username == 'tax' and password == 'admin':
        session['user'] = 'tax'
        return redirect(url_for('tax.reports'))
    else:
        flash('Invalid credentials', 'danger')
        return redirect(url_for('auth.login'))


@auth_bp.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('auth.login'))
