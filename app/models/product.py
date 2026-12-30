"""Product model — one row of the products table."""

from app.models.base import BaseModel


class Product(BaseModel):
    table = "products"
    fields = ['name', 'category', 'price', 'mrp', 'stock']
