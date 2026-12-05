from flask import Blueprint, render_template, request
from flask_login import login_required
from sqlalchemy import or_

from app.features.recipes.services import parse_ingredients
from app.models import Recipe

recipes_bp = Blueprint("recipes", __name__, template_folder="templates")

@recipes_bp.route("/recipes")
@login_required
def recipes():
    ingredients = request.args.get("ingredients", "").strip().lower()
    recipes_query = Recipe.query
    terms = parse_ingredients(ingredients)
    if terms:
        recipes_query = recipes_query.filter(
            or_(*(Recipe.ingredients.icontains(term, autoescape=True) for term in terms))
        )
    return render_template("recipes/recipes.html", recipes=recipes_query.all(), ingredients=ingredients)
