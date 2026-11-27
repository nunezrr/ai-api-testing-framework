import pytest

from api_framework.client import APIClient
from api_framework.config import Settings
from api_framework.posts import PostsClient


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption("--run-integration", action="store_true", help="Run network integration tests")


def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    if not config.getoption("--run-integration"):
        skip = pytest.mark.skip(reason="integration requires --run-integration")
        for item in items:
            if "integration" in item.keywords:
                item.add_marker(skip)


@pytest.fixture
def posts_client() -> PostsClient:
    with APIClient(Settings.from_env()) as client:
        yield PostsClient(client)
