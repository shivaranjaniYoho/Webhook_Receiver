# Webhook Receiver

## Description
A beginner-friendly FastAPI project that receives customer webhook events and verifies their authenticity using HMAC-SHA256.

## Features
- POST endpoint `/webhooks/customer-events`
- Reads raw request body and X-Signature header
- Validates signatures using HMAC-SHA256
- Uses `hmac.compare_digest()` for secure signature comparison
- Returns 401 for invalid signatures
- Uses FastAPI BackgroundTasks to process valid events
- Tests valid and tampered webhook requests

## Technologies Used
- Python
- FastAPI
- Uvicorn
- HMAC-SHA256
- Python Requests
- Python Dotenv

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
WEBHOOK_SECRET=your_secret_key
```

## Run the Application

```bash
uvicorn main:app --reload
```

## Test the Webhook

Open another terminal and run:

```bash
python test_webhook.py
```

## Expected Results
- Valid signature: HTTP 200
- Tampered payload: HTTP 401

## Author
Python Practice Project