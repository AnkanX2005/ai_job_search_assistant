import requests
from config import USAJOBS_API_KEY, USAJOBS_USER_AGENT
from tools.text_cleaner import clean_job_description


BASE_URL = "https://data.usajobs.gov/api/search"

HEADERS = {
    "Authorization-Key": USAJOBS_API_KEY,
    "User-Agent": USAJOBS_USER_AGENT
}

def fetch_jobs(keyword, location="United States", results_per_page=5):
    params = {
        "Keyword": keyword,
        "LocationName": location,
        "ResultsPerPage": results_per_page
    }

    response = requests.get(BASE_URL, headers=HEADERS, params=params)
    response.raise_for_status()

    return response.json()


def parse_jobs(raw_data):
    jobs = []

    items = raw_data["SearchResult"]["SearchResultItems"]

    for item in items:
        job = item["MatchedObjectDescriptor"]

        raw_description = (
            job.get("UserArea", {})
               .get("Details", {})
               .get("JobSummary", "")
        )

        jobs.append({
            "title": job.get("PositionTitle"),
            "company": job.get("OrganizationName"),
            "location": job.get("PositionLocationDisplay"),
            "salary": job.get("PositionRemuneration", [{}])[0].get("MinimumRange"),
            "url": job.get("PositionURI"),
            "description": clean_job_description(raw_description)
        })

    return jobs

