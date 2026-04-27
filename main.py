from fastapi import FastAPI
from services.auth_service import initiate_handshake, complete_handshake

app = FastAPI()


@app.get("/")
def root():
    return {"message": "API is running"}


# 🔐 Proper endpoint to start authentication
@app.get("/auth/start")
async def auth_start():
    try:
        token = await initiate_handshake()
        return {
            "status": "success",
            "handshake_token": token
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}


# 🔐 Complete handshake explicitly
@app.get("/auth/complete")
async def auth_complete():
    try:
        data = await complete_handshake()
        return {
            "status": "success",
            "data": data
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}


@app.get("/callback")
async def callback():
    return {"message": "Callback received"}