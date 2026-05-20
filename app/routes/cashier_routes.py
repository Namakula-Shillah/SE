from flask import render_template, request, redirect, url_for, flash, session
from datetime import datetime
from flask import Blueprint
from database import db
from app.models import Product, Sale
from app.routes.auth_routes import login_required

cashier_bp = Blueprint('cashier', __name__)


@cashier_bp.route('/cashier')
@login_required
def cashier_dashboard():
    if session['user'] != 'cashier':
        flash('Access denied', 'danger')
        return redirect(url_for('auth.login'))
    products = Product.query.all()
    sales = Sale.query.all()
    return render_template('dashboard_cashier.html', title='Cashier Dashboard', products=products, sales=sales)


@cashier_bp.route('/cashier_record_sale', methods=['POST'])
@login_required
def cashier_record_sale():
    if session['user'] != 'cashier':
        flash('Access denied', 'danger')
        return redirect(url_for('cashier.cashier_dashboard'))

    product_id = int(request.form['product_id'])
    quantity_sold = int(request.form['quantity_sold'])
    sale_date_str = request.form.get('sale_date', None)

    product = Product.query.get(product_id)
    if not product:
        flash('Product not found', 'danger')
        return redirect(url_for('cashier.cashier_dashboard'))

    if product.quantity < quantity_sold:
        flash('Insufficient stock', 'danger')
        return redirect(url_for('cashier.cashier_dashboard'))

    if sale_date_str:
        sale_date = datetime.strptime(sale_date_str, '%Y-%m-%d')
    else:
        sale_date = datetime.utcnow()

    product.quantity -= quantity_sold
    sale = Sale(product_id=product_id, quantity_sold=quantity_sold, cashier=session['user'], sale_date=sale_date)
    db.session.add(sale)
    db.session.commit()
    flash('Sale recorded successfully', 'success')
    return redirect(url_for('cashier.cashier_dashboard'))
