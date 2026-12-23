import argparse, json, os
from pathlib import Path
from src.profile import load_profile
from src.intake import build_intake
from src.sources.jobspy_source import search_jobspy
from src.sources.jobmesh import search_jobmesh
from src.sources.freehire import search_freehire
from src.telegram import notify

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["jobs", "graduate", "review"], default="jobs")
    args = parser.parse_args()
    profile = load_profile()
    intake = build_intake(profile, args.mode)
    output = Path(os.getenv("OUTPUT_DIR", "output"))
    output.mkdir(exist_ok=True)
    terms = [x.strip() for x in os.getenv("SEARCH_TERMS", "software engineer").split(",") if x.strip()]
    country = os.getenv("COUNTRY", "DE")
    location = (profile.get("personal", {}) or {}).get("location", "")
    results = []
    if args.mode == "jobs":
        for term in terms:
            try:
                results.extend(search_jobspy(term, location, country, int(os.getenv("MAX_RESULTS", "20"))))
            except Exception as exc:
                results.append({"source": "jobspy", "query": term, "error": str(exc)[:240]})
            results.extend(search_jobmesh(term))
            results.extend(search_freehire(term))
    payload = {"mode": args.mode, "intake": intake, "results": results}
    (output / "latest.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    notify(f"Apply Agent finished. Mode: {args.mode}. Results: {len(results)}. Output artifact attached. No applications were submitted.")
    print(f"Completed. {len(results)} results. No submissions made.")
if __name__ == "__main__":
    main()
