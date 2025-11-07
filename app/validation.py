from typing import Annotated

from fastapi import UploadFile, File, Form
from pydantic import BaseModel, Field


class NoteAdd(BaseModel):
    title: str = Field(title="Note title", min_length=2)
    content: Annotated[str, Field(min_length=2)]
    style: str | None
    category_id: int
    image: Annotated[UploadFile | None, File()]
    delete_image: Annotated[bool | None, Form()] = None

class NoteDelete(BaseModel):
    id: int = Field(title="Query string", gt=0, le=100)
    model_config = {
        "extra": "forbid",
        "json_schema_extra": {
            "examples": [
                {
                    "id": 1
                }
            ]
        }
    }