"""
Recipe matching engine - matches available ingredients to recipes
Handles ingredient matching, filtering, and ranking
"""

from typing import List, Dict, Tuple
from models import Recipe, DietaryType
from recipe_database import RecipeDatabase


class RecipeMatcher:
    """Matches available ingredients to recipes and filters by preferences"""
    
    def __init__(self):
        self.db = RecipeDatabase()
        self.common_substitutions = {
            "butter": ["ghee", "oil"],
            "milk": ["cream", "yogurt"],
            "tomato": ["tomato sauce", "tomato paste"],
            "garlic": ["garlic powder", "garlic paste"],
            "ginger": ["ginger powder", "ginger-garlic paste"],
            "olive oil": ["oil", "vegetable oil", "canola oil"],
            "cheddar": ["cheese", "mozzarella"],
            "chicken": ["turkey", "tofu"],
            "fish": ["salmon", "cod", "tilapia"],
            "salt": ["sea salt", "kosher salt"],
        }
    
    def normalize_ingredient(self, ingredient: str) -> str:
        """Normalize ingredient name for matching"""
        return ingredient.strip().lower()
    
    def is_ingredient_available(self, required_ingredient: str, available_ingredients: List[str]) -> bool:
        """Check if a required ingredient is available or can be substituted"""
        normalized_required = self.normalize_ingredient(required_ingredient)
        normalized_available = [self.normalize_ingredient(ing) for ing in available_ingredients]
        
        # Exact match
        if normalized_required in normalized_available:
            return True
        
        # Check substitutions
        if normalized_required in self.common_substitutions:
            substitutes = self.common_substitutions[normalized_required]
            for substitute in substitutes:
                if self.normalize_ingredient(substitute) in normalized_available:
                    return True
        
        # Reverse check - if available ingredient can substitute required
        for available in normalized_available:
            if available in self.common_substitutions:
                if normalized_required in self.common_substitutions[available]:
                    return True
        
        return False
    
    def calculate_match_percentage(self, recipe: Recipe, available_ingredients: List[str]) -> float:
        """Calculate what percentage of recipe ingredients are available"""
        if not recipe.ingredients:
            return 0.0
        
        matching_count = 0
        for ingredient in recipe.ingredients:
            if self.is_ingredient_available(ingredient.name, available_ingredients):
                matching_count += 1
        
        return (matching_count / len(recipe.ingredients)) * 100
    
    def find_recipes(
        self,
        available_ingredients: List[str],
        max_time_minutes: int = None,
        dietary_type: str = "all",
        min_matching_percentage: float = 50.0,
        exclude_ingredients: List[str] = None
    ) -> List[Recipe]:
        """
        Find recipes based on available ingredients and filters
        
        Args:
            available_ingredients: List of ingredients the user has
            max_time_minutes: Maximum cooking time (optional)
            dietary_type: "veg", "non-veg", "vegan", or "all"
            min_matching_percentage: Minimum % of ingredients that must be available
            exclude_ingredients: Ingredients to exclude from results
        
        Returns:
            List of matching recipes sorted by match percentage
        """
        exclude_ingredients = exclude_ingredients or []
        exclude_ingredients = [self.normalize_ingredient(ing) for ing in exclude_ingredients]
        
        matching_recipes = []
        
        # Get all recipes and filter by dietary type
        recipes = self.db.filter_by_dietary_type(dietary_type)
        
        for recipe in recipes:
            # Check if recipe contains excluded ingredients
            recipe_has_excluded = False
            for ingredient in recipe.ingredients:
                if self.normalize_ingredient(ingredient.name) in exclude_ingredients:
                    recipe_has_excluded = True
                    break
            
            if recipe_has_excluded:
                continue
            
            # Calculate match percentage
            match_percentage = self.calculate_match_percentage(recipe, available_ingredients)
            
            # Skip if match is below threshold
            if match_percentage < min_matching_percentage:
                continue
            
            # Filter by time if specified
            if max_time_minutes and recipe.total_time_minutes > max_time_minutes:
                continue
            
            # Create a copy and set match info
            recipe_copy = Recipe(
                id=recipe.id,
                name=recipe.name,
                description=recipe.description,
                ingredients=recipe.ingredients,
                steps=recipe.steps,
                total_time_minutes=recipe.total_time_minutes,
                servings=recipe.servings,
                dietary_type=recipe.dietary_type,
                cuisine=recipe.cuisine,
                difficulty=recipe.difficulty,
                nutrition_per_serving=recipe.nutrition_per_serving,
                tags=recipe.tags,
                required_ingredients_count=len(recipe.ingredients),
                matching_percentage=match_percentage
            )
            
            matching_recipes.append(recipe_copy)
        
        # Sort by match percentage (descending), then by time (ascending)
        matching_recipes.sort(
            key=lambda r: (-r.matching_percentage, r.total_time_minutes)
        )
        
        return matching_recipes
    
    def get_quick_recipes(
        self,
        available_ingredients: List[str],
        max_time_minutes: int = 10,
        dietary_type: str = "all",
        min_matching_percentage: float = 40.0
    ) -> List[Recipe]:
        """
        Get recipes that can be made in a specified time frame
        
        Args:
            available_ingredients: List of available ingredients
            max_time_minutes: Maximum time (default 10 minutes)
            dietary_type: Dietary preference
            min_matching_percentage: Minimum match percentage
        
        Returns:
            List of quick recipes
        """
        return self.find_recipes(
            available_ingredients=available_ingredients,
            max_time_minutes=max_time_minutes,
            dietary_type=dietary_type,
            min_matching_percentage=min_matching_percentage
        )
    
    def get_recipe_details(self, recipe_id: str) -> Recipe:
        """Get detailed information about a specific recipe"""
        return self.db.get_recipe_by_id(recipe_id)
    
    def get_missing_ingredients(self, recipe: Recipe, available_ingredients: List[str]) -> List[str]:
        """Get list of missing ingredients for a recipe"""
        missing = []
        for ingredient in recipe.ingredients:
            if not self.is_ingredient_available(ingredient.name, available_ingredients):
                missing.append(ingredient.name)
        return missing
    
    def get_nutrition_summary(self, recipes: List[Recipe]) -> Dict:
        """Get nutrition summary for a list of recipes"""
        if not recipes:
            return {}
        
        total_calories = sum(r.nutrition_per_serving.calories for r in recipes)
        avg_calories = total_calories / len(recipes)
        avg_protein = sum(r.nutrition_per_serving.protein for r in recipes) / len(recipes)
        avg_carbs = sum(r.nutrition_per_serving.carbs for r in recipes) / len(recipes)
        avg_fat = sum(r.nutrition_per_serving.fat for r in recipes) / len(recipes)
        
        return {
            "total_calories": round(total_calories, 2),
            "average_calories_per_recipe": round(avg_calories, 2),
            "average_protein": round(avg_protein, 2),
            "average_carbs": round(avg_carbs, 2),
            "average_fat": round(avg_fat, 2)
        }
