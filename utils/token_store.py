from datetime import datetime, timezone

class TokenStore:
    def __init__(self):
        self.handshake_token = None
        self.handshake_expiry = None
        self.access_token = None
        self.refresh_token = None

    def save_handshake(self, token, expiry):
        self.handshake_token = token
        self.handshake_expiry = expiry

    def get_handshake(self):
        return self.handshake_token

    def is_expired(self):
        if not self.handshake_expiry:
            return True

        # 🔥 Normalize expiry to timezone-aware UTC
        expiry = datetime.fromisoformat(self.handshake_expiry)

        if expiry.tzinfo is None:
            expiry = expiry.replace(tzinfo=timezone.utc)

        now = datetime.now(timezone.utc)

        return now > expiry

    def save_access_tokens(self, data):
        self.access_token = data["access_token"]
        self.refresh_token = data["refresh_token"]


token_store = TokenStore()
