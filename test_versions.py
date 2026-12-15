import requests

payload = {
    "question": "a" * 700,
    "context": "This is a test context."
}


response_v1 = requests.post(
    "http://127.0.0.1:8000/v1/answer",
    json=payload,
)

response_v2 = requests.post(
    "http://127.0.0.1:8000/v2/answer",
    json=payload,
)

print("V1:", response_v1.status_code)
print("V2:", response_v2.status_code)