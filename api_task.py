import requests

# 1. Fetch data from the live API
response = requests.get("https://official-joke-api.appspot.com/random_joke")

# 2. Parse the JSON response into a Python dictionary
joke_data = response.json()

# 3. Display clean, formatted output
print("SETUP:", joke_data["setup"])
print("PUNCHLINE:", joke_data["punchline"])