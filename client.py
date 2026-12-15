import requests
import os
from dotenv import load_dotenv

load_dotenv()

question = input("Enter your question: ")
context = input("Enter your context: ")

payload = {
    "question": question,
}

if context:
    payload["context"] = context


response = requests.post("http://127.0.0.1:8000/v2/answer",
                         headers={
                             "X-API-KEY": os.getenv("SERVICE_API_KEY")
                         },
                         json=payload,
                         timeout=60)
if response.status_code == 200:
    data = response.json()
    if data['status'] == 'needs_context':
        print("Please provide additional context")
    else:
        print("AI:", data['answer'])
else:
    print("Error:", response.status_code)
    print(response.text)
