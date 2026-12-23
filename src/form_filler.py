"""Safe form preparation helpers. No browser automation or submit action exists."""
from src.safety import preview_fields, guard_submit

def prepare_application_fields(profile: dict, opportunity: dict) -> dict:
    personal = profile.get("personal", {}) if isinstance(profile, dict) else {}
    fields = {
        "full_name": personal.get("full_name", ""),
        "email": personal.get("email", ""),
        "phone": personal.get("phone", ""),
        "position_or_program": opportunity.get("title", ""),
        "organization": opportunity.get("company") or opportunity.get("university", ""),
    }
    return preview_fields(fields)

__all__ = ["prepare_application_fields", "guard_submit"]
