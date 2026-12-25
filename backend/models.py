"""Pydantic models: nothing is stored unless it passes these."""
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

Category = Literal["Electrical", "Mechanical", "Sensor", "Unknown"]
Priority = Literal["Low", "Medium", "High"]
MAX_COMPLAINT = 2000


class ComplaintIn(BaseModel):
    model_config = ConfigDict(strict=True, str_strip_whitespace=True)
    complaint: str = Field(min_length=5, max_length=MAX_COMPLAINT)

    @field_validator("complaint")
    @classmethod
    def has_letters(cls, value):
        if not any(c.isalpha() for c in value):
            raise ValueError("Complaint must contain words.")
        return value


class Classification(BaseModel):
    """Also sent to Gemini as the response schema."""
    model_config = ConfigDict(strict=True, str_strip_whitespace=True)
    category: Category
    priority: Priority
    explanation: str = Field(min_length=1, max_length=1000)
