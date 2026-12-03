from flask import Blueprint, render_template, abort, request
from repositories.repository_factory import RepositoryFactory

product_bp = Blueprint("product", __name__, url_prefix="/products")


@product_bp.route("/")
def list_products():
    try:
        repo = RepositoryFactory.get_repository("product")
        products = repo.get_all()
        return render_template("product/list.html", products=products)
    except Exception:
        return "Internal Server Error", 500


@product_bp.route("/<int:id>")
def view_product(id):
    repo = RepositoryFactory.get_repository("product")
    product = repo.get_by_id(id)
    if product is None:
        return "Product not found", 404 
    return render_template("product/detail.html", product=product)

