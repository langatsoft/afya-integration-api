
# Afya FastAPI Integration

## Setup

pip install -r requirements.txt

## Run

uvicorn main:app --reload

## Test

Open http://127.0.0.1:8000/

## Flow

- Initiates handshake
- Stores token
- Completes handshake
- Handles expiry automatically
