import requests

BASE_URL = " https://colleges-api.onrender.com/colleges?limit=10"
"https://colleges-api.onrender.com/colleges?search=engineering"
"https://colleges-api.onrender.com/colleges/andhra%20pradesh"

def get_all_colleges(limit=20, page=1):
    url = f"{BASE_URL}/colleges?limit={limit}&page={page}"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json().get("colleges", [])
    return []

def search_colleges(query):
    url = f"{BASE_URL}/colleges?search={query}"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json().get("colleges", [])
    return []

# Example usage:
colleges = get_all_colleges(limit=10)
for college in colleges:
    print(college["Name"], "-", college["City"], college["State"])