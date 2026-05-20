from database import db
from datetime import datetime

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    category = db.Column(db.String(50))
    price = db.Column(db.Float)
    quantity = db.Column(db.Integer)
    purchase_date = db.Column(db.DateTime, default=datetime.utcnow)

class Sale(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'))
    quantity_sold = db.Column(db.Integer)
    cashier = db.Column(db.String(50))
    sale_date = db.Column(db.DateTime, default=datetime.utcnow)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    product = db.relationship('Product', backref=db.backref('sales', lazy=True))

class Supply(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    supplier = db.Column(db.String(50))
    product_name = db.Column(db.String(100))
    category = db.Column(db.String(50))
    quantity_supplied = db.Column(db.Integer)
    cost = db.Column(db.Float, default=0.0)
    delivery_date = db.Column(db.DateTime, default=datetime.utcnow)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
