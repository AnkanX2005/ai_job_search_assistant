from crewai import Task

def generate_message_task(agent, candidate_profile):
    return Task(
        description=(
            "Using the job analysis below and the candidate profile, generate:\n\n"
            "1. LinkedIn Connection Message (max 300 characters)\n"
            "2. Cold Email to Recruiter (max 150 words)\n\n"
            "FORMAT:\n"
            "LinkedIn Message:\n"
            "...\n\n"
            "Email Message:\n"
            "Subject: ...\n"
            "Body: ...\n\n"
            "JOB ANALYSIS:\n{{job_analysis}}\n\n"
            f"CANDIDATE PROFILE:\n{candidate_profile}"
        ),
        agent=agent,
        expected_output=(
            "A short LinkedIn message and a professional cold email tailored to the role."
        )
    )
