import os
os.environ["CREWAI_DISABLE_SIGNAL_HANDLERS"] = "true"


from crewai import Crew, Process

from agents.job_analyst import job_analyst_agent
from agents.resume_agent import resume_agent
from agents.messaging_agent import messaging_agent

from tasks.analyze_job_task import analyze_job_task
from tasks.generate_resume_task import generate_resume_task
from tasks.generate_message_task import generate_message_task


def run_full_workflow(job_description, candidate_profile):
    analyst = job_analyst_agent()
    resume_writer = resume_agent()
    messenger = messaging_agent()

    analyze_task = analyze_job_task(analyst, job_description)

    resume_task = generate_resume_task(
        resume_writer,
        candidate_profile=candidate_profile
    )
    resume_task.context = {
        "job_analysis": analyze_task.output
    }

    message_task = generate_message_task(
        messenger,
        candidate_profile=candidate_profile
    )
    message_task.context = {
        "job_analysis": analyze_task.output
    }

    crew = Crew(
        agents=[analyst, resume_writer, messenger],
        tasks=[analyze_task, resume_task, message_task],
        process=Process.sequential,   # ✅ IMPORTANT
        verbose=True,
        enable_memory=False,          # ✅ IMPORTANT
        max_rpm=None                  # ✅ IMPORTANT
    )

    result = crew.kickoff()

    return result
