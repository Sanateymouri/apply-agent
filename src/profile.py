from pathlib import Path
import yaml

def load_profile(path="profile.yaml"):
    p = Path(path)
    if not p.exists():
        return {}
    data = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    if not isinstance(data, dict):
        raise ValueError("Profile must be a YAML mapping")
    return data

def flatten_profile(profile):
    """A conservative textual representation of user-supplied profile facts."""
    lines = []
    for section, value in profile.items():
        lines.append(f"{section}:")
        if isinstance(value, list):
            for item in value:
                lines.append(f"- {item}")
        elif isinstance(value, dict):
            for key, item in value.items():
                lines.append(f"  {key}: {item}")
        else:
            lines.append(f"  {value}")
    return "\n".join(lines)
