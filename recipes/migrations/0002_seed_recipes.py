from django.db import migrations


DEFAULT_RECIPES = [
    {
        'name': 'Classic Bechamel Pasta',
        'course': 'Main Course',
        'description': (
            'Tender pasta baked in a creamy, golden bechamel sauce.\n\n'
            'Cook the pasta until tender.\n'
            'Prepare a smooth bechamel sauce.\n'
            'Combine and bake until golden.'
        ),
        'ingredients': [('Pasta', '300 g'), ('Milk', '2 cups')],
    },
    {
        'name': 'Fresh Caesar Salad',
        'course': 'Appetizer',
        'description': (
            'Crisp romaine, crunchy croutons, and a bright, creamy dressing.\n\n'
            'Wash and chop the lettuce.\n'
            'Toss with dressing and croutons.'
        ),
        'ingredients': [('Romaine lettuce', '1 head'), ('Croutons', '1 cup')],
    },
    {
        'name': 'Chocolate Cake',
        'course': 'Dessert',
        'description': (
            'A soft, rich chocolate cake for a simple and satisfying treat.\n\n'
            'Mix the dry ingredients.\n'
            'Add the wet ingredients and stir.\n'
            'Bake until a toothpick comes out clean.'
        ),
        'ingredients': [('Flour', '2 cups'), ('Cocoa powder', '3/4 cup')],
    },
    {
        'name': 'Warm Vegetable Soup',
        'course': 'Main Course',
        'description': (
            'Seasonal vegetables simmered in a savory broth.\n\n'
            'Chop the vegetables.\n'
            'Simmer in broth until tender.'
        ),
        'ingredients': [('Mixed vegetables', '4 cups'), ('Vegetable broth', '5 cups')],
    },
    {
        'name': 'Spicy Chicken Curry',
        'course': 'Main Course',
        'description': (
            'Tender chicken simmered with warming spices.\n\n'
            'Brown the chicken.\n'
            'Add spices and simmer until cooked through.'
        ),
        'ingredients': [('Chicken', '500 g'), ('Curry spices', '2 tbsp')],
    },
    {
        'name': 'Classic Margherita Pizza',
        'course': 'Main Course',
        'description': (
            'Tomato, mozzarella, and fresh basil on a crisp crust.\n\n'
            'Top the dough with tomato and mozzarella.\n'
            'Bake until crisp and finish with basil.'
        ),
        'ingredients': [('Pizza dough', '1 base'), ('Mozzarella', '150 g')],
    },
    {
        'name': 'Refreshing Lemonade',
        'course': 'Appetizer',
        'description': (
            'Freshly squeezed lemons make a bright drink in minutes.\n\n'
            'Squeeze the lemons.\n'
            'Stir with water and sweeten to taste.'
        ),
        'ingredients': [('Lemons', '4'), ('Water', '4 cups')],
    },
    {
        'name': 'Tropical Fruit Salad',
        'course': 'Dessert',
        'description': (
            'Seasonal fruit tossed with citrus for a fresh snack.\n\n'
            'Chop the fruit.\n'
            'Toss with lime juice and serve chilled.'
        ),
        'ingredients': [('Mixed fruit', '4 cups'), ('Lime juice', '1 tbsp')],
    },
]


def seed_recipes(apps, schema_editor):
    User = apps.get_model('accounts', 'User')
    Recipe = apps.get_model('recipes', 'Recipe')
    Ingredient = apps.get_model('recipes', 'Ingredient')
    admin = User.objects.get(username='admin')

    for item in DEFAULT_RECIPES:
        recipe, _ = Recipe.objects.get_or_create(
            name=item['name'],
            defaults={
                'course': item['course'],
                'description': item['description'],
                'created_by': admin,
            },
        )
        for name, quantity in item['ingredients']:
            Ingredient.objects.get_or_create(
                recipe=recipe,
                name=name,
                quantity=quantity,
            )


def remove_recipes(apps, schema_editor):
    Recipe = apps.get_model('recipes', 'Recipe')
    Recipe.objects.filter(name__in=[item['name'] for item in DEFAULT_RECIPES]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ('accounts', '0002_seed_superuser'),
        ('recipes', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_recipes, remove_recipes),
    ]
