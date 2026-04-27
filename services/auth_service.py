import httpx
import os
from dotenv import load_dotenv
from utils.token_store import token_store

load_dotenv()

BASE_URL = os.getenv("BASE_URL")

if not BASE_URL:
    raise ValueError("BASE_URL is missing in .env")


async def initiate_handshake():
    payload = {
        "platform_name": os.getenv("PLATFORM_NAME"),
        "platform_key": os.getenv("PLATFORM_KEY"),
        "platform_secret": os.getenv("PLATFORM_SECRET"),
        "callback_url": os.getenv("CALLBACK_URL")
    }

    async with httpx.AsyncClient(timeout=15) as client:
        try:
            response = await client.post(
                f"{BASE_URL}/initiate-handshake",
                json=payload
            )

            response.raise_for_status()

            data = response.json().get("data")

            if not data:
                raise ValueError("Invalid API response: missing 'data'")

            token_store.save_handshake(
                data["handshake_token"],
                data["expires_at"]
            )

            print("Handshake Token:", data["handshake_token"])
            print("Expires At:", data["expires_at"])

            return data["handshake_token"]

        except Exception as e:
            print("Handshake failed:", str(e))
            return None


async def complete_handshake():
    # 🔥 Force re-init if expired
    if token_store.is_expired():
        print("Token expired. Re-initiating handshake...")
        token = await initiate_handshake()

        if not token:
            raise Exception("Failed to re-initiate handshake")

    payload = {
        "handshake_token": token_store.get_handshake(),
        "platform_key": os.getenv("PLATFORM_KEY")
    }

    async with httpx.AsyncClient(timeout=15) as client:
        try:
            response = await client.post(
                f"{BASE_URL}/complete-handshake",
                json=payload
            )

            response.raise_for_status()

            data = response.json().get("data")

            if not data:
                raise ValueError("Invalid response from complete-handshake")

            token_store.save_access_tokens(data)

            print("Authentication Successful!")
            print("Access Token:", data["access_token"])

            return data

        except Exception as e:
            print("Handshake completion failed:", str(e))
            return None