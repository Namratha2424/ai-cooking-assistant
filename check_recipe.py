import requests

url = "http://localhost:5000/api/v1/recipes/search"

data = {
    "ingredients": ["tomato", "onion", "garlic"],
    "max_time_minutes": 30,
    "dietary_type": "veg"
}

response = requests.post(url, json=data)

print(response.json())