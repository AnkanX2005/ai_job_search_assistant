import os
from datetime import datetime

def save_application_output(job_title, company, content):
    os.makedirs("data", exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_title = job_title.replace(" ", "_")[:30]

    filename = f"data/{safe_title}_{company}_{timestamp}.txt"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

    return filename
