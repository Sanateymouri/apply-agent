def build_intake(profile: dict, mode: str) -> dict:
    personal = profile.get("personal", {}) if isinstance(profile, dict) else {}
    prefs = profile.get("preferences", {}) if isinstance(profile, dict) else {}
    return {
        "mode": mode,
        "name_available": bool(personal.get("full_name")),
        "email_available": bool(personal.get("email")),
        "target_roles": prefs.get("target_roles", []),
        "target_fields": prefs.get("target_fields", []),
        "countries": prefs.get("countries", ["DE"]),
        "missing": [k for k in ("full_name", "email") if not personal.get(k)],
    }
