"""Gemini call plus validation of the reply."""
import re

from google import genai
from google.genai import types
from pydantic import ValidationError

from config import Config
from models import Classification
from prompt import SYSTEM_PROMPT


class AIServiceError(Exception):
    """Gemini could not be reached or is not configured."""


class InvalidAIResponse(Exception):
    """Gemini replied with something that failed validation."""


HAZARDS = re.compile(r"\b(spark\w*|smok\w*|fire|flames?|burn\w*|shock\w*|explo\w*)\b", re.I)


def needs_inspection(complaint, priority):
    """Flag for a human. The keyword check is a backstop if the model under-rates risk."""
    return priority == "High" or bool(HAZARDS.search(complaint))


def classify(complaint, client=None):
    try:
        if client is None:
            if not Config.GEMINI_API_KEY:
                raise AIServiceError("GEMINI_API_KEY is not set")
            client = genai.Client(api_key=Config.GEMINI_API_KEY,
                                  http_options=types.HttpOptions(timeout=30_000))
        response = client.models.generate_content(
            model=Config.GEMINI_MODEL,
            contents=complaint,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                response_mime_type="application/json",
                response_schema=Classification,
            ),
        )
        text = response.text
    except Exception as exc:
        raise AIServiceError(str(exc)) from exc
    try:
        return Classification.model_validate_json(text or "")
    except ValidationError as exc:
        raise InvalidAIResponse(str(exc)) from exc
