from fastapi import FastAPI, Request, Header, BackgroundTasks, HTTPException
import hmac
import hashlib
import os
import logging
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

if not os.getenv("WEBHOOK_SECRET"):
    raise ValueError("WEBHOOK_SECRET is missing from .env")

# Get secret key from .env
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET")

# Create FastAPI application
app = FastAPI()

# Configure logging
logging.basicConfig(level=logging.INFO)


# Function to process webhook in background
def process_event(event):
    logging.info("Processing customer event: %s", event)


# Webhook endpoint
@app.post("/webhooks/customer-events")
async def customer_webhook(
    request: Request,
    background_tasks: BackgroundTasks,
    x_signature: str = Header(None)
):
    # Read raw request body
    body = await request.body()

    # Check whether signature exists
    if not x_signature:
        raise HTTPException(status_code=401, detail="Missing signature")

    # Generate expected signature
    expected_signature = hmac.new(
        WEBHOOK_SECRET.encode(),
        body,
        hashlib.sha256
    ).hexdigest()

    # Compare signatures securely
    if not hmac.compare_digest(expected_signature, x_signature):
        raise HTTPException(status_code=401, detail="Invalid signature")

    # Process event in background
    background_tasks.add_task(process_event, body.decode())

    return {"message": "Webhook received successfully"}