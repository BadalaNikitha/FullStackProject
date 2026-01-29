from django.shortcuts import render
from .models import Recipe
from django.db.models import Q

def home(request):
    recipes = []

    if request.method == "POST":
        ingredients = request.POST.get("ingredients", "")

        ingredient_list = [
            i.strip().lower()
            for i in ingredients.split(",")
            if i.strip()
        ]

        query = Q()
        for item in ingredient_list:
            query |= Q(ingredients__icontains=item)

        if query:
            recipes = Recipe.objects.filter(query).distinct()

    return render(request, "home.html", {"recipes": recipes})
