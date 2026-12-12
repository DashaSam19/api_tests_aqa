import uuid


def generate_user_data() -> dict:
    return {
        "email": f"test_{uuid.uuid4().hex}@example.com",
        "password": "Test12345",
        "name": "TestUser"
    }
