from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.models.product import Product
from app.models.order import Order
from app.models.customer import Customer
from datetime import datetime, timedelta

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
@dashboard_bp.route('/dashboard')
@login_required
def index():
    total_products = Product.query.filter_by(
        seller_id=current_user.id, is_active=True).count()
    low_stock = Product.query.filter(
        Product.seller_id == current_user.id,
        Product.stock_count <= Product.low_stock_threshold,
        Product.is_active == True
    ).all()
    pending_orders = Order.query.filter(
        Order.seller_id == current_user.id,
        Order.status.in_(['new', 'confirmed', 'packed'])
    ).count()
    total_customers = Customer.query.filter_by(
        seller_id=current_user.id).count()
    week_ago = datetime.utcnow() - timedelta(days=7)
    week_orders = Order.query.filter(
        Order.seller_id == current_user.id,
        Order.created_at >= week_ago,
        Order.status != 'cancelled'
    ).all()
    weekly_revenue = sum(o.total_amount for o in week_orders)
    recent_orders = Order.query.filter_by(
        seller_id=current_user.id
    ).order_by(Order.created_at.desc()).limit(5).all()
    return render_template('dashboard/index.html',
        total_products=total_products,
        low_stock=low_stock,
        pending_orders=pending_orders,
        total_customers=total_customers,
        weekly_revenue=weekly_revenue,
        recent_orders=recent_orders
    )