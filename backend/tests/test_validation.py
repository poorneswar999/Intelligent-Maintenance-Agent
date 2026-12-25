import pytest
from pydantic import ValidationError

from models import Classification, ComplaintIn


@pytest.mark.parametrize("bad", ["", "     ", "12345678", 42, None, "x" * 2001])
def test_bad_complaint_rejected(bad):
    with pytest.raises(ValidationError):
        ComplaintIn(complaint=bad)


@pytest.mark.parametrize("change", [{"category": "Hydraulic"}, {"priority": "Urgent"},
                                    {"explanation": ""}, {"priority": 3}])
def test_bad_classification_rejected(change):
    good = {"category": "Sensor", "priority": "Low", "explanation": "ok"}
    with pytest.raises(ValidationError):
        Classification(**{**good, **change})
