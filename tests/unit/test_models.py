import pytest
from pydantic import ValidationError

from api_framework.models import Post


def test_post_minimal_profile() -> None:
    post = Post.model_validate({"id": 1, "userId": 1, "title": "title", "body": "body", "other": 1})
    assert post.id == 1


@pytest.mark.parametrize(
    "data",
    [
        {"id": "1", "userId": 1, "title": "title", "body": "body"},
        {"id": 1, "userId": 1, "title": "title"},
    ],
)
def test_post_rejects_invalid_profile(data: dict) -> None:
    with pytest.raises(ValidationError):
        Post.model_validate(data)
