def route_request(text: str) -> str:
    q = (text or "").lower()
    if any(x in q for x in ("phd", "master", "university", "graduate", "scholarship", "پذیرش", "دانشگاه", "بورسیه")):
        return "graduate"
    if any(x in q for x in ("cv", "resume", "job", "career", "employment", "شغل", "کاریابی")):
        return "jobs"
    if any(x in q for x in ("review", "check", "بازبینی", "بررسی")):
        return "review"
    return "intake"
