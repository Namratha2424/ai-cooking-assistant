# AI Cooking Assistant - Backend API

🍳 A smart Python backend for finding recipes based on available ingredients with advanced filtering and nutritional information.

## Features

✨ **Core Features:**
- 🔍 Ingredient-based recipe search
- ⏱️ "What can I cook in X minutes?" functionality
- 🌱 Vegetarian/Non-veg/Vegan filtering
- 📊 Calorie and nutritional information per serving
- 🥄 Step-by-step recipe instructions
- 🔄 Smart ingredient substitution support

## Project Structure

```
cooking_assistant_backend/
├── app.py                   # Main Flask application & API endpoints
├── models.py                # Data models (Recipe, Ingredient, etc.)
├── recipe_database.py       # Recipe storage and database
├── recipe_matcher.py        # Recipe matching engine
├── config.py                # Configuration settings
├── requirements.txt         # Python dependencies
├── .env                     # Environment variables (create this)
└── README.md               # This file
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Steps

1. **Clone or navigate to the project directory**
   ```bash
   cd cooking_assistant_backend
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   # On Windows
   python -m venv venv
   venv\Scripts\activate
   
   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create .env file** (optional)
   ```bash
   # Copy example below to .env file
   FLASK_ENV=development
   FLASK_DEBUG=True
   CORS_ORIGINS=localhost:3000,localhost:5000
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

The API will start at `http://localhost:5000`

## API Endpoints

### 1. Health Check
```http
GET /api/v1/health
```
**Response:**
```json
{
  "success": true,
  "data": {
    "status": "healthy",
    "service": "AI Cooking Assistant Backend",
    "version": "1.0.0"
  }
}
```

### 2. Search Recipes by Ingredients
```http
POST /api/v1/recipes/search
```

**Request Body:**
```json
{
  "ingredients": ["tomato", "onion", "garlic", "pasta"],
  "max_time_minutes": 30,
  "dietary_type": "veg",
  "min_matching_percentage": 50,
  "exclude_ingredients": []
}
```

**Parameters:**
- `ingredients` (required): Array of available ingredients
- `max_time_minutes` (optional): Maximum cooking time
- `dietary_type` (optional): "veg", "non-veg", "vegan", or "all" (default: "all")
- `min_matching_percentage` (optional): 0-100 (default: 50)
- `exclude_ingredients` (optional): Ingredients to exclude

**Response:**
```json
{
  "success": true,
  "data": {
    "recipes": [
      {
        "id": "recipe_001",
        "name": "Spaghetti Aglio e Olio",
        "description": "Classic Italian pasta with garlic and olive oil",
        "ingredients": [...],
        "steps": [...],
        "total_time_minutes": 28,
        "servings": 2,
        "dietary_type": "vegetarian",
        "cuisine": "Italian",
        "difficulty": "easy",
        "nutrition_per_serving": {
          "calories": 520,
          "protein": 18,
          "carbs": 72,
          "fat": 16,
          "fiber": 3
        },
        "matching_percentage": 85.5
      }
    ],
    "total_recipes": 3,
    "nutrition_summary": {
      "total_calories": 1560,
      "average_calories_per_recipe": 520
    }
  }
}
```

### 3. Get Quick Recipes (10 mins or less)
```http
POST /api/v1/recipes/quick
```

**Request Body:**
```json
{
  "ingredients": ["egg", "butter", "cheese"],
  "max_time_minutes": 10,
  "dietary_type": "all"
}
```

**Response:** Returns recipes that can be made in specified time

### 4. Get Recipe Details
```http
GET /api/v1/recipes/{recipe_id}
```

Example: `GET /api/v1/recipes/recipe_001`

**Response:**
```json
{
  "success": true,
  "data": {
    "id": "recipe_001",
    "name": "Spaghetti Aglio e Olio",
    "description": "...",
    "ingredients": [...],
    "steps": [...],
    "total_time_minutes": 28,
    "nutrition_per_serving": {...}
  }
}
```

### 5. Get Missing Ingredients
```http
POST /api/v1/recipes/{recipe_id}/missing-ingredients
```

Example: `POST /api/v1/recipes/recipe_001/missing-ingredients`

**Request Body:**
```json
{
  "ingredients": ["tomato", "pasta", "garlic"]
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "recipe_id": "recipe_001",
    "recipe_name": "Spaghetti Aglio e Olio",
    "missing_ingredients": ["olive oil", "parmesan", "red chili"],
    "missing_count": 3,
    "total_ingredients": 6
  }
}
```

### 6. Filter by Dietary Type
```http
GET /api/v1/recipes/by-dietary-type/{type}
```

Examples:
- `GET /api/v1/recipes/by-dietary-type/veg`
- `GET /api/v1/recipes/by-dietary-type/non-veg`
- `GET /api/v1/recipes/by-dietary-type/vegan`
- `GET /api/v1/recipes/by-dietary-type/all`

### 7. Filter by Cooking Time
```http
GET /api/v1/recipes/by-time/{minutes}
```

Example: `GET /api/v1/recipes/by-time/30`

Returns all recipes that take 30 minutes or less

### 8. Get All Recipes
```http
GET /api/v1/recipes/all
```

Returns complete list of all recipes in database

## Usage Examples

### Example 1: Find recipes with available ingredients
```bash
curl -X POST http://localhost:5000/api/v1/recipes/search \
  -H "Content-Type: application/json" \
  -d '{
    "ingredients": ["egg", "milk", "flour", "butter"],
    "dietary_type": "veg"
  }'
```

### Example 2: Find vegetarian recipes that can be made in 15 minutes
```bash
curl -X POST http://localhost:5000/api/v1/recipes/search \
  -H "Content-Type: application/json" \
  -d '{
    "ingredients": ["tomato", "onion", "oil"],
    "max_time_minutes": 15,
    "dietary_type": "veg"
  }'
```

### Example 3: Get all vegan recipes
```bash
curl -X GET http://localhost:5000/api/v1/recipes/by-dietary-type/vegan
```

### Example 4: Quick recipes under 10 minutes
```bash
curl -X POST http://localhost:5000/api/v1/recipes/quick \
  -H "Content-Type: application/json" \
  -d '{
    "ingredients": ["egg", "cheese", "bread"],
    "max_time_minutes": 10
  }'
```

## Data Models

### Recipe
```python
{
  "id": "recipe_001",
  "name": "Recipe Name",
  "description": "Recipe description",
  "ingredients": [
    {
      "name": "ingredient name",
      "quantity": 100,
      "unit": "grams"
    }
  ],
  "steps": [
    {
      "step_number": 1,
      "instruction": "Step instruction",
      "duration_minutes": 5
    }
  ],
  "total_time_minutes": 30,
  "servings": 2,
  "dietary_type": "vegetarian",
  "cuisine": "Italian",
  "difficulty": "easy",
  "nutrition_per_serving": {
    "calories": 520,
    "protein": 18,
    "carbs": 72,
    "fat": 16,
    "fiber": 3
  },
  "tags": ["quick", "vegetarian"],
  "matching_percentage": 85.5
}
```

## Dietary Types

- **veg (vegetarian)**: Contains no meat products
- **non-veg (non-vegetarian)**: Contains meat, fish, or poultry
- **vegan**: Contains no animal products
- **all**: Any dietary preference

## Difficulty Levels

- **easy**: Simple recipes for beginners
- **medium**: Intermediate recipes requiring some skills
- **hard**: Complex recipes for experienced cooks

## Error Handling

All errors return a standardized response format:

```json
{
  "success": false,
  "message": "Error description",
  "timestamp": "2024-01-15T10:30:00.000000",
  "data": null
}
```

**Status Codes:**
- `200 OK`: Successful request
- `400 Bad Request`: Invalid input parameters
- `404 Not Found`: Resource not found
- `405 Method Not Allowed`: Invalid HTTP method
- `500 Internal Server Error`: Server error

## Configuration

Configuration can be set in `config.py`:

```python
# Minimum ingredients match percentage (0-100)
MIN_MATCHING_PERCENTAGE = 50.0

# Maximum recipes to return per request
MAX_RECIPES_RETURN = 50

# Quick recipe max minutes (default)
QUICK_RECIPE_MAX_MINUTES = 10

# Pagination
RECIPES_PER_PAGE = 10
```

## Adding New Recipes

To add new recipes to the database, edit `recipe_database.py` and add a new `Recipe` object in the `_initialize_recipes()` method:

```python
Recipe(
    id="recipe_XXX",
    name="Recipe Name",
    description="Recipe description",
    ingredients=[
        Ingredient("ingredient1", 100, "grams"),
        Ingredient("ingredient2", 50, "ml"),
    ],
    steps=[
        RecipeStep(1, "First step", 5),
        RecipeStep(2, "Second step", 10),
    ],
    total_time_minutes=25,
    servings=2,
    dietary_type=DietaryType.VEG,
    cuisine="Cuisine Name",
    difficulty="easy",
    nutrition_per_serving=NutritionInfo(
        calories=500, protein=15, carbs=60, fat=15, fiber=5
    ),
    tags=["tag1", "tag2"]
)
```

## Ingredient Substitutions

The system supports common ingredient substitutions. For example:
- Butter → Ghee, Oil
- Milk → Cream, Yogurt
- Olive Oil → Oil, Vegetable Oil
- And many more!

Add more substitutions in `recipe_matcher.py` under `common_substitutions` dictionary.

## Performance Tips

1. **Filter by time first**: Using `max_time_minutes` reduces search space
2. **Increase min_matching_percentage**: Fewer results are more relevant
3. **Cache results**: Frontend should cache API responses
4. **Pagination**: Implement pagination for large result sets

## Future Enhancements

- [ ] Database integration (SQLite/PostgreSQL)
- [ ] User preferences and saved recipes
- [ ] Recipe ratings and reviews
- [ ] Advanced ingredient quantity matching
- [ ] Recipe scaling based on servings
- [ ] Grocery list generation
- [ ] Nutritional preferences (low-carb, high-protein, etc.)
- [ ] Cuisine preferences
- [ ] Cost estimation
- [ ] Machine learning for recipe recommendations

## Testing

To test API endpoints:

```bash
# Test health endpoint
curl http://localhost:5000/api/v1/health

# Test search with all ingredients matching
curl -X POST http://localhost:5000/api/v1/recipes/search \
  -H "Content-Type: application/json" \
  -d '{
    "ingredients": ["spaghetti", "garlic", "olive oil", "red chili", "salt", "parmesan"],
    "dietary_type": "veg"
  }'
```

## License

MIT License

## Support

For issues or questions, please refer to the documentation or create an issue in the repository.

---

**Made with ❤️ for cooking enthusiasts and AI lovers!** 🍳✨
