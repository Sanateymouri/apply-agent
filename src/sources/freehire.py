"""Optional Freehire adapter. Disabled unless a public, permitted search URL is configured."""
import os
import requests

def search_freehire(query: str):
    url = os.getenv("FREEHIRE_SEARCH_URL", "").strip()
    if not url:
        return []
    response = requests.get(url, params={"q": query}, timeout=20, headers={"User-Agent": "ApplyAgent/1.0"})
    response.raise_for_status()
    return [{"source": "freehire", "search_url": response.url, "status": "manual_review_required"}]
