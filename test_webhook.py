import requests
import hmac
import hashlib

# Secret key (same as .env)
SECRET = "my_super_secret_key_123"

# Webhook URL
URL = "http://127.0.0.1:8000/webhooks/customer-events"

# Customer data
payload = b'{"customer_id": 101, "name": "Arun"}'


# Generate signature
signature = hmac.new(
    SECRET.encode(),
    payload,
    hashlib.sha256
).hexdigest()


# Send valid webhook
headers = {
    "X-Signature": signature,
    "Content-Type": "application/json"
}

print("Testing valid webhook...")

response = requests.post(
    URL,
    data=payload,
    headers=headers
)

print("Status:", response.status_code)
print("Response:", response.json())


# Modify payload without changing signature
tampered_payload = b'{"customer_id": 101, "name": "Priya"}'

print("\nTesting tampered webhook...")

response = requests.post(
    URL,
    data=tampered_payload,
    headers=headers
)

print("Status:", response.status_code)
print("Response:", response.json())