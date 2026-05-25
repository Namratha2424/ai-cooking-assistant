"""
API EXAMPLES & CHEAT SHEET
Copy-paste ready examples for all API endpoints
"""

# ============================================================================
# BASE URL
# ============================================================================
BASE_URL: http://localhost:5000
API_VERSION: v1
FULL_URL: http://localhost:5000/api/v1

# Headers for all POST requests:
Headers: {
  "Content-Type": "application/json"
}

# ============================================================================
# EXAMPLE 1: HEALTH CHECK
# ============================================================================

🔍 Endpoint: GET /api/v1/health

CURL:
------
curl http://localhost:5000/api/v1/health

JavaScript (Fetch):
-------------------
fetch('http://localhost:5000/api/v1/health')
  .then(res => res.json())
  .then(data => console.log(data))

Python (Requests):
------------------
import requests
response = requests.get('http://localhost:5000/api/v1/health')
print(response.json())

Expected Response:
------------------
{
  "success": true,
  "data": {
    "status": "healthy",
    "service": "AI Cooking Assistant Backend",
    "version": "1.0.0"
  },
  "message": "Service is running",
  "timestamp": "2024-01-15T10:30:00.123456"
}


# ============================================================================
# EXAMPLE 2: SEARCH RECIPES BY INGREDIENTS
# ============================================================================

🔍 Endpoint: POST /api/v1/recipes/search

CURL:
------
curl -X POST http://localhost:5000/api/v1/recipes/search \
  -H "Content-Type: application/json" \
  -d '{
    "ingredients": ["tomato", "onion", "garlic", "pasta"],
    "dietary_type": "veg",
    "max_time_minutes": 30,
    "min_matching_percentage": 50
  }'

JavaScript (Fetch):
-------------------
const searchRecipes = async () => {
  const response = await fetch('http://localhost:5000/api/v1/recipes/search', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      ingredients: ['tomato', 'onion', 'garlic', 'pasta'],
      dietary_type: 'veg',
      max_time_minutes: 30,
      min_matching_percentage: 50
    })
  });
  return response.json();
};

searchRecipes().then(data => console.log(data));

Python (Requests):
------------------
import requests

payload = {
    "ingredients": ["tomato", "onion", "garlic", "pasta"],
    "dietary_type": "veg",
    "max_time_minutes": 30,
    "min_matching_percentage": 50
}

response = requests.post(
    'http://localhost:5000/api/v1/recipes/search',
    json=payload
)
print(response.json())

Expected Response (Truncated):
-----------------------------
{
  "success": true,
  "data": {
    "recipes": [
      {
        "id": "recipe_001",
        "name": "Spaghetti Aglio e Olio",
        "description": "Classic Italian pasta with garlic and olive oil",
        "total_time_minutes": 28,
        "servings": 2,
        "dietary_type": "vegetarian",
        "matching_percentage": 85.5,
        "nutrition_per_serving": {
          "calories": 520,
          "protein": 18,
          "carbs": 72,
          "fat": 16,
          "fiber": 3
        }
      }
    ],
    "total_recipes": 3,
    "nutrition_summary": {
      "total_calories": 1560,
      "average_calories_per_recipe": 520,
      "average_protein": 18,
      "average_carbs": 72,
      "average_fat": 16
    }
  },
  "message": "Found 3 recipes matching your ingredients"
}


# ============================================================================
# EXAMPLE 3: QUICK RECIPES (UNDER X MINUTES)
# ============================================================================

🔍 Endpoint: POST /api/v1/recipes/quick

CURL (Get recipes under 15 mins):
---------------------------------
curl -X POST http://localhost:5000/api/v1/recipes/quick \
  -H "Content-Type: application/json" \
  -d '{
    "ingredients": ["egg", "butter", "cheese"],
    "max_time_minutes": 15,
    "dietary_type": "all"
  }'

CURL (Get recipes under 30 mins - default):
--------------------------------------------
curl -X POST http://localhost:5000/api/v1/recipes/quick \
  -H "Content-Type: application/json" \
  -d '{
    "ingredients": ["tomato", "onion", "oil"]
  }'

JavaScript (Fetch):
-------------------
const getQuickRecipes = async (ingredients, maxTime = 10) => {
  const response = await fetch('http://localhost:5000/api/v1/recipes/quick', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      ingredients,
      max_time_minutes: maxTime,
      dietary_type: 'all'
    })
  });
  return response.json();
};

// Get recipes under 10 mins
getQuickRecipes(['egg', 'milk', 'butter']).then(console.log);

Python (Requests):
------------------
import requests

def get_quick_recipes(ingredients, max_time=10):
    response = requests.post(
        'http://localhost:5000/api/v1/recipes/quick',
        json={
            'ingredients': ingredients,
            'max_time_minutes': max_time,
            'dietary_type': 'all'
        }
    )
    return response.json()

result = get_quick_recipes(['egg', 'milk', 'butter'], max_time=15)
print(result)


# ============================================================================
# EXAMPLE 4: GET RECIPE DETAILS
# ============================================================================

🔍 Endpoint: GET /api/v1/recipes/{recipe_id}

CURL:
------
curl http://localhost:5000/api/v1/recipes/recipe_001

curl http://localhost:5000/api/v1/recipes/recipe_002

JavaScript (Fetch):
-------------------
const getRecipeDetails = async (recipeId) => {
  const response = await fetch(
    `http://localhost:5000/api/v1/recipes/${recipeId}`
  );
  return response.json();
};

getRecipeDetails('recipe_001').then(data => console.log(data));

Python (Requests):
------------------
import requests

def get_recipe_details(recipe_id):
    response = requests.get(
        f'http://localhost:5000/api/v1/recipes/{recipe_id}'
    )
    return response.json()

recipe = get_recipe_details('recipe_001')
print(recipe)

Response Example (recipe_001):
------------------------------
{
  "success": true,
  "data": {
    "id": "recipe_001",
    "name": "Spaghetti Aglio e Olio",
    "description": "Classic Italian pasta with garlic and olive oil",
    "ingredients": [
      {"name": "spaghetti", "quantity": 400, "unit": "grams"},
      {"name": "garlic", "quantity": 6, "unit": "cloves"},
      {"name": "olive oil", "quantity": 100, "unit": "ml"},
      {"name": "red chili", "quantity": 1, "unit": "piece"},
      {"name": "salt", "quantity": 5, "unit": "grams"},
      {"name": "parmesan", "quantity": 50, "unit": "grams"}
    ],
    "steps": [
      {
        "step_number": 1,
        "instruction": "Boil water with salt",
        "duration_minutes": 10
      },
      {
        "step_number": 2,
        "instruction": "Cook pasta until al dente",
        "duration_minutes": 10
      },
      // ... more steps
    ],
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
    "tags": ["quick", "vegetarian", "pasta"]
  }
}


# ============================================================================
# EXAMPLE 5: GET MISSING INGREDIENTS
# ============================================================================

🔍 Endpoint: POST /api/v1/recipes/{recipe_id}/missing-ingredients

CURL:
------
curl -X POST http://localhost:5000/api/v1/recipes/recipe_001/missing-ingredients \
  -H "Content-Type: application/json" \
  -d '{
    "ingredients": ["spaghetti", "garlic", "salt"]
  }'

JavaScript (Fetch):
-------------------
const getMissingIngredients = async (recipeId, availableIngredients) => {
  const response = await fetch(
    `http://localhost:5000/api/v1/recipes/${recipeId}/missing-ingredients`,
    {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        ingredients: availableIngredients
      })
    }
  );
  return response.json();
};

getMissingIngredients('recipe_001', ['spaghetti', 'garlic'])
  .then(console.log);

Python (Requests):
------------------
import requests

def get_missing_ingredients(recipe_id, available_ingredients):
    response = requests.post(
        f'http://localhost:5000/api/v1/recipes/{recipe_id}/missing-ingredients',
        json={'ingredients': available_ingredients}
    )
    return response.json()

missing = get_missing_ingredients('recipe_001', ['spaghetti', 'garlic', 'salt'])
print(missing)

Expected Response:
------------------
{
  "success": true,
  "data": {
    "recipe_id": "recipe_001",
    "recipe_name": "Spaghetti Aglio e Olio",
    "missing_ingredients": ["olive oil", "red chili", "parmesan"],
    "missing_count": 3,
    "total_ingredients": 6
  },
  "message": "Recipe requires 3 additional ingredients"
}


# ============================================================================
# EXAMPLE 6: FILTER BY DIETARY TYPE
# ============================================================================

🔍 Endpoint: GET /api/v1/recipes/by-dietary-type/{type}

CURL (Get all vegetarian recipes):
----------------------------------
curl http://localhost:5000/api/v1/recipes/by-dietary-type/veg

CURL (Get all non-vegetarian recipes):
--------------------------------------
curl http://localhost:5000/api/v1/recipes/by-dietary-type/non-veg

CURL (Get all vegan recipes):
-----------------------------
curl http://localhost:5000/api/v1/recipes/by-dietary-type/vegan

CURL (Get all recipes):
-----------------------
curl http://localhost:5000/api/v1/recipes/by-dietary-type/all

JavaScript (Fetch):
-------------------
const getRecipesByDietaryType = async (type) => {
  const response = await fetch(
    `http://localhost:5000/api/v1/recipes/by-dietary-type/${type}`
  );
  return response.json();
};

// Get veg recipes
getRecipesByDietaryType('veg').then(data => {
  console.log(`Found ${data.data.total_recipes} vegetarian recipes`);
});

Python (Requests):
------------------
import requests

def get_recipes_by_dietary_type(dietary_type):
    response = requests.get(
        f'http://localhost:5000/api/v1/recipes/by-dietary-type/{dietary_type}'
    )
    return response.json()

# Get non-veg recipes
result = get_recipes_by_dietary_type('non-veg')
print(f"Found {result['data']['total_recipes']} non-veg recipes")


# ============================================================================
# EXAMPLE 7: FILTER BY COOKING TIME
# ============================================================================

🔍 Endpoint: GET /api/v1/recipes/by-time/{minutes}

CURL (Recipes under 15 mins):
-----------------------------
curl http://localhost:5000/api/v1/recipes/by-time/15

CURL (Recipes under 30 mins):
-----------------------------
curl http://localhost:5000/api/v1/recipes/by-time/30

CURL (Recipes under 60 mins):
-----------------------------
curl http://localhost:5000/api/v1/recipes/by-time/60

JavaScript (Fetch):
-------------------
const getRecipesByTime = async (maxMinutes) => {
  const response = await fetch(
    `http://localhost:5000/api/v1/recipes/by-time/${maxMinutes}`
  );
  return response.json();
};

// Get recipes under 20 minutes
getRecipesByTime(20).then(data => {
  console.log(`Found ${data.data.total_recipes} recipes`);
  data.data.recipes.forEach(recipe => {
    console.log(`${recipe.name}: ${recipe.total_time_minutes} mins`);
  });
});

Python (Requests):
------------------
import requests

def get_recipes_by_time(max_minutes):
    response = requests.get(
        f'http://localhost:5000/api/v1/recipes/by-time/{max_minutes}'
    )
    return response.json()

# Get quick recipes (under 25 mins)
recipes = get_recipes_by_time(25)
for recipe in recipes['data']['recipes']:
    print(f"{recipe['name']}: {recipe['total_time_minutes']} minutes")


# ============================================================================
# EXAMPLE 8: GET ALL RECIPES
# ============================================================================

🔍 Endpoint: GET /api/v1/recipes/all

CURL:
------
curl http://localhost:5000/api/v1/recipes/all

JavaScript (Fetch):
-------------------
const getAllRecipes = async () => {
  const response = await fetch('http://localhost:5000/api/v1/recipes/all');
  return response.json();
};

getAllRecipes().then(data => {
  console.log(`Total recipes: ${data.data.total_recipes}`);
  data.data.recipes.forEach(recipe => {
    console.log(`- ${recipe.name} (${recipe.dietary_type})`);
  });
});

Python (Requests):
------------------
import requests

def get_all_recipes():
    response = requests.get('http://localhost:5000/api/v1/recipes/all')
    return response.json()

recipes = get_all_recipes()
print(f"Total recipes: {recipes['data']['total_recipes']}")


# ============================================================================
# ADVANCED EXAMPLES
# ============================================================================

EXAMPLE: Complex Search with Multiple Filters
----------------------------------------------

CURL:
curl -X POST http://localhost:5000/api/v1/recipes/search \
  -H "Content-Type: application/json" \
  -d '{
    "ingredients": ["chicken", "rice", "onion", "tomato"],
    "max_time_minutes": 45,
    "dietary_type": "non-veg",
    "min_matching_percentage": 60,
    "exclude_ingredients": ["dairy", "nuts"]
  }'

JavaScript:
-----------
const complexSearch = async () => {
  const response = await fetch('http://localhost:5000/api/v1/recipes/search', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      ingredients: ['chicken', 'rice', 'onion', 'tomato'],
      max_time_minutes: 45,
      dietary_type: 'non-veg',
      min_matching_percentage: 60,
      exclude_ingredients: ['dairy', 'nuts']
    })
  });
  const data = await response.json();
  
  if (data.success) {
    console.log(`Found ${data.data.total_recipes} recipes`);
    data.data.recipes.forEach(recipe => {
      console.log(`${recipe.name}: ${recipe.matching_percentage}% match`);
    });
  }
};

Python:
-------
import requests

def search_with_filters(ingredients, max_time=None, dietary_type='all',
                        min_match=50, exclude=None):
    payload = {
        'ingredients': ingredients,
        'dietary_type': dietary_type,
        'min_matching_percentage': min_match
    }
    if max_time:
        payload['max_time_minutes'] = max_time
    if exclude:
        payload['exclude_ingredients'] = exclude
    
    response = requests.post(
        'http://localhost:5000/api/v1/recipes/search',
        json=payload
    )
    return response.json()

results = search_with_filters(
    ingredients=['chicken', 'rice'],
    max_time=45,
    dietary_type='non-veg',
    min_match=60,
    exclude=['dairy']
)

for recipe in results['data']['recipes']:
    print(f"{recipe['name']}: {recipe['matching_percentage']}%")


EXAMPLE: Batch Recipe Lookup
-----------------------------

JavaScript:
-----------
const batchSearch = async (ingredientLists) => {
  const results = await Promise.all(
    ingredientLists.map(ingredients =>
      fetch('http://localhost:5000/api/v1/recipes/search', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          ingredients,
          min_matching_percentage: 50
        })
      }).then(r => r.json())
    )
  );
  return results;
};

// Search for multiple ingredient combinations
const searches = [
  ['tomato', 'onion'],
  ['egg', 'milk'],
  ['chicken', 'rice']
];

batchSearch(searches).then(results => {
  results.forEach((result, index) => {
    console.log(`Search ${index + 1}: ${result.data.total_recipes} recipes`);
  });
});

Python:
-------
import requests
from concurrent.futures import ThreadPoolExecutor

def batch_search(ingredient_lists):
    def search(ingredients):
        return requests.post(
            'http://localhost:5000/api/v1/recipes/search',
            json={'ingredients': ingredients}
        ).json()
    
    with ThreadPoolExecutor(max_workers=5) as executor:
        results = list(executor.map(search, ingredient_lists))
    return results

searches = [
    ['tomato', 'onion'],
    ['egg', 'milk'],
    ['chicken', 'rice']
]

results = batch_search(searches)
for i, result in enumerate(results):
    print(f"Search {i+1}: {result['data']['total_recipes']} recipes")


# ============================================================================
# ERROR HANDLING EXAMPLES
# ============================================================================

JavaScript Error Handling:
---------------------------

const searchRecipesWithErrorHandling = async (ingredients) => {
  try {
    if (!ingredients || ingredients.length === 0) {
      throw new Error('Please provide at least one ingredient');
    }
    
    const response = await fetch('http://localhost:5000/api/v1/recipes/search', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ ingredients })
    });
    
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    
    const data = await response.json();
    
    if (!data.success) {
      console.error('API Error:', data.message);
      return [];
    }
    
    return data.data.recipes;
  } catch (error) {
    console.error('Error:', error.message);
    return [];
  }
};


Python Error Handling:
----------------------

import requests
from requests.exceptions import RequestException, Timeout

def search_recipes_safe(ingredients, timeout=10):
    try:
        if not ingredients or len(ingredients) == 0:
            raise ValueError('At least one ingredient required')
        
        response = requests.post(
            'http://localhost:5000/api/v1/recipes/search',
            json={'ingredients': ingredients},
            timeout=timeout
        )
        response.raise_for_status()  # Raise for 4xx/5xx status
        
        data = response.json()
        if not data['success']:
            print(f"API Error: {data['message']}")
            return []
        
        return data['data']['recipes']
    
    except ValueError as e:
        print(f"Validation Error: {e}")
        return []
    except Timeout:
        print("Request timeout")
        return []
    except RequestException as e:
        print(f"Request Error: {e}")
        return []


# ============================================================================
# RESPONSE STATUS CODES
# ============================================================================

200 OK - Request successful
  └─ success: true
  └─ data: { ... }

400 Bad Request - Invalid input
  └─ success: false
  └─ message: "At least one ingredient is required"

404 Not Found - Resource not found
  └─ success: false
  └─ message: "Recipe with ID 'recipe_XXX' not found"

405 Method Not Allowed - Wrong HTTP method
  └─ success: false
  └─ message: "Method not allowed"

500 Internal Server Error - Server error
  └─ success: false
  └─ message: "Internal server error"


# ============================================================================
# QUICK COPY-PASTE SNIPPETS
# ============================================================================

Frontend Setup (JavaScript):
---------------------------

const API_URL = 'http://localhost:5000/api/v1';

const api = {
  search: (ingredients, options = {}) =>
    fetch(`${API_URL}/recipes/search`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ ingredients, ...options })
    }).then(r => r.json()),
  
  quick: (ingredients, maxTime = 10) =>
    fetch(`${API_URL}/recipes/quick`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        ingredients,
        max_time_minutes: maxTime
      })
    }).then(r => r.json()),
  
  getRecipe: (id) =>
    fetch(`${API_URL}/recipes/${id}`).then(r => r.json()),
  
  health: () =>
    fetch(`${API_URL}/health`).then(r => r.json())
};

// Usage:
api.search(['tomato', 'onion']).then(console.log);
api.quick(['egg', 'milk'], 15).then(console.log);


Backend Setup (Python):
-----------------------

import requests

API_URL = 'http://localhost:5000/api/v1'

class CookingAPI:
    @staticmethod
    def search(ingredients, **options):
        return requests.post(
            f'{API_URL}/recipes/search',
            json={'ingredients': ingredients, **options}
        ).json()
    
    @staticmethod
    def quick(ingredients, max_time=10):
        return requests.post(
            f'{API_URL}/recipes/quick',
            json={'ingredients': ingredients, 'max_time_minutes': max_time}
        ).json()
    
    @staticmethod
    def get_recipe(recipe_id):
        return requests.get(f'{API_URL}/recipes/{recipe_id}').json()
    
    @staticmethod
    def health():
        return requests.get(f'{API_URL}/health').json()

# Usage:
CookingAPI.search(['tomato', 'onion'])
CookingAPI.quick(['egg', 'milk'], max_time=15)


# END OF API EXAMPLES & CHEAT SHEET
"""
