"""
Recipe database and storage
Contains predefined recipes with ingredients, steps, and nutrition info
"""

from models import (
    Recipe, Ingredient, RecipeStep, NutritionInfo, DietaryType
)


class RecipeDatabase:
    """Stores and manages recipes"""
    
    def __init__(self):
        self.recipes = self._initialize_recipes()
    
    def _initialize_recipes(self):
        """Initialize the recipe database with sample recipes"""
        recipes = [
            # Quick Recipes (< 30 mins)
            Recipe(
                id="recipe_001",
                name="Spaghetti Aglio e Olio",
                description="Classic Italian pasta with garlic and olive oil",
                ingredients=[
                    Ingredient("spaghetti", 400, "grams"),
                    Ingredient("garlic", 6, "cloves"),
                    Ingredient("olive oil", 100, "ml"),
                    Ingredient("red chili", 1, "piece"),
                    Ingredient("salt", 5, "grams"),
                    Ingredient("parmesan", 50, "grams"),
                ],
                steps=[
                    RecipeStep(1, "Boil water with salt", 10),
                    RecipeStep(2, "Cook pasta until al dente", 10),
                    RecipeStep(3, "Slice garlic and chili", 3),
                    RecipeStep(4, "Heat olive oil and sauté garlic", 5),
                    RecipeStep(5, "Add cooked pasta and toss", 2),
                    RecipeStep(6, "Top with parmesan and serve", 2),
                ],
                total_time_minutes=28,
                servings=2,
                dietary_type=DietaryType.VEG,
                cuisine="Italian",
                difficulty="easy",
                nutrition_per_serving=NutritionInfo(
                    calories=520, protein=18, carbs=72, fat=16, fiber=3
                ),
                tags=["quick", "vegetarian", "pasta", "under-30-mins"]
            ),
            
            Recipe(
                id="recipe_002",
                name="Vegetable Stir Fry",
                description="Quick and healthy vegetable stir fry with soy sauce",
                ingredients=[
                    Ingredient("bell pepper", 200, "grams"),
                    Ingredient("broccoli", 150, "grams"),
                    Ingredient("carrot", 100, "grams"),
                    Ingredient("soy sauce", 30, "ml"),
                    Ingredient("garlic", 3, "cloves"),
                    Ingredient("ginger", 10, "grams"),
                    Ingredient("oil", 30, "ml"),
                    Ingredient("rice", 100, "grams"),
                ],
                steps=[
                    RecipeStep(1, "Cook rice in advance", 20),
                    RecipeStep(2, "Chop all vegetables", 5),
                    RecipeStep(3, "Mince garlic and ginger", 2),
                    RecipeStep(4, "Heat oil in wok/pan", 2),
                    RecipeStep(5, "Stir fry vegetables for 8 minutes", 8),
                    RecipeStep(6, "Add soy sauce and serve", 2),
                ],
                total_time_minutes=25,
                servings=2,
                dietary_type=DietaryType.VEG,
                cuisine="Asian",
                difficulty="easy",
                nutrition_per_serving=NutritionInfo(
                    calories=380, protein=12, carbs=58, fat=10, fiber=8
                ),
                tags=["quick", "healthy", "vegetarian", "under-30-mins", "low-calorie"]
            ),
            
            Recipe(
                id="recipe_003",
                name="Omelette with Cheese",
                description="Classic 3-egg omelette with melted cheese",
                ingredients=[
                    Ingredient("eggs", 3, "pieces"),
                    Ingredient("butter", 20, "grams"),
                    Ingredient("cheddar cheese", 50, "grams"),
                    Ingredient("salt", 2, "grams"),
                    Ingredient("pepper", 1, "grams"),
                    Ingredient("milk", 30, "ml"),
                ],
                steps=[
                    RecipeStep(1, "Beat eggs with milk, salt, and pepper", 2),
                    RecipeStep(2, "Heat butter in a non-stick pan", 2),
                    RecipeStep(3, "Pour egg mixture when butter is foamy", 1),
                    RecipeStep(4, "Cook for 2 minutes until edges set", 2),
                    RecipeStep(5, "Add cheese and fold", 1),
                    RecipeStep(6, "Slide onto plate and serve", 1),
                ],
                total_time_minutes=10,
                servings=1,
                dietary_type=DietaryType.NON_VEG,
                cuisine="International",
                difficulty="easy",
                nutrition_per_serving=NutritionInfo(
                    calories=420, protein=22, carbs=2, fat=35, fiber=0
                ),
                tags=["quick", "breakfast", "under-15-mins", "protein-rich"]
            ),
            
            Recipe(
                id="recipe_004",
                name="Tomato Soup",
                description="Creamy tomato soup with fresh basil",
                ingredients=[
                    Ingredient("tomatoes", 500, "grams"),
                    Ingredient("onion", 1, "piece"),
                    Ingredient("garlic", 3, "cloves"),
                    Ingredient("cream", 100, "ml"),
                    Ingredient("vegetable broth", 500, "ml"),
                    Ingredient("olive oil", 30, "ml"),
                    Ingredient("basil", 10, "grams"),
                    Ingredient("salt", 5, "grams"),
                ],
                steps=[
                    RecipeStep(1, "Heat olive oil in pot", 2),
                    RecipeStep(2, "Sauté onion and garlic", 3),
                    RecipeStep(3, "Add tomatoes and broth", 2),
                    RecipeStep(4, "Simmer for 15 minutes", 15),
                    RecipeStep(5, "Blend soup until smooth", 3),
                    RecipeStep(6, "Add cream and basil, season to taste", 2),
                ],
                total_time_minutes=27,
                servings=2,
                dietary_type=DietaryType.VEG,
                cuisine="International",
                difficulty="easy",
                nutrition_per_serving=NutritionInfo(
                    calories=220, protein=6, carbs=18, fat=14, fiber=4
                ),
                tags=["comfort-food", "vegetarian", "soup", "under-30-mins"]
            ),
            
            # Non-veg recipes
            Recipe(
                id="recipe_005",
                name="Grilled Chicken Breast",
                description="Perfectly grilled chicken breast with herbs",
                ingredients=[
                    Ingredient("chicken breast", 250, "grams"),
                    Ingredient("olive oil", 20, "ml"),
                    Ingredient("lemon", 1, "piece"),
                    Ingredient("garlic", 3, "cloves"),
                    Ingredient("rosemary", 5, "grams"),
                    Ingredient("salt", 3, "grams"),
                    Ingredient("pepper", 2, "grams"),
                ],
                steps=[
                    RecipeStep(1, "Mix oil, lemon juice, garlic, and herbs", 3),
                    RecipeStep(2, "Marinate chicken for 15 minutes", 15),
                    RecipeStep(3, "Preheat grill or pan", 3),
                    RecipeStep(4, "Grill chicken 6-7 minutes per side", 14),
                    RecipeStep(5, "Rest for 3 minutes", 3),
                    RecipeStep(6, "Serve immediately", 1),
                ],
                total_time_minutes=25,
                servings=1,
                dietary_type=DietaryType.NON_VEG,
                cuisine="International",
                difficulty="easy",
                nutrition_per_serving=NutritionInfo(
                    calories=280, protein=45, carbs=1, fat=10, fiber=0
                ),
                tags=["quick", "high-protein", "healthy", "grilled"]
            ),
            
            Recipe(
                id="recipe_006",
                name="Fish Tacos",
                description="Light and fresh fish tacos with cabbage slaw",
                ingredients=[
                    Ingredient("fish fillet", 300, "grams"),
                    Ingredient("tortillas", 4, "pieces"),
                    Ingredient("cabbage", 200, "grams"),
                    Ingredient("lime", 2, "pieces"),
                    Ingredient("cilantro", 10, "grams"),
                    Ingredient("oil", 30, "ml"),
                    Ingredient("salt", 3, "grams"),
                    Ingredient("chili powder", 5, "grams"),
                ],
                steps=[
                    RecipeStep(1, "Season fish with salt and chili powder", 3),
                    RecipeStep(2, "Shred cabbage finely", 3),
                    RecipeStep(3, "Prepare lime-cilantro dressing", 2),
                    RecipeStep(4, "Pan-fry fish until cooked through", 8),
                    RecipeStep(5, "Warm tortillas", 2),
                    RecipeStep(6, "Assemble tacos and serve", 3),
                ],
                total_time_minutes=20,
                servings=2,
                dietary_type=DietaryType.NON_VEG,
                cuisine="Mexican",
                difficulty="easy",
                nutrition_per_serving=NutritionInfo(
                    calories=350, protein=32, carbs=28, fat=12, fiber=3
                ),
                tags=["quick", "seafood", "under-30-mins", "healthy"]
            ),
            
            # Longer recipes
            Recipe(
                id="recipe_007",
                name="Chicken Biryani",
                description="Fragrant Indian rice dish with chicken",
                ingredients=[
                    Ingredient("rice", 300, "grams"),
                    Ingredient("chicken", 400, "grams"),
                    Ingredient("yogurt", 200, "ml"),
                    Ingredient("onion", 3, "pieces"),
                    Ingredient("ginger-garlic paste", 30, "grams"),
                    Ingredient("ghee", 100, "ml"),
                    Ingredient("biryani masala", 15, "grams"),
                    Ingredient("mint", 20, "grams"),
                    Ingredient("saffron", 1, "grams"),
                    Ingredient("milk", 100, "ml"),
                ],
                steps=[
                    RecipeStep(1, "Marinate chicken in yogurt and spices", 30),
                    RecipeStep(2, "Soak rice and parboil", 15),
                    RecipeStep(3, "Fry onions until golden", 10),
                    RecipeStep(4, "Layer rice and chicken alternately", 5),
                    RecipeStep(5, "Cook on high heat for 2 minutes", 2),
                    RecipeStep(6, "Cook on low heat for 30 minutes", 30),
                    RecipeStep(7, "Rest for 5 minutes before serving", 5),
                ],
                total_time_minutes=95,
                servings=4,
                dietary_type=DietaryType.NON_VEG,
                cuisine="Indian",
                difficulty="hard",
                nutrition_per_serving=NutritionInfo(
                    calories=680, protein=35, carbs=58, fat=32, fiber=1
                ),
                tags=["indian", "rice", "special-occasion"]
            ),
            
            Recipe(
                id="recipe_008",
                name="Vegetable Curry",
                description="Rich and creamy vegetable curry with coconut milk",
                ingredients=[
                    Ingredient("carrots", 150, "grams"),
                    Ingredient("cauliflower", 200, "grams"),
                    Ingredient("potato", 150, "grams"),
                    Ingredient("onion", 1, "piece"),
                    Ingredient("coconut milk", 400, "ml"),
                    Ingredient("tomato", 100, "grams"),
                    Ingredient("curry paste", 30, "grams"),
                    Ingredient("oil", 30, "ml"),
                    Ingredient("salt", 5, "grams"),
                ],
                steps=[
                    RecipeStep(1, "Heat oil and sauté onions", 3),
                    RecipeStep(2, "Add curry paste", 2),
                    RecipeStep(3, "Add vegetables and stir fry", 5),
                    RecipeStep(4, "Pour coconut milk", 1),
                    RecipeStep(5, "Simmer for 20 minutes until vegetables soften", 20),
                    RecipeStep(6, "Season with salt and serve", 2),
                ],
                total_time_minutes=33,
                servings=2,
                dietary_type=DietaryType.VEG,
                cuisine="Indian",
                difficulty="medium",
                nutrition_per_serving=NutritionInfo(
                    calories=320, protein=10, carbs=42, fat=12, fiber=10
                ),
                tags=["vegetarian", "curry", "healthy"]
            ),
            
            Recipe(
                id="recipe_009",
                name="Caesar Salad",
                description="Fresh romaine lettuce with homemade Caesar dressing",
                ingredients=[
                    Ingredient("romaine lettuce", 200, "grams"),
                    Ingredient("parmesan", 50, "grams"),
                    Ingredient("croutons", 100, "grams"),
                    Ingredient("lemon juice", 30, "ml"),
                    Ingredient("garlic", 2, "cloves"),
                    Ingredient("olive oil", 60, "ml"),
                    Ingredient("worcestershire sauce", 10, "ml"),
                    Ingredient("salt", 2, "grams"),
                ],
                steps=[
                    RecipeStep(1, "Make dressing with garlic, lemon, and olive oil", 5),
                    RecipeStep(2, "Add worcestershire sauce to dressing", 1),
                    RecipeStep(3, "Wash and chop romaine lettuce", 3),
                    RecipeStep(4, "Toss lettuce with dressing", 2),
                    RecipeStep(5, "Add croutons and shredded parmesan", 1),
                    RecipeStep(6, "Serve immediately", 1),
                ],
                total_time_minutes=12,
                servings=2,
                dietary_type=DietaryType.VEG,
                cuisine="International",
                difficulty="easy",
                nutrition_per_serving=NutritionInfo(
                    calories=380, protein=12, carbs=24, fat=28, fiber=4
                ),
                tags=["quick", "salad", "under-15-mins", "vegetarian"]
            ),
            
            Recipe(
                id="recipe_010",
                name="Chocolate Chip Cookies",
                description="Crispy and chewy chocolate chip cookies",
                ingredients=[
                    Ingredient("flour", 250, "grams"),
                    Ingredient("butter", 200, "grams"),
                    Ingredient("sugar", 150, "grams"),
                    Ingredient("brown sugar", 150, "grams"),
                    Ingredient("eggs", 2, "pieces"),
                    Ingredient("vanilla extract", 10, "ml"),
                    Ingredient("baking soda", 5, "grams"),
                    Ingredient("salt", 3, "grams"),
                    Ingredient("chocolate chips", 200, "grams"),
                ],
                steps=[
                    RecipeStep(1, "Cream butter and sugars", 5),
                    RecipeStep(2, "Beat in eggs and vanilla", 2),
                    RecipeStep(3, "Mix flour, baking soda, salt", 2),
                    RecipeStep(4, "Combine wet and dry ingredients", 2),
                    RecipeStep(5, "Fold in chocolate chips", 2),
                    RecipeStep(6, "Drop onto baking sheet", 3),
                    RecipeStep(7, "Bake at 375°F for 10-12 minutes", 12),
                ],
                total_time_minutes=30,
                servings=24,
                dietary_type=DietaryType.VEG,
                cuisine="American",
                difficulty="easy",
                nutrition_per_serving=NutritionInfo(
                    calories=210, protein=2, carbs=28, fat=11, fiber=1
                ),
                tags=["dessert", "baking", "vegetarian"]
            ),
        ]
        
        return {recipe.id: recipe for recipe in recipes}
    
    def get_all_recipes(self):
        """Get all recipes"""
        return list(self.recipes.values())
    
    def get_recipe_by_id(self, recipe_id: str):
        """Get a recipe by ID"""
        return self.recipes.get(recipe_id)
    
    def filter_by_dietary_type(self, dietary_type: str):
        """Filter recipes by dietary type"""
        if dietary_type.lower() == "all":
            return list(self.recipes.values())
        
        try:
            dietary_enum = DietaryType(dietary_type.lower())
        except ValueError:
            return list(self.recipes.values())
        
        return [
            recipe for recipe in self.recipes.values()
            if recipe.dietary_type == dietary_enum
        ]
    
    def filter_by_time(self, max_minutes: int):
        """Filter recipes by cooking time"""
        return [
            recipe for recipe in self.recipes.values()
            if recipe.total_time_minutes <= max_minutes
        ]
    
    def get_quick_recipes(self, max_minutes: int = 30):
        """Get recipes that can be made within max_minutes"""
        return self.filter_by_time(max_minutes)
