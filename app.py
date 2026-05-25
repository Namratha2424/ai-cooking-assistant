"""
AI Cooking Assistant Backend - Flask Application
Main API endpoints for recipe search and recommendations
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
from config import get_config
from models import RecipeRequest, RecipeResponse, DietaryType
from recipe_matcher import RecipeMatcher


# Initialize Flask app
app = Flask(__name__)
config = get_config()
app.config.from_object(config)

# Enable CORS
CORS(app, resources={r"/api/*": {"origins": config.CORS_ORIGINS}})

# Initialize recipe matcher
matcher = RecipeMatcher()


# ==================== Helper Functions ====================

def create_response(success: bool, data=None, message: str = "", status_code: int = 200):
    """Create standardized API response"""
    response = {
        "success": success,
        "timestamp": datetime.utcnow().isoformat(),
        "data": data,
        "message": message
    }
    return jsonify(response), status_code


def validate_ingredients(ingredients):
    """Validate ingredients list"""
    if not isinstance(ingredients, list):
        return False, "Ingredients must be a list"
    
    if len(ingredients) == 0:
        return False, "At least one ingredient is required"
    
    if len(ingredients) > 50:
        return False, "Maximum 50 ingredients allowed"
    
    # Check if all items are strings
    for ing in ingredients:
        if not isinstance(ing, str) or len(ing.strip()) == 0:
            return False, "All ingredients must be non-empty strings"
    
    return True, "Valid"


# ==================== API Endpoints ====================

@app.route("/api/v1/health", methods=["GET"])
def health_check():
    """Health check endpoint"""
    return create_response(
        success=True,
        data={
            "status": "healthy",
            "service": "AI Cooking Assistant Backend",
            "version": "1.0.0"
        },
        message="Service is running"
    )


@app.route("/api/v1/recipes/search", methods=["POST"])
def search_recipes():
    """
    Search for recipes based on available ingredients
    
    Request body:
    {
        "ingredients": ["tomato", "onion", "garlic"],
        "max_time_minutes": 30,
        "dietary_type": "veg",
        "min_matching_percentage": 50,
        "exclude_ingredients": []
    }
    
    Returns: List of matching recipes with match percentage
    """
    try:
        data = request.get_json()
        
        if not data:
            return create_response(
                success=False,
                message="Request body is required",
                status_code=400
            )
        
        # Validate ingredients
        ingredients = data.get("ingredients", [])
        valid, message = validate_ingredients(ingredients)
        if not valid:
            return create_response(
                success=False,
                message=message,
                status_code=400
            )
        
        # Get optional parameters
        max_time = data.get("max_time_minutes")
        dietary_type = data.get("dietary_type", "all").lower()
        min_match = data.get("min_matching_percentage", config.MIN_MATCHING_PERCENTAGE)
        exclude_ingredients = data.get("exclude_ingredients", [])
        
        # Validate dietary type
        valid_types = [dtype.value for dtype in DietaryType]
        if dietary_type not in valid_types and dietary_type != "all":
            return create_response(
                success=False,
                message=f"Invalid dietary_type. Must be one of: {', '.join(valid_types)}",
                status_code=400
            )
        
        # Validate min_match percentage
        if not (0 <= min_match <= 100):
            return create_response(
                success=False,
                message="min_matching_percentage must be between 0 and 100",
                status_code=400
            )
        
        # Search recipes
        recipes = matcher.find_recipes(
            available_ingredients=ingredients,
            max_time_minutes=max_time,
            dietary_type=dietary_type,
            min_matching_percentage=min_match,
            exclude_ingredients=exclude_ingredients
        )
        
        # Limit results
        recipes = recipes[:config.MAX_RECIPES_RETURN]
        
        # Get nutrition summary
        nutrition_summary = matcher.get_nutrition_summary(recipes)
        
        return create_response(
            success=True,
            data={
                "recipes": [recipe.to_dict() for recipe in recipes],
                "total_recipes": len(recipes),
                "query_ingredients": ingredients,
                "search_criteria": {
                    "dietary_type": dietary_type,
                    "max_time_minutes": max_time,
                    "min_matching_percentage": min_match
                },
                "nutrition_summary": nutrition_summary
            },
            message=f"Found {len(recipes)} recipes matching your ingredients"
        )
    
    except Exception as e:
        return create_response(
            success=False,
            message=f"Error searching recipes: {str(e)}",
            status_code=500
        )


@app.route("/api/v1/recipes/quick", methods=["POST"])
def get_quick_recipes():
    """
    Get recipes that can be made in 10 minutes or less
    
    Request body:
    {
        "ingredients": ["egg", "butter", "cheese"],
        "max_time_minutes": 10,
        "dietary_type": "all"
    }
    
    Returns: List of quick recipes
    """
    try:
        data = request.get_json()
        
        if not data:
            return create_response(
                success=False,
                message="Request body is required",
                status_code=400
            )
        
        # Validate ingredients
        ingredients = data.get("ingredients", [])
        valid, message = validate_ingredients(ingredients)
        if not valid:
            return create_response(
                success=False,
                message=message,
                status_code=400
            )
        
        # Get optional parameters
        max_time = data.get("max_time_minutes", config.QUICK_RECIPE_MAX_MINUTES)
        dietary_type = data.get("dietary_type", "all").lower()
        
        # Get quick recipes
        recipes = matcher.get_quick_recipes(
            available_ingredients=ingredients,
            max_time_minutes=max_time,
            dietary_type=dietary_type
        )
        
        recipes = recipes[:config.MAX_RECIPES_RETURN]
        
        return create_response(
            success=True,
            data={
                "recipes": [recipe.to_dict() for recipe in recipes],
                "total_recipes": len(recipes),
                "max_time_minutes": max_time,
                "message": f"Found {len(recipes)} recipes that can be made in {max_time} minutes or less"
            }
        )
    
    except Exception as e:
        return create_response(
            success=False,
            message=f"Error fetching quick recipes: {str(e)}",
            status_code=500
        )


@app.route("/api/v1/recipes/<recipe_id>", methods=["GET"])
def get_recipe_details(recipe_id: str):
    """
    Get detailed information about a specific recipe
    
    URL: /api/v1/recipes/recipe_001
    Returns: Recipe details with all ingredients and steps
    """
    try:
        recipe = matcher.get_recipe_details(recipe_id)
        
        if not recipe:
            return create_response(
                success=False,
                message=f"Recipe with ID '{recipe_id}' not found",
                status_code=404
            )
        
        return create_response(
            success=True,
            data=recipe.to_dict(),
            message="Recipe details retrieved successfully"
        )
    
    except Exception as e:
        return create_response(
            success=False,
            message=f"Error fetching recipe details: {str(e)}",
            status_code=500
        )


@app.route("/api/v1/recipes/<recipe_id>/missing-ingredients", methods=["POST"])
def get_missing_ingredients(recipe_id: str):
    """
    Get missing ingredients for a specific recipe
    
    Request body:
    {
        "ingredients": ["tomato", "onion"]
    }
    
    Returns: List of missing ingredients
    """
    try:
        recipe = matcher.get_recipe_details(recipe_id)
        
        if not recipe:
            return create_response(
                success=False,
                message=f"Recipe with ID '{recipe_id}' not found",
                status_code=404
            )
        
        data = request.get_json()
        available_ingredients = data.get("ingredients", []) if data else []
        
        missing = matcher.get_missing_ingredients(recipe, available_ingredients)
        
        return create_response(
            success=True,
            data={
                "recipe_id": recipe_id,
                "recipe_name": recipe.name,
                "missing_ingredients": missing,
                "missing_count": len(missing),
                "total_ingredients": len(recipe.ingredients)
            },
            message=f"Recipe requires {len(missing)} additional ingredients"
        )
    
    except Exception as e:
        return create_response(
            success=False,
            message=f"Error getting missing ingredients: {str(e)}",
            status_code=500
        )


@app.route("/api/v1/recipes/by-dietary-type/<dietary_type>", methods=["GET"])
def get_recipes_by_dietary_type(dietary_type: str):
    """
    Get all recipes of a specific dietary type
    
    URL: /api/v1/recipes/by-dietary-type/veg
    Options: veg, non-veg, vegan, all
    """
    try:
        valid_types = [dtype.value for dtype in DietaryType]
        if dietary_type.lower() not in valid_types and dietary_type.lower() != "all":
            return create_response(
                success=False,
                message=f"Invalid dietary_type. Must be one of: {', '.join(valid_types)}",
                status_code=400
            )
        
        recipes = matcher.db.filter_by_dietary_type(dietary_type.lower())
        
        return create_response(
            success=True,
            data={
                "recipes": [recipe.to_dict() for recipe in recipes],
                "total_recipes": len(recipes),
                "dietary_type": dietary_type.lower()
            }
        )
    
    except Exception as e:
        return create_response(
            success=False,
            message=f"Error fetching recipes: {str(e)}",
            status_code=500
        )


@app.route("/api/v1/recipes/by-time/<int:max_minutes>", methods=["GET"])
def get_recipes_by_time(max_minutes: int):
    """
    Get all recipes that can be made within specified time
    
    URL: /api/v1/recipes/by-time/30
    Returns: Recipes that take 30 minutes or less
    """
    try:
        if max_minutes <= 0:
            return create_response(
                success=False,
                message="Time must be greater than 0",
                status_code=400
            )
        
        if max_minutes > 480:  # 8 hours
            return create_response(
                success=False,
                message="Time must be 480 minutes or less",
                status_code=400
            )
        
        recipes = matcher.db.filter_by_time(max_minutes)
        recipes.sort(key=lambda r: r.total_time_minutes)
        
        return create_response(
            success=True,
            data={
                "recipes": [recipe.to_dict() for recipe in recipes],
                "total_recipes": len(recipes),
                "max_time_minutes": max_minutes
            }
        )
    
    except Exception as e:
        return create_response(
            success=False,
            message=f"Error fetching recipes: {str(e)}",
            status_code=500
        )


@app.route("/api/v1/recipes/all", methods=["GET"])
def get_all_recipes():
    """
    Get all available recipes in the database
    
    URL: /api/v1/recipes/all
    Returns: Complete list of recipes
    """
    try:
        recipes = matcher.db.get_all_recipes()
        
        return create_response(
            success=True,
            data={
                "recipes": [recipe.to_dict() for recipe in recipes],
                "total_recipes": len(recipes)
            },
            message=f"Retrieved {len(recipes)} recipes from database"
        )
    
    except Exception as e:
        return create_response(
            success=False,
            message=f"Error fetching recipes: {str(e)}",
            status_code=500
        )


# ==================== Error Handlers ====================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return create_response(
        success=False,
        message="Endpoint not found",
        status_code=404
    )


@app.errorhandler(405)
def method_not_allowed(error):
    """Handle 405 errors"""
    return create_response(
        success=False,
        message="Method not allowed",
        status_code=405
    )


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return create_response(
        success=False,
        message="Internal server error",
        status_code=500
    )


@app.before_request
def log_request():
    """Log incoming requests"""
    if app.config["DEBUG"]:
        print(f"[{datetime.utcnow()}] {request.method} {request.path}")


# ==================== Main ====================

if __name__ == "__main__":
    port = 5000
    debug = app.config["DEBUG"]
    print(f"\n{'='*60}")
    print(f"🍳 AI Cooking Assistant Backend")
    print(f"{'='*60}")
    print(f"Starting Flask server on http://localhost:{port}")
    print(f"Debug mode: {debug}")
    print(f"Environment: {get_config().__class__.__name__}")
    print(f"{'='*60}\n")
    
    app.run(host="0.0.0.0", port=port, debug=debug)
