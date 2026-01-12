import requests

from src.core.logger import get_logger


class CommentsClient:
    """
    API client for the /comments endpoint.
    """

    def __init__(self, base_url: str, timeout: int = 10):
        """
        Initialize the CommentsClient.

        :param base_url: Base URL of the API (e.g. https://jsonplaceholder.typicode.com)
        :param timeout: Request timeout in seconds
        """
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.endpoint = f"{self.base_url}/comments"
        self.logger = get_logger(self.__class__.__name__)

    def get_comments_by_post(self, post_id: int):
        """
        Send a GET request to /comments filtered by post_id.

        :param post_id: Post ID used to retrieve related comments
        """
        url = self.endpoint
        params = {"postId": post_id}

        self.logger.debug(f"GET {url} params={params}")

        response = requests.get(
            url,
            params=params,
            timeout=self.timeout,
        )

        self.logger.debug(
            f"Status code for post_id={post_id}: {response.status_code}"
        )
        return response
