from typing import Annotated, Literal
from pydantic import BaseModel, Field, ConfigDict

Role = Literal['system', 'user', 'assistant']

NonNegativeInt = Annotated[int, Field(ge=0)]

class StrictBaseModel(BaseModel):
    model_config = ConfigDict(strict=True)

class Message(StrictBaseModel):
    role: Role
    content: str = Field(
        min_length=1,
    )


class ModelOptions(StrictBaseModel):
    temperature: float = Field(
        ge=0,
        le=2,
    )


class ChatRequest(StrictBaseModel):
    model: str = Field(
        min_length=1,
    )
    messages: list[Message] = Field(
        min_length=1,
    )
    options: ModelOptions
    stream: bool = Field(
        default=False,
    )


class ChatResponse(StrictBaseModel):
    model: str = Field(
        min_length=1,
    )
    message: Message
    done: bool
    done_reason: str
    total_duration: NonNegativeInt
    load_duration: NonNegativeInt
    prompt_eval_count: NonNegativeInt
    eval_count: NonNegativeInt
    eval_duration: NonNegativeInt
