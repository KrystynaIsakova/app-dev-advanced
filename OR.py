import requests#
from pprint import pprint
from dotenv import load_dotenv
from os import environ

ENV = load_dotenv()

API_KEY = environ.get("OPENROUTER_API_KEY")
headers = {"Authorization": f"Bearer {API_KEY}"}

# 1. Read limits and daily budget
key_response = requests.get("https://openrouter.ai/api/v1/key", headers=headers)
print("Budget & Limits:")
pprint(key_response.json())

# 2. Read available models
models_response = requests.get("https://openrouter.ai/api/v1/models", headers=headers)
pprint("Available Models:")
pprint(models_response.json())