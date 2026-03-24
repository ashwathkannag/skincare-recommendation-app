from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required
from models import db, Product  # Import from models, not app

user_bp = Blueprint('user', __name__)

@user_bp.route("/")
def home():
    products = Product.query.all()
    return render_template("home.html", products=products)

@user_bp.route("/product/<int:product_id>")
def product_details(product_id):
    product = Product.query.get_or_404(product_id)
    return render_template("product_details.html", product=product)

@user_bp.route("/search", methods=["GET"])
def search():
    query = request.args.get("q")
    if query:
        products = Product.query.filter(Product.name.ilike(f"%{query}%")).all()
    else:
        products = []
    return render_template("search.html", products=products, query=query)
