class AuthAPI:
    def __init__(self, client):
        self.client = client

    def create_token(self, username, password):
        return self.client.request(
            "POST",
            "/auth",
            json={"username": username, "password": password},
        )
