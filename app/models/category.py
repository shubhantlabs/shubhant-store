"""Category model — one row of the categories table."""

from app.models.base import BaseModel


class Category(BaseModel):
    table = "categories"
    fields = ['name']
