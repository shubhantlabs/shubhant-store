"""CategoryController — API actions for Category records."""

from app.controllers.base_controller import BaseController
from app.models.category import Category


class CategoryController(BaseController):
    model = Category
