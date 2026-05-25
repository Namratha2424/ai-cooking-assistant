"""
Data models for the AI Cooking Assistant
"""

from dataclasses import dataclass, field
from typing import List, Dict, Optional
from enum import Enum


class DietaryType(Enum):
    """Enum for dietary preferences"""
    VEG = "vegetarian"
    NON_VEG = "non-vegetarian"
    VEGAN = "vegan"
    ALL = "all"


@dataclass
class Ingredient:
    """Model for an ingredient"""
    name: str
    quantity: float
    unit: str  # grams, ml, cups, tbsp, etc.
    
    def to_dict(self):
        return {
            "name": self.name,
            "quantity": self.quantity,
            "unit": self.unit
        }


@dataclass
class RecipeStep:
    """Model for a cooking step"""
    step_number: int
    instruction: str
    duration_minutes: int  # How long this step takes
    
    def to_dict(self):
        return {
            "step_number": self.step_number,
            "instruction": self.instruction,
            "duration_minutes": self.duration_minutes
        }


@dataclass
class NutritionInfo:
    """Model for nutrition information"""
    calories: float
    protein: float  # grams
    carbs: float  # grams
    fat: float  # grams
    fiber: float  # grams
    
    def to_dict(self):
        return {
            "calories": self.calories,
            "protein": self.protein,
            "carbs": self.carbs,
            "fat": self.fat,
            "fiber": self.fiber
        }


@dataclass
class Recipe:
    """Model for a complete recipe"""
    id: str
    name: str
    description: str
    ingredients: List[Ingredient]
    steps: List[RecipeStep]
    total_time_minutes: int
    servings: int
    dietary_type: DietaryType
    cuisine: str  # e.g., "Italian", "Indian", "Asian"
    difficulty: str  # "easy", "medium", "hard"
    nutrition_per_serving: NutritionInfo
    tags: List[str] = field(default_factory=list)  # e.g., ["quick", "healthy", "no-bake"]
    required_ingredients_count: int = 0  # Calculated based on match
    matching_percentage: float = 0.0  # Calculated based on available ingredients
    
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "ingredients": [ing.to_dict() for ing in self.ingredients],
            "steps": [step.to_dict() for step in self.steps],
            "total_time_minutes": self.total_time_minutes,
            "servings": self.servings,
            "dietary_type": self.dietary_type.value,
            "cuisine": self.cuisine,
            "difficulty": self.difficulty,
            "nutrition_per_serving": self.nutrition_per_serving.to_dict(),
            "tags": self.tags,
            "required_ingredients_count": self.required_ingredients_count,
            "matching_percentage": round(self.matching_percentage, 2)
        }


@dataclass
class RecipeRequest:
    """Model for recipe search request"""
    ingredients: List[str]
    max_time_minutes: Optional[int] = None
    dietary_type: str = "all"
    min_matching_percentage: float = 50.0
    exclude_ingredients: List[str] = field(default_factory=list)
    
    def to_dict(self):
        return {
            "ingredients": self.ingredients,
            "max_time_minutes": self.max_time_minutes,
            "dietary_type": self.dietary_type,
            "min_matching_percentage": self.min_matching_percentage,
            "exclude_ingredients": self.exclude_ingredients
        }


@dataclass
class RecipeResponse:
    """Model for recipe search response"""
    recipes: List[Recipe]
    total_recipes: int
    query_ingredients: List[str]
    search_criteria: Dict
    
    def to_dict(self):
        return {
            "recipes": [recipe.to_dict() for recipe in self.recipes],
            "total_recipes": self.total_recipes,
            "query_ingredients": self.query_ingredients,
            "search_criteria": self.search_criteria
        }
