from typing import Any

import httpx

from .client import APIClient


class PostsClient:
    def __init__(self, client: APIClient):
        self._client = client

    def list(self) -> httpx.Response:
        return self._client.request("GET", "/posts")

    def get(self, post_id: int) -> httpx.Response:
        return self._client.request("GET", f"/posts/{post_id}")

    def create(self, data: dict[str, Any]) -> httpx.Response:
        return self._client.request("POST", "/posts", json=data)

    def replace(self, post_id: int, data: dict[str, Any]) -> httpx.Response:
        return self._client.request("PUT", f"/posts/{post_id}", json=data)

    def update(self, post_id: int, data: dict[str, Any]) -> httpx.Response:
        return self._client.request("PATCH", f"/posts/{post_id}", json=data)

    def delete(self, post_id: int) -> httpx.Response:
        return self._client.request("DELETE", f"/posts/{post_id}")
