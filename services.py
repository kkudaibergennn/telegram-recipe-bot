from .models import Recipe

class RecipeService:

    def get_all_recipes(self):
        return Recipe.objects.all()

    def get_by_ingredient(self, ingredient_name):
        return Recipe.objects.filter(ingredients__name=ingredient_name)