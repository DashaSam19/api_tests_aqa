import pytest

from models.user_models import LoginResponse, ErrorResponse
from utils.data_generator import generate_user_data

def test_login_success(user_service, registered_user):
    login_data = {
        "email": registered_user["email"],
        "password": registered_user["password"]
    }

    response = user_service.login(login_data)

    assert response.status_code == 200


    validated_response = LoginResponse.model_validate(response.json())

    assert validated_response.success is True
    assert validated_response.user.email == registered_user["email"]
    assert validated_response.user.name == registered_user["name"]
    assert validated_response.accessToken
    assert validated_response.refreshToken

@pytest.mark.parametrize("invalid_field", ["email", "password"])
def test_login_invalid_credentials(user_service, registered_user, invalid_field):
    login_data = {
        "email": registered_user["email"],
        "password": registered_user["password"]
    }

    if invalid_field == "email":
        login_data["email"] = generate_user_data()["email"]
    else:
        login_data["password"] = "WrongPassword123"

    response = user_service.login(login_data)

    assert response.status_code == 401

    validated_response = ErrorResponse.model_validate(response.json())

    assert validated_response.success is False
    assert validated_response.message == "email or password are incorrect"
