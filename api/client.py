import logging
import time

import requests

from config import API_TIMEOUT

logger = logging.getLogger(__name__)


class APIClient:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})

    def request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        timeout = kwargs.pop("timeout", API_TIMEOUT)
        started = time.perf_counter()

        try:
            response = self.session.request(
                method=method, url=url, timeout=timeout, **kwargs
            )
        except requests.RequestException:
            logger.exception("%s %s | request failed", method, url)
            raise

        elapsed = time.perf_counter() - started
        logger.info(
            "%s %s | status=%s | elapsed=%.3fs",
            method, url, response.status_code, elapsed
        )
        return response

    def close(self):
        self.session.close()
