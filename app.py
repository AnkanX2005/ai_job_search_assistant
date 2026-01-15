from flask import Flask, render_template, request
from crew import run_full_workflow
from tools.usajobs_client import fetch_jobs, parse_jobs
from tools.output_saver import save_application_output
from tools.application_logger import log_application


app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    jobs = []
    selected_job = None
    result = None
    saved_path = None

    if request.method == "POST":
        job_keyword = request.form.get("job_keyword")
        candidate_profile = request.form.get("candidate_profile")
        selected_index = request.form.get("selected_job")

        # Step 1: Fetch jobs
        raw = fetch_jobs(job_keyword, results_per_page=5)
        jobs = parse_jobs(raw)

        # Step 2: Run agents only if job selected
        if selected_index is not None:
            selected_job = jobs[int(selected_index)]

            result = run_full_workflow(
                selected_job["description"],
                candidate_profile
            )

            saved_path = save_application_output(
                job_title=selected_job["title"],
                company=selected_job["company"],
                content=str(result)
            )

            log_application(
                job=selected_job,
                job_keyword=job_keyword,
                candidate_profile=candidate_profile,
                generated_output=result
            )


    return render_template(
        "index.html",
        jobs=jobs,
        selected_job=selected_job,
        result=result,
        saved_path=saved_path
    )

if __name__ == "__main__":
    app.run(debug=True)
