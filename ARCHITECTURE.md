"""
Project Architecture & Structure
Complete overview of the AI Cooking Assistant backend
"""

# ============================================================================
# PROJECT STRUCTURE & FILE DESCRIPTIONS
# ============================================================================

PROJECT DIRECTORY:
c:\Users\Namratha\OneDrive\Desktop\ai project\cooking_assistant_backend\

FILES OVERVIEW:
├── app.py ........................... Main Flask application & API endpoints
├── models.py ........................ Data models (Recipe, Ingredient, etc.)
├── recipe_database.py ............... Recipe storage & database
├── recipe_matcher.py ................ Recipe matching engine & logic
├── config.py ........................ Configuration & settings
├── requirements.txt ................. Python dependencies
├── test_api.py ...................... API testing utility
├── .env.example ..................... Environment variables template
├── README.md ........................ Main documentation
├── QUICK_REFERENCE.md ............... Quick start guide
├── ADVANCED_GUIDE.md ................ Advanced features & customization
└── ARCHITECTURE.md .................. This file


# ============================================================================
# DETAILED COMPONENT DESCRIPTIONS
# ============================================================================

## 1. app.py (Main Flask Application)
├── Purpose: Main entry point, Flask setup, API endpoints
├── Key Components:
│   ├── Flask application initialization
│   ├── CORS configuration
│   ├── Recipe matcher instantiation
│   ├── Request/response helpers
│   └── API endpoints (8 main endpoints)
├── API Endpoints:
│   ├── GET  /api/v1/health ..................... Health check
│   ├── POST /api/v1/recipes/search ............ Search by ingredients
│   ├── POST /api/v1/recipes/quick ............ Quick recipes (≤X mins)
│   ├── GET  /api/v1/recipes/{id} ............ Get recipe details
│   ├── POST /api/v1/recipes/{id}/missing-ingredients
│   ├── GET  /api/v1/recipes/by-dietary-type/{type}
│   ├── GET  /api/v1/recipes/by-time/{minutes}
│   └── GET  /api/v1/recipes/all ............ Get all recipes
├── Size: ~500 lines
├── Dependencies: Flask, Flask-CORS
└── Main Functions:
    ├── create_response() - Standardized API responses
    ├── validate_ingredients() - Input validation
    └── Route handlers for each endpoint


## 2. models.py (Data Models)
├── Purpose: Define data structures & classes
├── Classes:
│   ├── DietaryType (Enum)
│   │   ├── VEG = "vegetarian"
│   │   ├── NON_VEG = "non-vegetarian"
│   │   ├── VEGAN = "vegan"
│   │   └── ALL = "all"
│   ├── Ingredient
│   │   ├── name: str
│   │   ├── quantity: float
│   │   └── unit: str
│   ├── RecipeStep
│   │   ├── step_number: int
│   │   ├── instruction: str
│   │   └── duration_minutes: int
│   ├── NutritionInfo
│   │   ├── calories: float
│   │   ├── protein: float
│   │   ├── carbs: float
│   │   ├── fat: float
│   │   └── fiber: float
│   ├── Recipe (Main model)
│   │   ├── id, name, description
│   │   ├── ingredients: List[Ingredient]
│   │   ├── steps: List[RecipeStep]
│   │   ├── total_time_minutes: int
│   │   ├── servings: int
│   │   ├── dietary_type: DietaryType
│   │   ├── cuisine: str
│   │   ├── difficulty: str
│   │   ├── nutrition_per_serving: NutritionInfo
│   │   ├── tags: List[str]
│   │   ├── required_ingredients_count: int
│   │   └── matching_percentage: float
│   ├── RecipeRequest
│   │   ├── ingredients: List[str]
│   │   ├── max_time_minutes: Optional[int]
│   │   ├── dietary_type: str
│   │   ├── min_matching_percentage: float
│   │   └── exclude_ingredients: List[str]
│   └── RecipeResponse
│       ├── recipes: List[Recipe]
│       ├── total_recipes: int
│       ├── query_ingredients: List[str]
│       └── search_criteria: Dict
├── Size: ~250 lines
├── Dependencies: dataclasses, enum
└── Key Methods:
    └── to_dict() - Convert models to JSON-serializable format


## 3. recipe_database.py (Recipe Storage)
├── Purpose: Store & manage recipe collection
├── Class: RecipeDatabase
├── Key Features:
│   ├── In-memory recipe storage (Python dict)
│   ├── 10 pre-loaded sample recipes
│   └── Methods for recipe retrieval
├── Sample Recipes:
│   ├── recipe_001: Spaghetti Aglio e Olio (veg, 28 mins)
│   ├── recipe_002: Vegetable Stir Fry (veg, 25 mins)
│   ├── recipe_003: Omelette with Cheese (non-veg, 10 mins)
│   ├── recipe_004: Tomato Soup (veg, 27 mins)
│   ├── recipe_005: Grilled Chicken Breast (non-veg, 25 mins)
│   ├── recipe_006: Fish Tacos (non-veg, 20 mins)
│   ├── recipe_007: Chicken Biryani (non-veg, 95 mins)
│   ├── recipe_008: Vegetable Curry (veg, 33 mins)
│   ├── recipe_009: Caesar Salad (veg, 12 mins)
│   └── recipe_010: Chocolate Chip Cookies (veg, 30 mins)
├── Size: ~400 lines
├── Main Methods:
│   ├── _initialize_recipes() - Load sample data
│   ├── get_all_recipes() - Get all recipes
│   ├── get_recipe_by_id(recipe_id) - Get single recipe
│   ├── filter_by_dietary_type(type) - Filter by diet
│   ├── filter_by_time(max_minutes) - Filter by time
│   └── get_quick_recipes(max_minutes) - Quick search
└── Future Enhancement: Add database integration (SQLite/PostgreSQL)


## 4. recipe_matcher.py (Matching Engine)
├── Purpose: Core algorithm for recipe matching
├── Class: RecipeMatcher
├── Key Features:
│   ├── Ingredient matching with substitutions
│   ├── Match percentage calculation
│   ├── Recipe filtering & ranking
│   ├── Nutrition summary generation
│   └── Missing ingredient detection
├── Important Attributes:
│   └── common_substitutions: Dict of ingredient alternatives
├── Size: ~300 lines
├── Main Methods:
│   ├── normalize_ingredient(ingredient) - Normalize names
│   ├── is_ingredient_available(required, available) - Check match
│   ├── calculate_match_percentage(recipe, available) - % calculation
│   ├── find_recipes(...) - Main search algorithm
│   ├── get_quick_recipes(...) - Quick recipe search
│   ├── get_recipe_details(recipe_id) - Get recipe
│   ├── get_missing_ingredients(recipe, available) - Missing items
│   └── get_nutrition_summary(recipes) - Nutrition aggregation
├── Ingredient Substitutions (10 types):
│   ├── butter ← → ghee, oil
│   ├── milk ← → cream, yogurt
│   ├── tomato ← → tomato sauce, tomato paste
│   ├── garlic ← → garlic powder, garlic paste
│   ├── ginger ← → ginger powder, ginger-garlic paste
│   ├── olive oil ← → oil, vegetable oil, canola oil
│   ├── cheddar ← → cheese, mozzarella
│   ├── chicken ← → turkey, tofu
│   ├── fish ← → salmon, cod, tilapia
│   └── salt ← → sea salt, kosher salt
└── Sorting Logic:
    1. By match percentage (descending)
    2. By cooking time (ascending)


## 5. config.py (Configuration)
├── Purpose: Centralized configuration management
├── Classes:
│   ├── Config (Base)
│   │   ├── DEBUG = False
│   │   ├── API_VERSION = "v1"
│   │   ├── MIN_MATCHING_PERCENTAGE = 50.0
│   │   ├── MAX_RECIPES_RETURN = 50
│   │   ├── QUICK_RECIPE_MAX_MINUTES = 10
│   │   ├── CORS_ORIGINS = ["*"]
│   │   └── RECIPES_PER_PAGE = 10
│   ├── DevelopmentConfig
│   │   └── DEBUG = True
│   ├── ProductionConfig
│   │   ├── DEBUG = False
│   │   └── CORS from env vars
│   └── TestingConfig
│       └── TESTING = True
├── Size: ~50 lines
├── Environment Selection:
│   └── FLASK_ENV = development/production/testing
└── Key Function:
    └── get_config() - Return config based on environment


## 6. test_api.py (API Testing Utility)
├── Purpose: Client library & test suite for API
├── Class: CookingAssistantClient
├── Features:
│   ├── Easy API testing without curl
│   ├── 10 comprehensive test cases
│   ├── Pretty-printed JSON responses
│   └── Error handling
├── Test Cases:
│   ├── Test 1: Health check
│   ├── Test 2: Search veg recipes
│   ├── Test 3: Quick recipes (15 mins)
│   ├── Test 4: Recipe details
│   ├── Test 5: Missing ingredients
│   ├── Test 6: All vegetarian recipes
│   ├── Test 7: Recipes under 20 minutes
│   ├── Test 8: Non-veg recipes under 30 minutes
│   ├── Test 9: High match recipes (80%+)
│   └── Test 10: Total recipes count
├── Size: ~200 lines
├── Usage:
│   └── python test_api.py
└── Helper Class Methods:
    ├── _make_request() - HTTP request wrapper
    ├── health_check() - Test health endpoint
    ├── search_recipes() - Test search
    ├── get_quick_recipes() - Test quick recipes
    ├── get_recipe() - Test recipe details
    ├── get_missing_ingredients() - Test missing items
    ├── get_recipes_by_type() - Test dietary filter
    ├── get_recipes_by_time() - Test time filter
    └── get_all_recipes() - Test get all


## 7. requirements.txt (Dependencies)
├── Purpose: Python package dependencies
├── Packages:
│   ├── Flask==2.3.0 ..................... Web framework
│   ├── Flask-CORS==4.0.0 ............... Cross-origin support
│   ├── python-dotenv==1.0.0 ........... Environment variables
│   └── requests==2.31.0 ............... HTTP client (for tests)
├── Size: 4 lines
└── Installation: pip install -r requirements.txt


## 8. .env.example (Environment Template)
├── Purpose: Template for environment variables
├── Variables:
│   ├── FLASK_ENV=development
│   ├── FLASK_DEBUG=True
│   ├── CORS_ORIGINS=localhost:3000,localhost:5000
│   ├── API_VERSION=v1
│   ├── MIN_MATCHING_PERCENTAGE=50.0
│   ├── MAX_RECIPES_RETURN=50
│   └── QUICK_RECIPE_MAX_MINUTES=10
├── Usage: Copy to .env and customize
└── Note: .env should NOT be committed to version control


## 9. README.md (Main Documentation)
├── Purpose: Complete API documentation
├── Sections:
│   ├── Features overview
│   ├── Installation instructions
│   ├── API endpoint documentation (8 endpoints)
│   ├── Usage examples with curl
│   ├── Data models reference
│   ├── Dietary types & difficulty levels
│   ├── Error handling guide
│   ├── Configuration options
│   ├── Adding new recipes
│   ├── Ingredient substitutions
│   ├── Performance tips
│   └── Future enhancements
├── Size: ~500 lines
└── Format: Markdown with code examples


## 10. QUICK_REFERENCE.md (Quick Start)
├── Purpose: Fast getting-started guide
├── Content:
│   ├── Installation (3 steps)
│   ├── Most common use cases (4 scenarios)
│   ├── Testing with curl (5 examples)
│   ├── Response format
│   ├── Key features checklist
│   ├── Database schema (10 recipes)
│   ├── Frontend integration example (JavaScript)
│   ├── Configuration quick setup
│   ├── Adding recipes
│   └── Troubleshooting table
├── Size: ~200 lines
└── Best For: Quick lookup & onboarding


## 11. ADVANCED_GUIDE.md (Advanced Features)
├── Purpose: Advanced topics & customization
├── Topics:
│   ├── 1. Ingredient substitution system
│   ├── 2. Match percentage calculation
│   ├── 3. Nutritional filtering
│   ├── 4. Recipe ranking algorithm
│   ├── 5. Error handling details
│   ├── 6. CORS configuration
│   ├── 7. Extending the database
│   ├── 8. Custom filtering
│   ├── 9. Batch search
│   ├── 10. Caching recommendations
│   ├── 11. Logging and debugging
│   ├── 12. Performance optimization
│   ├── 13. API rate limiting
│   ├── 14. Authentication
│   ├── 15. Webhook notifications
│   ├── 16. Export/import recipes
│   ├── 17. Testing framework
│   ├── 18. Deployment options
│   ├── 19. Monitoring
│   └── 20. Backup and recovery
├── Size: ~400 lines
└── Best For: Developers implementing advanced features


# ============================================================================
# DATA FLOW ARCHITECTURE
# ============================================================================

USER REQUEST FLOW:

1. User sends HTTP request
   ↓
2. Flask app receives in app.py
   ↓
3. Request validation (validate_ingredients, etc.)
   ↓
4. Call RecipeMatcher methods
   ↓
5. RecipeMatcher loads recipes from RecipeDatabase
   ↓
6. Apply matching logic:
   - Normalize ingredients
   - Check availability (with substitutions)
   - Calculate match percentage
   - Filter by time/dietary type
   - Rank results
   ↓
7. Format response with models (to_dict())
   ↓
8. Return JSON response with metadata
   ↓
9. User receives result


# ============================================================================
# KEY ALGORITHMS
# ============================================================================

INGREDIENT MATCHING ALGORITHM:
─────────────────────────────

Input: required_ingredient, available_ingredients_list

Process:
1. Normalize required ingredient (lowercase, trim)
2. Normalize all available ingredients
3. Check for exact match → Return TRUE
4. Check if required has substitutes → Check if any present → Return TRUE
5. Check reverse substitution → Return TRUE
6. No match found → Return FALSE


RECIPE RANKING ALGORITHM:
────────────────────────

Input: list of matching recipes

Process:
1. Sort by: (-match_percentage, total_time_minutes)
   - Primary: Highest match % first (descending)
   - Secondary: Shortest cooking time first (ascending)

Result: Most feasible recipes appear first


MATCH PERCENTAGE CALCULATION:
─────────────────────────────

Formula: (Available Ingredients / Total Recipe Ingredients) × 100

Example:
- Recipe: ["tomato", "onion", "garlic", "pasta", "olive oil"]
- Available: ["tomato", "garlic", "pasta"]
- Match: (3/5) × 100 = 60%


# ============================================================================
# SCALABILITY CONSIDERATIONS
# ============================================================================

CURRENT ARCHITECTURE:
├── In-memory storage (Python dict)
├── Single-threaded Flask
├── No database
├── No caching
└── Suitable for: Development, demos, small-scale apps


FUTURE SCALABILITY:
├── Database Integration
│   ├── SQLite (development)
│   ├── PostgreSQL (production)
│   └── Indexed queries for performance
├── Caching Layer
│   ├── Redis for recipe cache
│   └── Frontend local storage
├── Load Balancing
│   ├── Multiple Flask instances
│   ├── Nginx reverse proxy
│   └── Database connection pooling
├── Search Optimization
│   ├── Elasticsearch for full-text search
│   └── Vector embeddings for semantic search
├── API Improvements
│   ├── GraphQL support
│   ├── WebSocket for real-time updates
│   └── Pagination for large result sets
└── Microservices
    ├── Recipe service
    ├── User service
    ├── Nutrition service
    └── Recommendation service


# ============================================================================
# DEPLOYMENT ARCHITECTURE
# ============================================================================

DEVELOPMENT:
   User → Flask (Debug) → In-Memory DB

PRODUCTION:
   User → Nginx → Gunicorn (Multiple Workers) → Flask → PostgreSQL
            ↓                                           ↓
         Static Files                            Redis Cache


DOCKER DEPLOYMENT:
   Flask Container ← PostgreSQL Container
                   ← Redis Container
                   ← Nginx Container


# ============================================================================
# FILE DEPENDENCY GRAPH
# ============================================================================

app.py (Main)
├── Imports: models.py, config.py, recipe_matcher.py
├── Depends On: Flask, Flask-CORS
└── Exports: Flask app instance

recipe_matcher.py
├── Imports: models.py, recipe_database.py
├── Depends On: typing module
└── Exports: RecipeMatcher class

recipe_database.py
├── Imports: models.py
├── Depends On: Python standard library
└── Exports: RecipeDatabase class

models.py
├── Imports: dataclasses, enum
├── Depends On: Python standard library
└── Exports: All model classes

config.py
├── Imports: os, python-dotenv
├── Depends On: python-dotenv
└── Exports: Config classes

test_api.py
├── Imports: requests, json, typing
├── Depends On: requests library
└── Exports: CookingAssistantClient class


# ============================================================================
# STATISTICS
# ============================================================================

PROJECT STATISTICS:
├── Total Files: 11
├── Python Files: 8
├── Documentation: 4
├── Recipes Included: 10 (vegetarian + non-vegetarian)
├── API Endpoints: 8
├── Test Cases: 10
├── Lines of Code (excl. docs): ~1500
├── Lines of Documentation: ~1500
├── Data Models: 8
├── Dietary Types: 4
├── Ingredient Substitutions: 10 types (30+ total)
├── Response Format: JSON
└── Dependencies: 4 Python packages


# END OF ARCHITECTURE DOCUMENT
"""
