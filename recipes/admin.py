from django.contrib import admin
from .models import Favorite, Ingredient, Recipe


admin.site.register(Recipe)
admin.site.register(Ingredient)
admin.site.register(Favorite)
