import pytest

from api_framework.config import Settings


@pytest.mark.parametrize(
    "url",
    [
        "http://jsonplaceholder.typicode.com",
        "https://jsonplaceholder.typicode.com.evil.example",
        "https://jsonplaceholder.typicode.com:444",
        "https://user:password@jsonplaceholder.typicode.com",
        "https://jsonplaceholder.typicode.com/posts",
    ],
)
def test_disallowed_destinations(url: str) -> None:
    with pytest.raises(ValueError, match="authorized"):
        Settings(base_url=url)


@pytest.mark.parametrize("timeout", [0, -1, float("nan"), float("inf")])
def test_invalid_timeout(timeout: float) -> None:
    with pytest.raises(ValueError, match="timeout"):
        Settings(timeout=timeout)


def test_invalid_environment_timeout(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("API_TIMEOUT", "not-a-number")
    with pytest.raises(ValueError, match="API_TIMEOUT"):
        Settings.from_env()
