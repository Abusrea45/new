from django.urls import path

from . import views

app_name = 'recipes'

urlpatterns = [
    path('', views.home, name='home'),
    path('recipes/', views.browse, name='browse'),
    path('recipes/<int:pk>/', views.recipe_detail, name='detail'),
    path('recipes/<int:pk>/favorite/', views.toggle_favorite, name='favorite'),
    path('favorites/', views.favorites, name='favorites'),
    path('manage/recipes/', views.manage, name='manage'),
    path('manage/recipes/new/', views.recipe_form, name='add'),
    path('manage/recipes/<int:pk>/edit/', views.recipe_form, name='edit'),
    path('manage/recipes/<int:pk>/delete/', views.delete_recipe, name='delete'),
    path('availability/username/', views.username_taken, name='username_taken'),
    path('availability/email/', views.email_taken, name='email_taken'),
    path('availability/recipe-name/', views.recipe_name_taken, name='recipe_name_taken'),
    path(
        'availability/recipe-name/<int:pk>/',
        views.recipe_name_taken,
        name='recipe_name_taken_edit',
    ),
]
