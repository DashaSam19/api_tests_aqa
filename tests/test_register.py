import pytest
from models.user_models import RegisterResponse
from models.user_models import RegisterResponse, ErrorResponse


def test_register_success(user_service, user_data):
    response = user_service.register(user_data)

    assert response.status_code == 200

    validated_response = RegisterResponse.model_validate(response.json())

    assert validated_response.success is True
    assert validated_response.user.email == user_data["email"]
    assert validated_response.user.name == user_data["name"]
    assert validated_response.accessToken
    assert validated_response.refreshToken


def test_register_existing_user(user_service, registered_user):
    response = user_service.register(registered_user)

    assert response.status_code == 403

    validated_response = ErrorResponse.model_validate(response.json())

    assert validated_response.success is False
    assert validated_response.message == "User already exists"

@pytest.mark.parametrize("missing_field", ["email", "password", "name"])
def test_register_missing_field(user_service, user_data, missing_field):
    user_data.pop(missing_field)

    response = user_service.register(user_data)

    assert response.status_code == 403

    validated_response = ErrorResponse.model_validate(response.json())

    assert validated_response.success is False
    assert validated_response.message == "Email, password and name are required fields"
