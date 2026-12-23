def search_jobspy(search_term: str, location: str, country: str, results_wanted=20):
    try:
        from jobspy import scrape_jobs
    except ImportError as exc:
        raise RuntimeError("Install python-jobspy to use JobSpy") from exc
    df = scrape_jobs(
        site_name=["indeed", "linkedin", "zip_recruiter", "google"],
        search_term=search_term,
        location=location or country,
        results_wanted=results_wanted,
        country_indeed=country,
        hours_old=168,
    )
    if df is None or df.empty:
        return []
    return df.where(df.notna(), None).to_dict(orient="records")
