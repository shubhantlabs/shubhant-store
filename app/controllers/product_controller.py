"""ProductController — API actions for Product records."""

from app.controllers.base_controller import BaseController
from app.models.product import Product


class ProductController(BaseController):
    model = Product
