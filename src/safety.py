class SubmissionBlocked(RuntimeError):
    """Raised whenever a final application submission is attempted."""

def guard_submit(*_args, **_kwargs):
    """Fail closed: this project must never submit forms or applications."""
    raise SubmissionBlocked("ارسال نهایی عمداً غیرفعال است؛ فقط پیش‌نمایش مجاز است.")

def preview_fields(fields: dict) -> dict:
    """Return a safe copy of fields for human review; never interact with submit controls."""
    if not isinstance(fields, dict):
        raise TypeError("fields must be a dict")
    return {"mode": "PREVIEW_ONLY", "fields": dict(fields), "submitted": False}
