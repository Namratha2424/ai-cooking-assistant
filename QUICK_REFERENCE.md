"""
Quick reference guide for API usage
"""

# QUICK START GUIDE

## 1. Install and Run

```bash
# Create virtual environment
python -m venv venv
venv\Scripts\activate  # On Windows

# Install dependencies
pip install -r requirements.txt

# Run the server
python app.py
```

The API will be available at: http://localhost:5000


## 2. Most Common Use Cases

### Use Case 1: User has ingredients, find recipes
```
POST /api/v1/recipes/search
{
  "ingredients": ["tomato", "onion", "pasta"]
}
```

### Use Case 2: Quick recipes for busy users
```
POST /api/v1/recipes/quick
{
  "ingredients": ["egg", "milk", "cheese"],
  "max_time_minutes": 15
}
```

### Use Case 3: Vegetarian/Non-veg filter
```
POST /api/v1/recipes/search
{
  "ingredients": ["vegetables"],
  "dietary_type": "veg"
}
```

### Use Case 4: Calorie info
Search any recipe and get nutrition_per_serving data


## 3. Testing with curl

```bash
# Test 1: Search recipes
curl -X POST http://localhost:5000/api/v1/recipes/search \
  -H "Content-Type: application/json" \
  -d '{"ingredients": ["tomato", "onion", "pasta"]}'

# Test 2: Get quick recipes under 10 mins
curl -X POST http://localhost:5000/api/v1/recipes/quick \
  -H "Content-Type: application/json" \
  -d '{"ingredients": ["egg", "butter"], "max_time_minutes": 10}'

# Test 3: Get all veg recipes
curl http://localhost:5000/api/v1/recipes/by-dietary-type/veg

# Test 4: Get one recipe details
curl http://localhost:5000/api/v1/recipes/recipe_001

# Test 5: Get recipes under 20 mins
curl http://localhost:5000/api/v1/recipes/by-time/20
```


## 4. Response Format

All responses follow this format:
```json
{
  "success": true/false,
  "data": { ... },
  "message": "description",
  "timestamp": "2024-01-15T10:30:00"
}
```


## 5. Key Features

✅ Ingredient-based search
✅ Time filtering (quick recipes)
✅ Dietary preferences (veg/non-veg/vegan)
✅ Calorie & nutrition info
✅ Recipe steps
✅ Ingredient substitution
✅ Missing ingredients checker
✅ Match percentage scoring


## 6. Database Schema (in-memory)

Currently uses in-memory database with 10 sample recipes:
- recipe_001: Spaghetti Aglio e Olio (veg, 28 mins)
- recipe_002: Vegetable Stir Fry (veg, 25 mins)
- recipe_003: Omelette with Cheese (non-veg, 10 mins)
- recipe_004: Tomato Soup (veg, 27 mins)
- recipe_005: Grilled Chicken Breast (non-veg, 25 mins)
- recipe_006: Fish Tacos (non-veg, 20 mins)
- recipe_007: Chicken Biryani (non-veg, 95 mins)
- recipe_008: Vegetable Curry (veg, 33 mins)
- recipe_009: Caesar Salad (veg, 12 mins)
- recipe_010: Chocolate Chip Cookies (veg, 30 mins)


## 7. Frontend Integration Example

```javascript
// Search recipes
const searchRecipes = async (ingredients) => {
  const response = await fetch('http://localhost:5000/api/v1/recipes/search', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      ingredients: ingredients,
      dietary_type: 'veg'
    })
  });
  return response.json();
};

// Get quick recipes
const getQuickRecipes = async (ingredients) => {
  const response = await fetch('http://localhost:5000/api/v1/recipes/quick', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      ingredients: ingredients,
      max_time_minutes: 10
    })
  });
  return response.json();
};
```


## 8. Configuration

Edit config.py to customize:
- MIN_MATCHING_PERCENTAGE: Minimum ingredient match (default: 50%)
- MAX_RECIPES_RETURN: Max results per request (default: 50)
- QUICK_RECIPE_MAX_MINUTES: Quick recipe threshold (default: 10)
- RECIPES_PER_PAGE: Pagination size (default: 10)


## 9. Adding More Recipes

Edit recipe_database.py and add Recipe objects:

```python
Recipe(
    id="recipe_XXX",
    name="Recipe Name",
    ingredients=[Ingredient("name", 100, "grams"), ...],
    steps=[RecipeStep(1, "instruction", 5), ...],
    total_time_minutes=25,
    dietary_type=DietaryType.VEG,
    nutrition_per_serving=NutritionInfo(...),
)
```


## 10. Troubleshooting

| Issue | Solution |
|-------|----------|
| Port 5000 in use | Change port in app.py: app.run(port=5001) |
| Import error | Run: pip install -r requirements.txt |
| CORS error | Check CORS_ORIGINS in config.py |
| Empty results | Lower min_matching_percentage or add ingredients |

"""

# END OF QUICK REFERENCE
