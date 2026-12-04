from typing import Literal

from pydantic import BaseModel, Field


TargetAudience = Literal["boss", "colleague", "client", "team"]


class ConvertRequest(BaseModel):
    text: str = Field(min_length=1, strict=True)
    target_audience: TargetAudience


class ConvertResponse(BaseModel):
    converted_text: str
    target_audience: TargetAudience
    original_text: str
