"""
Advanced Usage Guide
Additional features and customization options
"""

# ============================================================================
# ADVANCED FEATURES GUIDE
# ============================================================================

## 1. INGREDIENT SUBSTITUTION SYSTEM

The system has built-in ingredient substitution support. If a recipe requires
"butter" but user has "oil", the system will still consider it a match.

### Current Substitutions:
- butter ← → ghee, oil
- milk ← → cream, yogurt
- tomato ← → tomato sauce, tomato paste
- garlic ← → garlic powder, garlic paste
- ginger ← → ginger powder, ginger-garlic paste
- olive oil ← → oil, vegetable oil, canola oil
- cheddar ← → cheese, mozzarella
- chicken ← → turkey, tofu
- fish ← → salmon, cod, tilapia
- salt ← → sea salt, kosher salt

### Adding Custom Substitutions:

Edit recipe_matcher.py:

```python
self.common_substitutions = {
    "butter": ["ghee", "oil", "coconut oil"],  # Add coconut oil
    "yogurt": ["sour cream", "Greek yogurt"],   # Add new entry
    # ... more
}
```


## 2. MATCH PERCENTAGE CALCULATION

Match percentage = (Matching Ingredients / Total Recipe Ingredients) × 100

Example:
- Recipe requires: tomato, onion, garlic, pasta, olive oil (5 ingredients)
- User has: tomato, garlic, pasta (3 match)
- Match percentage = (3/5) × 100 = 60%


## 3. NUTRITIONAL FILTERING

All recipes include per-serving nutrition info:
- Calories
- Protein (grams)
- Carbs (grams)
- Fat (grams)
- Fiber (grams)

Get average nutrition from search results:
```
POST /api/v1/recipes/search
Response includes: nutrition_summary with averages
```


## 4. RECIPE RANKING

Recipes are ranked by:
1. Match percentage (highest first)
2. Cooking time (shortest first)

This ensures most feasible recipes appear first.


## 5. ERROR HANDLING

API returns descriptive errors:

```json
{
  "success": false,
  "message": "At least one ingredient is required",
  "data": null,
  "timestamp": "2024-01-15T10:30:00"
}
```

Common errors:
- Empty ingredients list
- Invalid dietary type
- Invalid time value
- Malformed JSON


## 6. CORS CONFIGURATION

Enable/disable CORS for specific origins:

```python
# In config.py
CORS_ORIGINS = [
    "localhost:3000",
    "localhost:5000",
    "https://example.com",
    "https://app.example.com"
]
```


## 7. EXTENDING THE DATABASE

### Add More Recipes:

```python
# In recipe_database.py, _initialize_recipes() method

Recipe(
    id="recipe_011",
    name="Vegetable Biryani",
    description="Fragrant Indian rice with vegetables",
    ingredients=[
        Ingredient("basmati rice", 250, "grams"),
        Ingredient("carrots", 100, "grams"),
        Ingredient("peas", 100, "grams"),
        Ingredient("cauliflower", 150, "grams"),
        Ingredient("onion", 2, "pieces"),
        Ingredient("ghee", 80, "ml"),
        Ingredient("biryani masala", 15, "grams"),
        Ingredient("yogurt", 100, "ml"),
    ],
    steps=[
        RecipeStep(1, "Soak rice for 30 minutes", 30),
        RecipeStep(2, "Cut vegetables", 5),
        RecipeStep(3, "Fry onions until golden", 8),
        RecipeStep(4, "Parboil rice", 12),
        RecipeStep(5, "Layer rice and vegetables", 3),
        RecipeStep(6, "Cook dum pukht for 30 minutes", 30),
        RecipeStep(7, "Rest for 3 minutes", 3),
    ],
    total_time_minutes=91,
    servings=4,
    dietary_type=DietaryType.VEG,
    cuisine="Indian",
    difficulty="medium",
    nutrition_per_serving=NutritionInfo(
        calories=450, protein=12, carbs=65, fat=14, fiber=6
    ),
    tags=["indian", "rice", "vegetarian", "special-occasion"]
)
```


## 8. CUSTOM FILTERING

### Filter recipes by difficulty:

```python
# In recipe_matcher.py, add new method

def get_recipes_by_difficulty(self, difficulty: str) -> List[Recipe]:
    valid_difficulties = ["easy", "medium", "hard"]
    if difficulty not in valid_difficulties:
        return []
    
    return [
        recipe for recipe in self.db.get_all_recipes()
        if recipe.difficulty == difficulty
    ]
```

Then add API endpoint:
```python
# In app.py

@app.route("/api/v1/recipes/by-difficulty/<difficulty>", methods=["GET"])
def get_recipes_by_difficulty(difficulty: str):
    recipes = matcher.get_recipes_by_difficulty(difficulty)
    # ... return response
```


## 9. BATCH SEARCH

Search with multiple ingredient sets:

```python
# Frontend code
const searchMultiple = async (ingredientLists) => {
    const results = await Promise.all(
        ingredientLists.map(ingredients =>
            fetch('http://localhost:5000/api/v1/recipes/search', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ ingredients })
            }).then(r => r.json())
        )
    );
    return results;
};
```


## 10. CACHING RECOMMENDATIONS

### Frontend caching strategy:

```javascript
// Cache search results for 1 hour
const cacheResults = (key, results) => {
    localStorage.setItem(key, JSON.stringify({
        data: results,
        timestamp: Date.now()
    }));
};

const getCachedResults = (key) => {
    const cached = localStorage.getItem(key);
    if (!cached) return null;
    
    const { data, timestamp } = JSON.parse(cached);
    if (Date.now() - timestamp > 3600000) return null; // 1 hour
    
    return data;
};
```


## 11. LOGGING AND DEBUGGING

Enable debug logging:

```python
# In config.py
DEBUG = True

# Or with environment variable
FLASK_DEBUG=1 python app.py
```

### Custom logging:

```python
# In app.py

import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

@app.before_request
def log_request():
    logger.debug(f"Request: {request.method} {request.path}")
    logger.debug(f"Payload: {request.get_json()}")
```


## 12. PERFORMANCE OPTIMIZATION

### Query optimization:

```python
# Limit results with pagination
max_results = 10
recipes = matching_recipes[:max_results]
```

### Database indexing (for future SQL DB):

```sql
-- Indexes to add for PostgreSQL/MySQL
CREATE INDEX idx_dietary_type ON recipes(dietary_type);
CREATE INDEX idx_cooking_time ON recipes(total_time_minutes);
CREATE INDEX idx_difficulty ON recipes(difficulty);
CREATE INDEX idx_cuisine ON recipes(cuisine);
```


## 13. API RATE LIMITING

Add rate limiting for production:

```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

@app.route("/api/v1/recipes/search", methods=["POST"])
@limiter.limit("10 per minute")
def search_recipes():
    # ...
```


## 14. AUTHENTICATION (Future Enhancement)

```python
from functools import wraps
import jwt

def require_auth(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token:
            return create_response(
                success=False,
                message="Missing authorization token",
                status_code=401
            )
        # Verify JWT token
        return f(*args, **kwargs)
    return decorated

@app.route("/api/v1/recipes/favorites", methods=["GET"])
@require_auth
def get_favorites():
    # Return user's favorite recipes
    pass
```


## 15. WEBHOOK NOTIFICATIONS

```python
import requests

def notify_on_new_recipe(recipe):
    """Send webhook notification when new recipe is added"""
    webhook_url = os.getenv("WEBHOOK_URL")
    if webhook_url:
        requests.post(webhook_url, json=recipe.to_dict())

# In recipe_database.py, call:
# notify_on_new_recipe(new_recipe)
```


## 16. EXPORT/IMPORT RECIPES

```python
import json

def export_recipes_json():
    """Export all recipes to JSON file"""
    recipes = matcher.db.get_all_recipes()
    data = [r.to_dict() for r in recipes]
    
    with open('recipes_export.json', 'w') as f:
        json.dump(data, f, indent=2)

def import_recipes_json(filename):
    """Import recipes from JSON file"""
    with open(filename, 'r') as f:
        data = json.load(f)
    # Parse and add to database
```


## 17. TESTING FRAMEWORK

```python
import unittest

class RecipeMatcherTest(unittest.TestCase):
    def setUp(self):
        self.matcher = RecipeMatcher()
    
    def test_ingredient_matching(self):
        available = ["tomato", "onion"]
        result = self.matcher.is_ingredient_available("tomato", available)
        self.assertTrue(result)
    
    def test_match_percentage(self):
        recipe = self.matcher.get_recipe_details("recipe_001")
        percentage = self.matcher.calculate_match_percentage(
            recipe, ["spaghetti", "garlic"]
        )
        self.assertGreater(percentage, 0)

if __name__ == '__main__':
    unittest.main()
```


## 18. DEPLOYMENT OPTIONS

### Option 1: Gunicorn (Production Server)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Option 2: Docker
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

### Option 3: Docker Compose
```yaml
version: '3'
services:
  backend:
    build: .
    ports:
      - "5000:5000"
    environment:
      FLASK_ENV: production
```


## 19. MONITORING

Monitor key metrics:
- Request count per endpoint
- Average response time
- Error rate
- Active users
- Database query times

Use tools like Prometheus, Grafana, or New Relic.


## 20. BACKUP AND RECOVERY

```python
import shutil
from datetime import datetime

def backup_database():
    """Create backup of recipes"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_file = f"recipes_backup_{timestamp}.json"
    export_recipes_json()
    shutil.copy('recipes.json', backup_file)
    return backup_file
```

"""

# END OF ADVANCED GUIDE
