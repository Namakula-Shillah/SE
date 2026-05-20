from flask import render_template, redirect, url_for, flash, session
from flask import Blueprint
from app.models import Sale
from app.routes.auth_routes import login_required

tax_bp = Blueprint('tax', __name__)


@tax_bp.route('/reports')
@login_required
def reports():
    if session['user'] != 'tax':
        flash('Access denied', 'danger')
        return redirect(url_for('auth.login'))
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
