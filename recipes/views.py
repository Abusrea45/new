from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Count, Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from accounts.models import User

from .decorators import role_required
from .forms import (
    AdminSearchForm,
    HomeSearchForm,
    IngredientFormSet,
    RecipeForm,
    RecipeSearchForm,
)
from .models import Favorite, Recipe


def home(request):
    return render(request, 'recipes/home.html', {
        'courses': Recipe.Course.choices,
        'home_form': HomeSearchForm(request.GET or None),
    })


@role_required('user')
def browse(request):
    form = RecipeSearchForm(request.GET or None)
    home_form = HomeSearchForm(request.GET or None)
    recipes = Recipe.objects.prefetch_related('ingredients').all()

    if form.is_valid():
        name = form.cleaned_data['name'].strip()
        ingredient = form.cleaned_data['ingredient'].strip()
        course = form.cleaned_data['course']
        if name:
            recipes = recipes.filter(name__icontains=name)
        if ingredient:
            recipes = recipes.filter(ingredients__name__icontains=ingredient).distinct()
        if course:
            recipes = recipes.filter(course=course)

    if home_form.is_valid() and request.GET.get('q'):
        query = home_form.cleaned_data['q'].strip()
        course = home_form.cleaned_data['course']
        if query:
            recipes = recipes.filter(
                Q(name__icontains=query) |
                Q(ingredients__name__icontains=query)
            ).distinct()
        if course:
            recipes = recipes.filter(course=course)

    return render(request, 'recipes/browse.html', {
        'form': form,
        'recipes': recipes.order_by('name'),
    })


@role_required('user')
def recipe_detail(request, pk):
    recipe = get_object_or_404(
        Recipe.objects.prefetch_related('ingredients'),
        pk=pk,
    )
    is_favorite = Favorite.objects.filter(user=request.user, recipe=recipe).exists()
    return render(request, 'recipes/detail.html', {
        'recipe': recipe,
        'is_favorite': is_favorite,
    })


@role_required('user')
@require_POST
def toggle_favorite(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    favorite, created = Favorite.objects.get_or_create(user=request.user, recipe=recipe)
    if created:
        messages.success(request, 'Recipe added to your favorites.')
    else:
        favorite.delete()
        messages.success(request, 'Recipe removed from your favorites.')
    return redirect('recipes:detail', pk=recipe.pk)


@role_required('user')
def favorites(request):
    favorite_recipes = (
        Recipe.objects.filter(favorites__user=request.user)
        .prefetch_related('ingredients')
        .order_by('name')
    )
    return render(request, 'recipes/favorites.html', {
        'recipes': favorite_recipes,
    })


@role_required('admin')
def manage(request):
    form = AdminSearchForm(request.GET or None)
    recipes = Recipe.objects.annotate(favorite_count=Count('favorites')).all()
    if form.is_valid():
        query = form.cleaned_data['q'].strip()
        if query:
            recipes = recipes.filter(
                Q(name__icontains=query) | Q(course__icontains=query)
            )
    return render(request, 'recipes/manage.html', {
        'form': form,
        'recipes': recipes.order_by('name'),
        'total_users': User.objects.count(),
    })


@role_required('admin')
@transaction.atomic
def recipe_form(request, pk=None):
    recipe = get_object_or_404(Recipe, pk=pk) if pk else None
    if request.method == 'POST':
        form = RecipeForm(request.POST, instance=recipe)
        formset = IngredientFormSet(request.POST, instance=recipe)
        if form.is_valid() and formset.is_valid():
            recipe = form.save(commit=False)
            if recipe.pk is None:
                recipe.created_by = request.user
            recipe.save()
            formset.instance = recipe
            formset.save()
            messages.success(
                request,
                'Recipe updated successfully.' if pk else 'Recipe added successfully.',
            )
            return redirect('recipes:manage')
    else:
        form = RecipeForm(instance=recipe)
        formset = IngredientFormSet(instance=recipe)
    return render(request, 'recipes/form.html', {
        'form': form,
        'formset': formset,
        'recipe': recipe,
    })


@role_required('admin')
def delete_recipe(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    if request.method == 'POST':
        recipe.delete()
        messages.success(request, 'Recipe deleted successfully.')
        return redirect('recipes:manage')
    return render(request, 'recipes/delete.html', {
        'recipe': recipe,
        'favorite_count': recipe.favorites.count(),
    })


def username_taken(request):
    username = request.GET.get('username', '').strip()
    return JsonResponse({
        'taken': bool(username) and User.objects.filter(username__iexact=username).exists(),
    })


def email_taken(request):
    email = request.GET.get('email', '').strip()
    return JsonResponse({
        'taken': bool(email) and User.objects.filter(email__iexact=email).exists(),
    })


@login_required
def recipe_name_taken(request, pk=None):
    name = request.GET.get('name', '').strip()
    qs = Recipe.objects.filter(name__iexact=name)
    if pk:
        qs = qs.exclude(pk=pk)
    return JsonResponse({'taken': bool(name) and qs.exists()})
