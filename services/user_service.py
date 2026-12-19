import requests

from config import BASE_URL
from utils.logger import logger


class UserService:
    def __init__(self):
        if not BASE_URL:
            logger.critical("BASE_URL is not configured")
            raise ValueError("BASE_URL is not configured")

        self.base_url = BASE_URL


    def _log_response(self, response, operation: str):
        if response.status_code >= 500:
            logger.error(
                f"{operation} returned status {response.status_code}"
            )
        elif response.status_code >= 400:
            logger.warning(
                f"{operation} returned status {response.status_code}"
            )

    def _post(self, endpoint: str, data: dict):
        try:
            return requests.post(
                url=f"{self.base_url}{endpoint}",
                json=data,
                timeout=10
            )
        except requests.exceptions.RequestException:
            logger.exception("HTTP request failed")
            raise

    def register(self, data: dict):
        response = self._post("/auth/register", data)

        self._log_response(response, "Registration")

        return response

    def login(self, data: dict):
        response = self._post("/auth/login", data)

        self._log_response(response, "Login")

        return response
