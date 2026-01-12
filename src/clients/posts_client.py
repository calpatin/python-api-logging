import requests

from src.core.logger import get_logger


class PostsClient:
    """
    API client for the /posts endpoint.
    """

    def __init__(self, base_url: str, timeout: int = 10):
        """
        Initialize the PostsClient.

        :param base_url: Base URL of the API (e.g. https://jsonplaceholder.typicode.com)
        :param timeout: Request timeout in seconds
        """
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.endpoint = f"{self.base_url}/posts"
        self.logger = get_logger(self.__class__.__name__)

    def get_all_posts(self):
        """
        Send a GET request to /posts and return the response.
        """
        url = self.endpoint
        self.logger.debug(f"GET {url}")

        response = requests.get(url, timeout=self.timeout)

        self.logger.debug(f"Status code: {response.status_code}")
        return response

    def get_posts_by_user(self, user_id: int):
        """
        Send a GET request to /posts filtered by user_id.

        :param user_id: User ID used to filter posts
        """
        url = self.endpoint
        params = {"userId": user_id}

        self.logger.debug(f"GET {url} params={params}")

        response = requests.get(
            url,
            params=params,
            timeout=self.timeout,
        )

        self.logger.debug(
            f"Status code for user_id={user_id}: {response.status_code}"
        )
        return response
