from flask import render_template, request, redirect, url_for, flash, session
from datetime import datetime
from flask import Blueprint
from database import db
from app.models import Product, Sale
from app.routes.auth_routes import login_required

admin_bp = Blueprint('admin', __name__)


@admin_bp.route('/owner')
@login_required
def owner_dashboard():
    if session['user'] != 'admin':
        flash('Access denied', 'danger')
        return redirect(url_for('auth.login'))
    products = Product.query.all()
    sales = Sale.query.all()
    return render_template('dashboard_owner.html', title='Owner Dashboard', products=products, sales=sales)


@admin_bp.route('/add_inventory', methods=['POST'])
@login_required
def add_inventory():
    if session['user'] != 'admin':
        flash('Access denied', 'danger')
        return redirect(url_for('admin.owner_dashboard'))
    name = request.form['name']
    category = request.form['category']
    price = float(request.form['price'])
    quantity = int(request.form['quantity'])
    purchase_date_str = request.form.get('purchase_date', None)

    if purchase_date_str:
        purchase_date = datetime.strptime(purchase_date_str, '%Y-%m-%d')
    else:
        purchase_date = datetime.utcnow()

    product = Product(name=name, category=category, price=price, quantity=quantity, purchase_date=purchase_date)
    db.session.add(product)
    db.session.commit()
    flash('Product added to inventory successfully', 'success')
    return redirect(url_for('admin.owner_dashboard'))


@admin_bp.route('/record_sale', methods=['POST'])
@login_required
def record_sale():
    if session['user'] != 'admin':
        flash('Access denied', 'danger')
        return redirect(url_for('admin.owner_dashboard'))

    product_id = int(request.form['product_id'])
    quantity_sold = int(request.form['quantity_sold'])
    sale_date_str = request.form.get('sale_date', None)

    product = Product.query.get(product_id)
    if not product:
        flash('Product not found', 'danger')
        return redirect(url_for('admin.owner_dashboard'))

    if product.quantity < quantity_sold:
        flash('Insufficient stock', 'danger')
        return redirect(url_for('admin.owner_dashboard'))

    if sale_date_str:
        sale_date = datetime.strptime(sale_date_str, '%Y-%m-%d')
    else:
        sale_date = datetime.utcnow()

    product.quantity -= quantity_sold
    sale = Sale(product_id=product_id, quantity_sold=quantity_sold, cashier='admin', sale_date=sale_date)
    db.session.add(sale)
    db.session.commit()
    flash('Sale recorded successfully', 'success')
    return redirect(url_for('admin.owner_dashboard'))
