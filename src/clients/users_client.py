import requests

from src.core.logger import get_logger


class UsersClient:
    """
    API client for the /users endpoint.
    """

    def __init__(self, base_url: str, timeout: int = 10):
        """
        Initialize the UsersClient.

        :param base_url: Base URL of the API (e.g. https://jsonplaceholder.typicode.com)
        :param timeout: Request timeout in seconds
        """
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.endpoint = f"{self.base_url}/users"
        self.logger = get_logger(self.__class__.__name__)

    def get_all_users(self):
        """
        Send a GET request to /users and return the response.
        """
        url = self.endpoint
        self.logger.debug(f"GET {url}")

        response = requests.get(url, timeout=self.timeout)

        self.logger.debug(f"Status code: {response.status_code}")
        return response

    def get_user_by_id(self, user_id: int):
        """
        Send a GET request to /users/{id} and return the response.

        :param user_id: User ID to retrieve
        """
        url = f"{self.endpoint}/{user_id}"
        self.logger.debug(f"GET {url}")

        response = requests.get(url, timeout=self.timeout)

        self.logger.debug(
            f"Status code for user_id={user_id}: {response.status_code}"
        )
        return response
