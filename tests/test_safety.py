import pytest
from src.safety import guard_submit, preview_fields, SubmissionBlocked

def test_submit_is_always_blocked():
    with pytest.raises(SubmissionBlocked):
        guard_submit({"submit": True})

def test_preview_never_submits():
    result = preview_fields({"name":"Example"})
    assert result["mode"] == "PREVIEW_ONLY"
    assert result["submitted"] is False
