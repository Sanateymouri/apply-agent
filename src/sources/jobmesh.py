"""Optional Jobmesh adapter. Disabled unless a public, permitted search URL is configured."""
import os
import requests

def search_jobmesh(query: str):
    url = os.getenv("JOBMESH_SEARCH_URL", "").strip()
    if not url:
        return []
    # URL is operator-configured; do not crawl login pages or bypass controls.
    response = requests.get(url, params={"q": query}, timeout=20, headers={"User-Agent": "ApplyAgent/1.0"})
    response.raise_for_status()
    return [{"source": "jobmesh", "search_url": response.url, "status": "manual_review_required"}]
