import json
from datetime import datetime
from pathlib import Path

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "applications.jsonl"


def log_application(
    job,
    job_keyword,
    candidate_profile,
    generated_output
):
    record = {
        "timestamp": datetime.utcnow().isoformat(),
        "job_keyword": job_keyword,
        "job": {
            "title": job["title"],
            "company": job["company"],
            "location": job["location"],
            "url": job["url"]
        },
        "candidate_profile": candidate_profile,
        "generated_output": str(generated_output)
    }

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")
