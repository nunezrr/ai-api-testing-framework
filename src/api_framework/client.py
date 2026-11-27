import logging
import time
from types import TracebackType

import httpx

from .config import Settings


logger = logging.getLogger(__name__)


class APIClient:
    def __init__(self, settings: Settings, *, transport: httpx.BaseTransport | None = None):
        self._client = httpx.Client(
            base_url=settings.base_url,
            timeout=settings.timeout,
            transport=transport,
            follow_redirects=False,
            trust_env=False,
            verify=True,
        )

    def request(self, method: str, path: str, **kwargs: object) -> httpx.Response:
        start = time.monotonic()
        request = self._client.build_request(method, path, **kwargs)
        url = request.url
        if url.scheme != "https" or url.host != "jsonplaceholder.typicode.com" or url.port not in (None, 443):
            raise ValueError("Request destination must be the authorized JSONPlaceholder HTTPS origin")
        try:
            response = self._client.send(request)
        except httpx.RequestError as exc:
            logger.warning("HTTP request failed: %s", type(exc).__name__)
            raise
        logger.info("HTTP response: status=%s duration_ms=%.1f", response.status_code, (time.monotonic() - start) * 1000)
        return response

    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> "APIClient":
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, tb: TracebackType | None
    ) -> None:
        self.close()
