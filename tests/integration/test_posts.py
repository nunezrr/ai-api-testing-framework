import allure
import pytest
from pydantic import TypeAdapter

from api_framework.models import Post
from api_framework.posts import PostsClient
from tests.data.posts import POST


pytestmark = pytest.mark.integration


@allure.feature("Posts")
def test_get_existing_post(posts_client: PostsClient) -> None:
    response = posts_client.get(1)
    assert response.status_code == 200
    assert response.headers["content-type"].split(";")[0] == "application/json"
    post = Post.model_validate(response.json())
    assert post.id == 1


@allure.feature("Posts")
def test_list_posts(posts_client: PostsClient) -> None:
    response = posts_client.list()
    assert response.status_code == 200
    posts = TypeAdapter(list[Post]).validate_python(response.json())
    assert posts


@allure.feature("Posts")
def test_create_post_is_simulated(posts_client: PostsClient) -> None:
    response = posts_client.create(POST.copy())
    assert response.status_code == 201
    post = Post.model_validate(response.json())
    assert post.title == POST["title"]
    assert post.body == POST["body"]
    assert post.userId == POST["userId"]
