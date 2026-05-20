from flask import render_template, request, redirect, url_for, flash, session
from datetime import datetime
from flask import Blueprint
from database import db
from app.models import Product, Supply
from app.routes.auth_routes import login_required

supplier_bp = Blueprint('supplier', __name__)


@supplier_bp.route('/supplier')
@login_required
def supplier_dashboard():
    if session['user'] != 'supplier':
        flash('Access denied', 'danger')
        return redirect(url_for('auth.login'))
    products = Product.query.all()
    supplies = Supply.query.order_by(Supply.delivery_date.desc()).all()
    low_stock = [p for p in products if p.quantity < 5]
    return render_template('dashboard_supplier.html', title='Supplier Dashboard', products=products, supplies=supplies, low_stock=low_stock)


@supplier_bp.route('/supplier_record_supply', methods=['POST'])
@login_required
def supplier_record_supply():
    if session['user'] != 'supplier':
        flash('Access denied', 'danger')
        return redirect(url_for('auth.login'))

    name = request.form['name']
    category = request.form['category']
    quantity_supplied = int(request.form['quantity_supplied'])
    cost = float(request.form.get('cost', 0.0) or 0.0)
    delivery_date_str = request.form.get('delivery_date', None)

    if delivery_date_str:
        delivery_date = datetime.strptime(delivery_date_str, '%Y-%m-%d')
    else:
        delivery_date = datetime.utcnow()

    product = Product.query.filter_by(name=name, category=category).first()
    if product:
        product.quantity += quantity_supplied
        if cost > 0:
            product.price = cost
        product.purchase_date = delivery_date
    else:
        product = Product(name=name, category=category, price=cost, quantity=quantity_supplied, purchase_date=delivery_date)
        db.session.add(product)

    supply = Supply(
        supplier=session['user'],
        product_name=name,
        category=category,
        quantity_supplied=quantity_supplied,
        cost=cost,
        delivery_date=delivery_date
    )
    db.session.add(supply)
    db.session.commit()
    flash('Supply record saved successfully', 'success')
    return redirect(url_for('supplier.supplier_dashboard'))
