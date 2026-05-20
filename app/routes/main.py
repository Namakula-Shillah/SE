from flask import render_template, request, redirect, url_for, flash, session
from datetime import datetime
from functools import wraps
from database import db
from app.routes import main_bp
from app.models import Product, Sale, Supply


def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user' not in session:
            return redirect(url_for('main.login'))
        return f(*args, **kwargs)
    return decorated_function


@main_bp.route('/')
def login():
    return render_template('login.html', title='Login')


@main_bp.route('/login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']
    if username == 'admin' and password == 'admin':
        session['user'] = 'admin'
        return redirect(url_for('main.owner_dashboard'))
    elif username == 'cashier' and password == 'cashier':
        session['user'] = 'cashier'
        return redirect(url_for('main.cashier_dashboard'))
    elif username == 'supplier' and password == 'supplier':
        session['user'] = 'supplier'
        return redirect(url_for('main.supplier_dashboard'))
    elif username == 'tax' and password == 'admin':
        session['user'] = 'tax'
        return redirect(url_for('main.reports'))
    else:
        flash('Invalid credentials', 'danger')
        return redirect(url_for('main.login'))


@main_bp.route('/owner')
@login_required
def owner_dashboard():
    if session['user'] != 'admin':
        flash('Access denied', 'danger')
        return redirect(url_for('main.login'))
    products = Product.query.all()
    sales = Sale.query.all()
    return render_template('dashboard_owner.html', title='Owner Dashboard', products=products, sales=sales)


@main_bp.route('/add_inventory', methods=['POST'])
@login_required
def add_inventory():
    if session['user'] != 'admin':
        flash('Access denied', 'danger')
        return redirect(url_for('main.owner_dashboard'))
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
    return redirect(url_for('main.owner_dashboard'))


@main_bp.route('/record_sale', methods=['POST'])
@login_required
def record_sale():
    if session['user'] != 'admin':
        flash('Access denied', 'danger')
        return redirect(url_for('main.owner_dashboard'))

    product_id = int(request.form['product_id'])
    quantity_sold = int(request.form['quantity_sold'])
    sale_date_str = request.form.get('sale_date', None)

    product = Product.query.get(product_id)
    if not product:
        flash('Product not found', 'danger')
        return redirect(url_for('main.owner_dashboard'))

    if product.quantity < quantity_sold:
        flash('Insufficient stock', 'danger')
        return redirect(url_for('main.owner_dashboard'))

    if sale_date_str:
        sale_date = datetime.strptime(sale_date_str, '%Y-%m-%d')
    else:
        sale_date = datetime.utcnow()

    product.quantity -= quantity_sold
    sale = Sale(product_id=product_id, quantity_sold=quantity_sold, cashier='admin', sale_date=sale_date)
    db.session.add(sale)
    db.session.commit()
    flash('Sale recorded successfully', 'success')
    return redirect(url_for('main.owner_dashboard'))


@main_bp.route('/cashier')
@login_required
def cashier_dashboard():
    if session['user'] != 'cashier':
        flash('Access denied', 'danger')
        return redirect(url_for('main.login'))
    products = Product.query.all()
    sales = Sale.query.all()
    return render_template('dashboard_cashier.html', title='Cashier Dashboard', products=products, sales=sales)


@main_bp.route('/cashier_record_sale', methods=['POST'])
@login_required
def cashier_record_sale():
    if session['user'] != 'cashier':
        flash('Access denied', 'danger')
        return redirect(url_for('main.cashier_dashboard'))

    product_id = int(request.form['product_id'])
    quantity_sold = int(request.form['quantity_sold'])
    sale_date_str = request.form.get('sale_date', None)

    product = Product.query.get(product_id)
    if not product:
        flash('Product not found', 'danger')
        return redirect(url_for('main.cashier_dashboard'))

    if product.quantity < quantity_sold:
        flash('Insufficient stock', 'danger')
        return redirect(url_for('main.cashier_dashboard'))

    if sale_date_str:
        sale_date = datetime.strptime(sale_date_str, '%Y-%m-%d')
    else:
        sale_date = datetime.utcnow()

    product.quantity -= quantity_sold
    sale = Sale(product_id=product_id, quantity_sold=quantity_sold, cashier=session['user'], sale_date=sale_date)
    db.session.add(sale)
    db.session.commit()
    flash('Sale recorded successfully', 'success')
    return redirect(url_for('main.cashier_dashboard'))


@main_bp.route('/supplier')
@login_required
def supplier_dashboard():
    if session['user'] != 'supplier':
        flash('Access denied', 'danger')
        return redirect(url_for('main.login'))
    products = Product.query.all()
    supplies = Supply.query.order_by(Supply.delivery_date.desc()).all()
    low_stock = [p for p in products if p.quantity < 5]
    return render_template('dashboard_supplier.html', title='Supplier Dashboard', products=products, supplies=supplies, low_stock=low_stock)


@main_bp.route('/supplier_record_supply', methods=['POST'])
@login_required
def supplier_record_supply():
    if session['user'] != 'supplier':
        flash('Access denied', 'danger')
        return redirect(url_for('main.login'))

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
    return redirect(url_for('main.supplier_dashboard'))


@main_bp.route('/reports')
@login_required
def reports():
    sales = Sale.query.all()
    total_sales = sum([s.quantity_sold for s in sales])
    total_revenue = sum([(s.product.price or 0.0) * s.quantity_sold for s in sales if s.product])
    tax_rate = 0.10
    tax_due = total_revenue * tax_rate
    return render_template(
        'dashboard_tax.html',
        title='Tax Dashboard',
        sales=sales,
        total_sales=total_sales,
        total_revenue=total_revenue,
        tax_due=tax_due,
        tax_rate=tax_rate
    )


@main_bp.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('main.login'))
