from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required
from models import User, db, Product
from forms import LoginForm, AddProductForm
import os
from werkzeug.utils import secure_filename

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

UPLOAD_FOLDER = 'static/images'

@admin_bp.route('/', methods=['GET'])
def admin_root():
    return redirect('/admin/login')

@admin_bp.route('/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == 'admin' and password == 'admin123':
            flash('Login Successful', 'success')
            return redirect('/admin/dashboard')
        else:
            flash('Invalid credentials', 'error')
            return redirect('/admin/login')
    return render_template('admin.html')

@admin_bp.route('/dashboard')
def admin_dashboard():
    return render_template('dashboard.html')

@admin_bp.route('/add-product', methods=['GET', 'POST'])
def add_product():
    form = AddProductForm()
    if form.validate_on_submit():
        image = form.image.data
        filename = secure_filename(image.filename)
        image.save(os.path.join(UPLOAD_FOLDER, filename))

        product = Product(
            name=form.name.data,
            category=form.skin_type.data,  # map skin_type to category
            description=form.description.data,
            price=0.0,  # Add a placeholder price if your form doesn't collect price yet
            image_url=filename  # map image to image_url
        )

        db.session.add(product)
        db.session.commit()
        flash('Product added successfully!', 'success')
        return redirect('/admin/manage-products')
    return render_template('add_product.html', form=form)

@admin_bp.route('/manage-products')
def manage_products():
    products = Product.query.all()
    return render_template('manage_products.html', products=products)

@admin_bp.route('/delete-product/<int:product_id>', methods=['POST'])
def delete_product(product_id):
    product = Product.query.get(product_id)
    if not product:
        flash("Product not found", "error")
        return redirect(url_for('admin.manage_products'))
    
    db.session.delete(product)
    db.session.commit()
    flash("Product deleted successfully", "success")
    return redirect(url_for('admin.manage_products'))


@admin_bp.route('/edit-product/<int:product_id>', methods=['GET', 'POST'])
def edit_product(product_id):
    product = Product.query.get(product_id)
    if not product:
        flash("Product not found", "error")
        return redirect(url_for('admin.manage_products'))
    
    if request.method == 'POST':
        product.name = request.form.get('name')
        product.skin_type = request.form.get('skin_type')
        product.description = request.form.get('description')
        product.benefits = request.form.get('benefits')
        db.session.commit()
        flash("Product updated successfully", "success")
        return redirect(url_for('admin.manage_products'))
    
    return render_template('edit_product.html', product=product)




@admin_bp.route('/products')
def view_products():
    products = Product.query.all()
    oily = [p for p in products if p.category == 'oily']
    dry = [p for p in products if p.category == 'dry']
    combination = [p for p in products if p.category == 'combination']
    return render_template('products.html', oily=oily, dry=dry, combination=combination)
