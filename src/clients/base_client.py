import requests

from src.core.logger import get_logger
from src.utils.decorators import measure_time


class BaseClient:
    RETRY_STATUS_CODES = {500, 502, 503, 504}
    MAX_RETRIES = 3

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

    @measure_time
    def get(self, endpoint: str, params: dict | None = None):
        url = f"{self.base_url}{endpoint}"

        for attempt in range(1, self.MAX_RETRIES + 1):
            self.logger.info(f"GET {endpoint} | params={params}")

            response = self.session.get(
                url,
                params=params,
                timeout=self.timeout,
            )

            if response.status_code not in self.RETRY_STATUS_CODES:
                return response

            # Retry case
            if attempt < self.MAX_RETRIES:
                self.logger.warning(
                    f"Încerc încercarea {attempt}/{self.MAX_RETRIES} "
                    f"(GET {endpoint})"
                )
            else:
                self.logger.error(
                    f"Toate încercările au eșuat după "
                    f"{self.MAX_RETRIES} retry-uri. (GET {endpoint})"
                )
                return response
