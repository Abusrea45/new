from django.conf import settings
from django.db import models
from django.db.models.functions import Lower


class Recipe(models.Model):
    class Course(models.TextChoices):
        APPETIZER = 'Appetizer', 'Appetizer'
        MAIN_COURSE = 'Main Course', 'Main Course'
        DESSERT = 'Dessert', 'Dessert'

    name = models.CharField(max_length=60)
    course = models.CharField(max_length=20, choices=Course.choices)
    description = models.TextField()
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='created_recipes',
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                Lower('name'),
                name='unique_recipe_name_ci',
                violation_error_message='A recipe with this name already exists.',
            ),
        ]

    def __str__(self):
        return self.name


class Ingredient(models.Model):
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name='ingredients')
    name = models.CharField(max_length=40)
    quantity = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.name} ({self.quantity})'


class Favorite(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='favorites',
    )
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name='favorites')

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=('user', 'recipe'),
                name='unique_user_recipe_favorite',
            ),
        ]

    def __str__(self):
        return f'{self.user} -> {self.recipe}'
