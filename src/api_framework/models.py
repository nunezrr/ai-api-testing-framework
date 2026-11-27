from pydantic import BaseModel, ConfigDict


class Post(BaseModel):
    """Minimal profile based on the documented example response."""

    model_config = ConfigDict(strict=True, extra="ignore", hide_input_in_errors=True)

    userId: int
    id: int
    title: str
    body: str
