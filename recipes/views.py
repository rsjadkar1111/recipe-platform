from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.db.models import Q, Avg
from django.core.paginator import Paginator
from .models import Recipe, Category, Review
from .forms import RecipeForm, ReviewForm, UserRegisterForm

def home(request):
    featured_recipes = Recipe.objects.all()[:6]
    categories = Category.objects.filter(category_type='cuisine')[:8]
    return render(request, 'recipes/home.html', {
        'featured_recipes': featured_recipes,
        'categories': categories,
    })

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('dashboard')
    else:
        form = UserRegisterForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def dashboard(request):
    user_recipes = Recipe.objects.filter(author=request.user)
    recent_recipes = Recipe.objects.exclude(author=request.user)[:5]
    return render(request, 'recipes/dashboard.html', {
        'user_recipes': user_recipes,
        'recent_recipes': recent_recipes,
    })

def recipe_list(request):
    recipes = Recipe.objects.all()
    
    query = request.GET.get('q', '')
    cuisine = request.GET.get('cuisine', '')
    meal_type = request.GET.get('meal_type', '')
    diet = request.GET.get('diet', '')
    difficulty = request.GET.get('difficulty', '')
    max_time = request.GET.get('max_time', '')
    
    if query:
        recipes = recipes.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(ingredients__icontains=query)
        )
    
    if cuisine:
        recipes = recipes.filter(categories__id=cuisine)
    if meal_type:
        recipes = recipes.filter(categories__id=meal_type)
    if diet:
        recipes = recipes.filter(categories__id=diet)
    if difficulty:
        recipes = recipes.filter(difficulty=difficulty)
    if max_time:
        try:
            recipes = recipes.filter(cooking_time__lte=int(max_time))
        except ValueError:
            pass
    
    recipes = recipes.distinct()
    
    paginator = Paginator(recipes, 9)
    page = request.GET.get('page')
    recipes = paginator.get_page(page)
    
    cuisines = Category.objects.filter(category_type='cuisine')
    meal_types = Category.objects.filter(category_type='meal_type')
    diets = Category.objects.filter(category_type='diet')
    
    return render(request, 'recipes/recipe_list.html', {
        'recipes': recipes,
        'cuisines': cuisines,
        'meal_types': meal_types,
        'diets': diets,
        'query': query,
        'selected_cuisine': cuisine,
        'selected_meal_type': meal_type,
        'selected_diet': diet,
        'selected_difficulty': difficulty,
        'selected_max_time': max_time,
    })

def recipe_detail(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    reviews = recipe.reviews.all()
    user_review = None
    
    if request.user.is_authenticated:
        user_review = Review.objects.filter(recipe=recipe, user=request.user).first()
    
    if request.method == 'POST' and request.user.is_authenticated:
        if user_review:
            form = ReviewForm(request.POST, instance=user_review)
        else:
            form = ReviewForm(request.POST)
        
        if form.is_valid():
            review = form.save(commit=False)
            review.recipe = recipe
            review.user = request.user
            review.save()
            messages.success(request, 'Review submitted successfully!')
            return redirect('recipe_detail', pk=pk)
    else:
        form = ReviewForm(instance=user_review) if user_review else ReviewForm()
    
    return render(request, 'recipes/recipe_detail.html', {
        'recipe': recipe,
        'reviews': reviews,
        'form': form,
        'user_review': user_review,
    })

@login_required
def recipe_create(request):
    if request.method == 'POST':
        form = RecipeForm(request.POST, request.FILES)
        if form.is_valid():
            recipe = form.save(commit=False)
            recipe.author = request.user
            recipe.save()
            form.save_m2m()
            messages.success(request, 'Recipe created successfully!')
            return redirect('recipe_detail', pk=recipe.pk)
    else:
        form = RecipeForm()
    return render(request, 'recipes/recipe_form.html', {'form': form, 'title': 'Add New Recipe'})

@login_required
def recipe_edit(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    if recipe.author != request.user:
        messages.error(request, 'You can only edit your own recipes.')
        return redirect('recipe_detail', pk=pk)
    
    if request.method == 'POST':
        form = RecipeForm(request.POST, request.FILES, instance=recipe)
        if form.is_valid():
            form.save()
            messages.success(request, 'Recipe updated successfully!')
            return redirect('recipe_detail', pk=pk)
    else:
        form = RecipeForm(instance=recipe)
    return render(request, 'recipes/recipe_form.html', {'form': form, 'title': 'Edit Recipe'})

@login_required
def recipe_delete(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    if recipe.author != request.user:
        messages.error(request, 'You can only delete your own recipes.')
        return redirect('recipe_detail', pk=pk)
    
    if request.method == 'POST':
        recipe.delete()
        messages.success(request, 'Recipe deleted successfully!')
        return redirect('dashboard')
    return render(request, 'recipes/recipe_confirm_delete.html', {'recipe': recipe})

@login_required
def delete_review(request, pk):
    review = get_object_or_404(Review, pk=pk)
    recipe_pk = review.recipe.pk
    if review.user != request.user:
        messages.error(request, 'You can only delete your own reviews.')
    else:
        review.delete()
        messages.success(request, 'Review deleted successfully!')
    return redirect('recipe_detail', pk=recipe_pk)
