from crewai import Task

def analyze_job_task(agent, job_description):
    return Task(
        description=(
            "Analyze the job description below and return the output in EXACTLY this format:\n\n"
            "Required Skills:\n"
            "- skill 1\n"
            "- skill 2\n\n"
            "Preferred Skills:\n"
            "- skill 1\n\n"
            "Seniority Level:\n"
            "- entry / mid / senior\n\n"
            "Key Responsibilities:\n"
            "- responsibility 1\n"
            "- responsibility 2\n\n"
            f"Job Description:\n{job_description}"
        ),
        agent=agent,
        expected_output=(
            "A clearly structured analysis with skills, seniority, and responsibilities."
        )
    )
