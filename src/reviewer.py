def review_draft(text: str, profile_text: str) -> dict:
    issues = []
    if "[NEEDS USER INPUT]" in text:
        issues.append("پیش‌نویس دارای اطلاعات ناقص است.")
    if not text.strip():
        issues.append("متن خالی است.")
    if len(text) > 12000:
        issues.append("متن بسیار طولانی است؛ کوتاه‌سازی شود.")
    # Conservative guardrail: user must manually verify every factual claim.
    issues.append("تمام نام‌ها، تاریخ‌ها، مدارک و دستاوردها باید با پروفایل تطبیق داده شوند.")
    return {"approved": False, "issues": issues, "human_review_required": True}
