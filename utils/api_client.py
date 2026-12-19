
import requests

from config.config import BASE_URL, TIMEOUT
from utils.logger import get_logger


logger = get_logger("APIClient")


class APIClient:

    def __init__(self, base_url=BASE_URL, timeout=TIMEOUT):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()

        logger.info("API Client initialized")

    def _request(self, method, endpoint, **kwargs):

        url = f"{self.base_url}/{endpoint.lstrip('/')}"

        kwargs.setdefault("timeout", self.timeout)

        logger.info("%s Request: %s", method, url)

        try:
            response = self.session.request(
                method=method,
                url=url,
                **kwargs
            )

            logger.info(
                "Response Status: %s | URL: %s | Time: %.2f seconds",
                response.status_code,
                url,
                response.elapsed.total_seconds()
            )

            return response

        except requests.exceptions.RequestException:
            logger.exception(
                "API request failed: %s %s",
                method,
                url
            )
            raise

    # GET Request
    def get(self, endpoint, **kwargs):
        return self._request("GET", endpoint, **kwargs)

    # POST Request
    def post(self, endpoint, **kwargs):
        return self._request("POST", endpoint, **kwargs)

    # PUT Request
    def put(self, endpoint, **kwargs):
        return self._request("PUT", endpoint, **kwargs)

    # DELETE Request
    def delete(self, endpoint, **kwargs):
        return self._request("DELETE", endpoint, **kwargs)

    # Close Session
    def close(self):
        self.session.close()
        logger.info("API Client session closed")
