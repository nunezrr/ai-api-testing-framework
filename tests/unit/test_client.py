import logging

import httpx
import pytest

from api_framework.client import APIClient
from api_framework.config import Settings
from api_framework.posts import PostsClient


def test_client_preserves_negative_response() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.method == "GET"
        assert request.url.path == "/posts/123456"
        return httpx.Response(404, json={"error": "not found"})

    with APIClient(Settings(), transport=httpx.MockTransport(handler)) as client:
        response = PostsClient(client).get(123456)
    assert response.status_code == 404
    assert response.json() == {"error": "not found"}


def test_client_sends_synthetic_payload() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.method == "POST"
        assert request.url.path == "/posts"
        assert request.content == b'{"title":"test"}'
        return httpx.Response(201)

    with APIClient(Settings(), transport=httpx.MockTransport(handler)) as client:
        assert PostsClient(client).create({"title": "test"}).status_code == 201


def test_transport_errors_propagate_without_logging_sensitive_data(caplog: pytest.LogCaptureFixture) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError("fake-secret", request=request)

    caplog.set_level(logging.INFO, logger="api_framework.client")
    with APIClient(Settings(), transport=httpx.MockTransport(handler)) as client:
        with pytest.raises(httpx.ConnectError):
            client.request("GET", "/posts", headers={"Authorization": "Bearer fake-secret"})
    assert "ConnectError" in caplog.text
    assert "fake-secret" not in caplog.text


def test_redirect_is_not_followed() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(302, headers={"location": "https://example.com/"})

    with APIClient(Settings(), transport=httpx.MockTransport(handler)) as client:
        assert PostsClient(client).get(1).status_code == 302


def test_absolute_url_cannot_override_authorized_origin() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        pytest.fail("A request to an unauthorized origin was sent")

    with APIClient(Settings(), transport=httpx.MockTransport(handler)) as client:
        with pytest.raises(ValueError, match="authorized"):
            client.request("GET", "https://example.com/")
