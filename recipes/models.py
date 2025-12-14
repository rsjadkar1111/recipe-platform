from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class Category(models.Model):
    CATEGORY_TYPES = [
        ('cuisine', 'Cuisine'),
        ('meal_type', 'Meal Type'),
        ('diet', 'Dietary'),
    ]
    name = models.CharField(max_length=100)
    category_type = models.CharField(max_length=20, choices=CATEGORY_TYPES)
    
    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['category_type', 'name']
    
    def __str__(self):
        return f"{self.name} ({self.get_category_type_display()})"

class Recipe(models.Model):
    DIFFICULTY_CHOICES = [
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('hard', 'Hard'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    ingredients = models.TextField(help_text="Enter each ingredient on a new line")
    instructions = models.TextField(help_text="Enter step-by-step instructions")
    cooking_time = models.PositiveIntegerField(help_text="Cooking time in minutes")
    prep_time = models.PositiveIntegerField(help_text="Preparation time in minutes", default=0)
    servings = models.PositiveIntegerField(default=4)
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES, default='medium')
    image = models.ImageField(upload_to='recipe_images/', blank=True, null=True)
    
    calories = models.PositiveIntegerField(blank=True, null=True, help_text="Calories per serving")
    protein = models.DecimalField(max_digits=5, decimal_places=1, blank=True, null=True)
    carbs = models.DecimalField(max_digits=5, decimal_places=1, blank=True, null=True)
    fat = models.DecimalField(max_digits=5, decimal_places=1, blank=True, null=True)
    
    categories = models.ManyToManyField(Category, related_name='recipes', blank=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='recipes')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def get_ingredients_list(self):
        return [i.strip() for i in self.ingredients.split('\n') if i.strip()]
    
    def get_instructions_list(self):
        return [i.strip() for i in self.instructions.split('\n') if i.strip()]
    
    def average_rating(self):
        reviews = self.reviews.all()
        if reviews:
            return round(sum(r.rating for r in reviews) / len(reviews), 1)
        return 0
    
    def total_time(self):
        return self.prep_time + self.cooking_time

class Review(models.Model):
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    rating = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['recipe', 'user']
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username}'s review on {self.recipe.title}"
