import pytest

from models.user_models import RegisterResponse
from services.user_service import UserService
from utils.data_generator import generate_user_data


@pytest.fixture
def user_service():
    return UserService()


@pytest.fixture
def user_data():
    return generate_user_data()


@pytest.fixture
def registered_user(user_service, user_data):
    response = user_service.register(user_data)

    assert response.status_code == 200

    validated_response = RegisterResponse.model_validate(response.json())

    assert validated_response.success is True

    return user_data
