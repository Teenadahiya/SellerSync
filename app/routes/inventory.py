from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app import db
from app.models.product import Product

inventory_bp = Blueprint('inventory', __name__, url_prefix='/inventory')

@inventory_bp.route('/')
@login_required
def index():
    search = request.args.get('search', '')
    if search:
        products = Product.query.filter(
            Product.seller_id == current_user.id,
            Product.name.ilike(f'%{search}%'),
            Product.is_active == True
        ).all()
    else:
        products = Product.query.filter_by(
            seller_id=current_user.id,
            is_active=True
        ).order_by(Product.created_at.desc()).all()

    return render_template('inventory/index.html',
        products=products,
        search=search
    )

@inventory_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        price = request.form.get('price', 0)
        stock_count = request.form.get('stock_count', 0)
        category = request.form.get('category', '').strip()
        description = request.form.get('description', '').strip()
        sku = request.form.get('sku', '').strip()
        low_stock_threshold = request.form.get('low_stock_threshold', 5)

        if not name or not price:
            flash('Product name and price are required.', 'danger')
            return render_template('inventory/add.html')

        product = Product(
            seller_id=current_user.id,
            name=name,
            price=float(price),
            stock_count=int(stock_count),
            category=category,
            description=description,
            sku=sku,
            low_stock_threshold=int(low_stock_threshold)
        )
        db.session.add(product)
        db.session.commit()
        flash(f'Product "{name}" added successfully!', 'success')
        return redirect(url_for('inventory.index'))

    return render_template('inventory/add.html')

@inventory_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    product = Product.query.filter_by(
        id=id, seller_id=current_user.id).first_or_404()

    if request.method == 'POST':
        product.name = request.form.get('name', '').strip()
        product.price = float(request.form.get('price', 0))
        product.stock_count = int(request.form.get('stock_count', 0))
        product.category = request.form.get('category', '').strip()
        product.description = request.form.get('description', '').strip()
        product.sku = request.form.get('sku', '').strip()
        product.low_stock_threshold = int(request.form.get('low_stock_threshold', 5))
        db.session.commit()
        flash(f'Product updated!', 'success')
        return redirect(url_for('inventory.index'))

    return render_template('inventory/edit.html', product=product)

@inventory_bp.route('/delete/<int:id>')
@login_required
def delete(id):
    product = Product.query.filter_by(
        id=id, seller_id=current_user.id).first_or_404()
    product.is_active = False
    db.session.commit()
    flash(f'Product "{product.name}" deleted.', 'info')
    return redirect(url_for('inventory.index'))
