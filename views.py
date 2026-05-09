from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.contrib.auth.forms import UserCreationForm
from .models import Recipe
from .forms import RecipeForm

def home(request):
    query = request.GET.get("q")

    if query:
        recipes = Recipe.objects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query)
        )
    else:
        recipes = Recipe.objects.all()

    return render(request, "recipes/home.html", {"recipes": recipes})


def recipe_detail(request, id):
    recipe = get_object_or_404(Recipe, id=id)
    return render(request, "recipes/detail.html", {"recipe": recipe})


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/accounts/login/")
    else:
        form = UserCreationForm()

    return render(request, "registration/signup.html", {"form": form})


def add_recipe(request):
    if request.method == "POST":
        form = RecipeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = RecipeForm()

    return render(request, "recipes/add_recipe.html", {"form": form})

