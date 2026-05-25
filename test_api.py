"""
Test utilities for the AI Cooking Assistant
Run this file to test the API locally
"""

import requests
import json
from typing import Dict, Any


class CookingAssistantClient:
    """Client for testing the Cooking Assistant API"""
    
    def __init__(self, base_url: str = "http://localhost:5000"):
        self.base_url = base_url
        self.api_version = "v1"
    
    def _make_request(self, method: str, endpoint: str, **kwargs) -> Dict[str, Any]:
        """Make HTTP request to API"""
        url = f"{self.base_url}/api/{self.api_version}/{endpoint}"
        headers = kwargs.get("headers", {})
        headers["Content-Type"] = "application/json"
        kwargs["headers"] = headers
        
        try:
            response = requests.request(method, url, **kwargs)
            return response.json()
        except Exception as e:
            return {"error": str(e)}
    
    def health_check(self) -> Dict[str, Any]:
        """Check if API is healthy"""
        return self._make_request("GET", "health")
    
    def search_recipes(
        self,
        ingredients: list,
        max_time_minutes: int = None,
        dietary_type: str = "all",
        min_matching_percentage: float = 50.0,
        exclude_ingredients: list = None
    ) -> Dict[str, Any]:
        """Search for recipes"""
        data = {
            "ingredients": ingredients,
            "dietary_type": dietary_type,
            "min_matching_percentage": min_matching_percentage
        }
        
        if max_time_minutes:
            data["max_time_minutes"] = max_time_minutes
        if exclude_ingredients:
            data["exclude_ingredients"] = exclude_ingredients
        
        return self._make_request("POST", "recipes/search", json=data)
    
    def get_quick_recipes(
        self,
        ingredients: list,
        max_time_minutes: int = 10,
        dietary_type: str = "all"
    ) -> Dict[str, Any]:
        """Get quick recipes"""
        data = {
            "ingredients": ingredients,
            "max_time_minutes": max_time_minutes,
            "dietary_type": dietary_type
        }
        return self._make_request("POST", "recipes/quick", json=data)
    
    def get_recipe(self, recipe_id: str) -> Dict[str, Any]:
        """Get recipe details"""
        return self._make_request("GET", f"recipes/{recipe_id}")
    
    def get_missing_ingredients(
        self,
        recipe_id: str,
        available_ingredients: list
    ) -> Dict[str, Any]:
        """Get missing ingredients for recipe"""
        data = {"ingredients": available_ingredients}
        return self._make_request(
            "POST",
            f"recipes/{recipe_id}/missing-ingredients",
            json=data
        )
    
    def get_recipes_by_type(self, dietary_type: str) -> Dict[str, Any]:
        """Get recipes by dietary type"""
        return self._make_request("GET", f"recipes/by-dietary-type/{dietary_type}")
    
    def get_recipes_by_time(self, max_minutes: int) -> Dict[str, Any]:
        """Get recipes by cooking time"""
        return self._make_request("GET", f"recipes/by-time/{max_minutes}")
    
    def get_all_recipes(self) -> Dict[str, Any]:
        """Get all recipes"""
        return self._make_request("GET", "recipes/all")


def print_result(title: str, result: Dict[str, Any]):
    """Pretty print API result"""
    print(f"\n{'='*60}")
    print(f"📋 {title}")
    print(f"{'='*60}")
    print(json.dumps(result, indent=2))


def run_tests():
    """Run test suite"""
    client = CookingAssistantClient()
    
    print("\n" + "="*60)
    print("🍳 AI Cooking Assistant - API Test Suite")
    print("="*60)
    
    # Test 1: Health Check
    print_result("Test 1: Health Check", client.health_check())
    
    # Test 2: Search recipes with available ingredients
    result = client.search_recipes(
        ingredients=["tomato", "onion", "garlic", "pasta"],
        dietary_type="veg"
    )
    print_result("Test 2: Search Veg Recipes", result)
    
    # Test 3: Get quick recipes
    result = client.get_quick_recipes(
        ingredients=["egg", "butter", "cheese"],
        max_time_minutes=15
    )
    print_result("Test 3: Quick Recipes (15 mins)", result)
    
    # Test 4: Get recipe details
    result = client.get_recipe("recipe_001")
    print_result("Test 4: Recipe Details", result)
    
    # Test 5: Get missing ingredients
    result = client.get_missing_ingredients(
        recipe_id="recipe_001",
        available_ingredients=["spaghetti", "garlic"]
    )
    print_result("Test 5: Missing Ingredients", result)
    
    # Test 6: Get all vegetarian recipes
    result = client.get_recipes_by_type("veg")
    print_result("Test 6: All Vegetarian Recipes", result)
    
    # Test 7: Get recipes under 20 minutes
    result = client.get_recipes_by_time(20)
    print_result("Test 7: Recipes Under 20 Minutes", result)
    
    # Test 8: Search non-veg recipes under 30 minutes
    result = client.search_recipes(
        ingredients=["chicken", "oil", "salt"],
        max_time_minutes=30,
        dietary_type="non-veg"
    )
    print_result("Test 8: Non-Veg Recipes Under 30 Minutes", result)
    
    # Test 9: Search with high matching percentage
    result = client.search_recipes(
        ingredients=["spaghetti", "garlic", "olive oil", "red chili", "salt", "parmesan"],
        min_matching_percentage=80
    )
    print_result("Test 9: High Match Recipes", result)
    
    # Test 10: Get all recipes
    result = client.get_all_recipes()
    total_recipes = result.get("data", {}).get("total_recipes", 0)
    print(f"\n{'='*60}")
    print(f"✅ Total Recipes in Database: {total_recipes}")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    run_tests()
