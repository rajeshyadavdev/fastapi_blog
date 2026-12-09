from pydantic import BaseModel, ConfigDict, Field


class BasePost(BaseModel):
    author: str = Field(min_length=1, max_length=50)
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1)


class PostCreate(BasePost):
    pass


class PostResponse(BasePost):
    model_config = ConfigDict(from_attributes=True)

    id: int
    date_posted: str
