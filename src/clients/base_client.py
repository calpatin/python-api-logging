
import requests
from src.core.logger import get_logger


class BaseClient:
    def __init__(self, base_url: str, timeout: int):
        self.base_url = base_url
        self.timeout = timeout
        self.logger = get_logger(self.__class__.__name__)

        self.session = requests.Session()
        self.session.headers.update(
            {
                "Content-Type": "application/json",
                "X-Framework": "catalin_mini_API_3",
            }
        )

    def get(self, endpoint: str, params: dict | None = None):
        url = f"{self.base_url}{endpoint}"
        self.logger.debug(f"GET {url} | params={params}")

        response = self.session.get(
            url,
            params=params,
            timeout=self.timeout,
        )

        return response
