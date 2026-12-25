"""Gemini is mocked: these check plumbing and validation, not model accuracy."""
import json
from unittest.mock import MagicMock

import pytest

import classifier


def fake(text=None, error=None):
    client = MagicMock()
    client.models.generate_content.return_value.text = text
    client.models.generate_content.side_effect = error
    return client


@pytest.mark.parametrize("complaint,category,priority", [
    ("Motor wiring is damaged.", "Electrical", "High"),
    ("Conveyor belt is making unusual noises.", "Mechanical", "Medium"),
    ("Temperature sensor is not responding.", "Sensor", "Medium"),
    ("Machine has stopped due to overheating.", "Mechanical", "High"),
    ("Something is wrong with the machine.", "Unknown", "Medium"),
])
def test_valid_reply(complaint, category, priority):
    reply = json.dumps({"category": category, "priority": priority, "explanation": "e"})
    result = classifier.classify(complaint, fake(reply))
    assert (result.category, result.priority) == (category, priority)


@pytest.mark.parametrize("reply", ["not json", "{}", "", None,
                                   '{"category":"Other","priority":"High","explanation":"e"}'])
def test_invalid_reply(reply):
    with pytest.raises(classifier.InvalidAIResponse):
        classifier.classify("Motor failed", fake(reply))


def test_gemini_failure():
    with pytest.raises(classifier.AIServiceError):
        classifier.classify("Motor failed", fake(error=TimeoutError()))


def test_inspection_flag():
    assert classifier.needs_inspection("Panel is sparking", "Low")
    assert classifier.needs_inspection("Machine stopped", "High")
    assert not classifier.needs_inspection("Slight squeak", "Low")
