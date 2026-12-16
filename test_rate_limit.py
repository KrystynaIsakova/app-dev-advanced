import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_keys = os.environ["SERVICE_API_KEYS"].split(",")

for api_key in api_keys:

    print("\nTesting client")

    for i in range(5):

        response = requests.post(
            "http://localhost:8000/v2/answer",
            headers={"X-API-Key": api_key},
            json={"question": "What is AI?"},
            timeout=10
        )

        print(i + 1, response.status_code)