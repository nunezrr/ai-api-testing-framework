import math
import os
from dataclasses import dataclass
from urllib.parse import urlsplit


@dataclass(frozen=True)
class Settings:
    base_url: str = "https://jsonplaceholder.typicode.com"
    timeout: float = 10.0

    def __post_init__(self) -> None:
        try:
            url = urlsplit(self.base_url)
            valid = (
                url.scheme == "https"
                and url.hostname == "jsonplaceholder.typicode.com"
                and url.port in (None, 443)
                and url.username is None
                and url.password is None
                and url.path in ("", "/")
                and not url.query
                and not url.fragment
            )
        except ValueError as exc:
            raise ValueError("Invalid API base URL") from exc
        if not valid:
            raise ValueError("API base URL must be the authorized JSONPlaceholder HTTPS origin")
        if not math.isfinite(self.timeout) or self.timeout <= 0:
            raise ValueError("API timeout must be a positive finite number")

    @classmethod
    def from_env(cls) -> "Settings":
        try:
            timeout = float(os.environ.get("API_TIMEOUT", "10"))
        except ValueError as exc:
            raise ValueError("API_TIMEOUT must be a number") from exc
        return cls(
            base_url=os.environ.get("API_BASE_URL", "https://jsonplaceholder.typicode.com"),
            timeout=timeout,
        )
