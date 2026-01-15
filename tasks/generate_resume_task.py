from crewai import Task

def generate_resume_task(agent, candidate_profile):
    return Task(
        description=(
            "Using the job analysis provided below and the candidate profile, generate:\n\n"
            "1. Resume Bullet Points (4–6 bullets)\n"
            "2. A Tailored Cover Letter (max 250 words)\n\n"
            "FORMAT:\n"
            "Resume Bullets:\n"
            "- bullet 1\n\n"
            "Cover Letter:\n"
            "...\n\n"
            "JOB ANALYSIS:\n{{job_analysis}}\n\n"
            f"CANDIDATE PROFILE:\n{candidate_profile}"
        ),
        agent=agent,
        expected_output="Targeted resume bullets and a concise cover letter."
    )
