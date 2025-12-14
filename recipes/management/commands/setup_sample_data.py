from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from recipes.models import Category, Recipe, Review

class Command(BaseCommand):
    help = 'Setup sample data for the recipe platform'

    def handle(self, *args, **options):
        cuisines = ['Indian', 'Italian', 'Mexican', 'Chinese', 'American', 'Japanese', 'Thai', 'French']
        for name in cuisines:
            Category.objects.get_or_create(name=name, category_type='cuisine')
        
        meal_types = ['Breakfast', 'Lunch', 'Dinner', 'Snack', 'Dessert', 'Appetizer']
        for name in meal_types:
            Category.objects.get_or_create(name=name, category_type='meal_type')
        
        diets = ['Vegetarian', 'Vegan', 'Gluten-Free', 'Keto', 'Low-Carb', 'Dairy-Free']
        for name in diets:
            Category.objects.get_or_create(name=name, category_type='diet')
        
        self.stdout.write(self.style.SUCCESS('Categories created successfully!'))
        
        if not User.objects.filter(username='demo').exists():
            demo_user = User.objects.create_user(
                username='demo',
                email='demo@example.com',
                password='demo1234',
                first_name='Demo',
                last_name='User'
            )
            self.stdout.write(self.style.SUCCESS('Demo user created (username: demo, password: demo1234)'))
        else:
            demo_user = User.objects.get(username='demo')
        
        if not Recipe.objects.exists():
            italian = Category.objects.get(name='Italian')
            dinner = Category.objects.get(name='Dinner')
            vegetarian = Category.objects.get(name='Vegetarian')
            
            recipe1 = Recipe.objects.create(
                title='Classic Margherita Pizza',
                description='A traditional Italian pizza with fresh tomatoes, mozzarella, and basil. Simple yet delicious!',
                ingredients='2 cups all-purpose flour\n1 cup warm water\n1 tsp yeast\n1 tsp salt\n2 tbsp olive oil\n1 cup tomato sauce\n2 cups mozzarella cheese\nFresh basil leaves\nSalt and pepper to taste',
                instructions='Mix flour, water, yeast, and salt to make dough. Let rise for 1 hour.\nRoll out dough into a circle.\nSpread tomato sauce evenly.\nAdd mozzarella cheese on top.\nBake at 450F for 12-15 minutes.\nTop with fresh basil before serving.',
                cooking_time=15,
                prep_time=75,
                servings=4,
                difficulty='medium',
                calories=285,
                protein=12,
                carbs=36,
                fat=10,
                author=demo_user
            )
            recipe1.categories.add(italian, dinner, vegetarian)
            
            indian = Category.objects.get(name='Indian')
            recipe2 = Recipe.objects.create(
                title='Butter Chicken',
                description='Creamy and flavorful North Indian curry with tender chicken pieces in a rich tomato-based sauce.',
                ingredients='500g chicken breast\n2 cups tomato puree\n1 cup heavy cream\n2 tbsp butter\n1 onion, chopped\n4 garlic cloves\n1 inch ginger\n2 tsp garam masala\n1 tsp turmeric\n1 tsp cumin\nSalt to taste\nFresh cilantro',
                instructions='Marinate chicken with yogurt and spices for 30 minutes.\nCook chicken in butter until golden.\nSaute onion, garlic, and ginger.\nAdd tomato puree and spices.\nSimmer for 15 minutes.\nAdd cream and cooked chicken.\nGarnish with cilantro and serve with rice.',
                cooking_time=45,
                prep_time=40,
                servings=4,
                difficulty='medium',
                calories=420,
                protein=35,
                carbs=15,
                fat=25,
                author=demo_user
            )
            recipe2.categories.add(indian, dinner)
            
            american = Category.objects.get(name='American')
            breakfast = Category.objects.get(name='Breakfast')
            recipe3 = Recipe.objects.create(
                title='Fluffy Pancakes',
                description='Light and fluffy American-style pancakes perfect for a weekend breakfast.',
                ingredients='1.5 cups flour\n3.5 tsp baking powder\n1 tbsp sugar\n1/4 tsp salt\n1.25 cups milk\n1 egg\n3 tbsp melted butter\nMaple syrup for serving',
                instructions='Mix dry ingredients in a bowl.\nWhisk milk, egg, and melted butter.\nCombine wet and dry ingredients.\nHeat a griddle over medium heat.\nPour 1/4 cup batter for each pancake.\nFlip when bubbles form on surface.\nServe with maple syrup and butter.',
                cooking_time=20,
                prep_time=10,
                servings=4,
                difficulty='easy',
                calories=220,
                protein=6,
                carbs=32,
                fat=8,
                author=demo_user
            )
            recipe3.categories.add(american, breakfast, vegetarian)
            
            mexican = Category.objects.get(name='Mexican')
            recipe4 = Recipe.objects.create(
                title='Classic Guacamole',
                description='Fresh and zesty Mexican avocado dip, perfect as an appetizer or topping.',
                ingredients='3 ripe avocados\n1 lime, juiced\n1 tsp salt\n1/2 cup diced onion\n3 tbsp fresh cilantro\n2 roma tomatoes, diced\n1 tsp minced garlic\n1 pinch cayenne pepper',
                instructions='Cut avocados in half and remove pit.\nScoop out flesh into a bowl.\nMash with a fork to desired consistency.\nAdd lime juice and salt.\nMix in onion, cilantro, tomatoes, and garlic.\nAdd cayenne pepper.\nRefrigerate for 1 hour before serving.',
                cooking_time=0,
                prep_time=15,
                servings=6,
                difficulty='easy',
                calories=160,
                protein=2,
                carbs=9,
                fat=15,
                author=demo_user
            )
            appetizer = Category.objects.get(name='Appetizer')
            vegan = Category.objects.get(name='Vegan')
            recipe4.categories.add(mexican, appetizer, vegan)
            
            self.stdout.write(self.style.SUCCESS('Sample recipes created successfully!'))
        
        self.stdout.write(self.style.SUCCESS('Setup complete!'))
