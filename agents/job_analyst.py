from crewai import Agent
from langchain_google_genai import ChatGoogleGenerativeAI
from config import GEMINI_API_KEY

def job_analyst_agent():
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash-lite",
        google_api_key=GEMINI_API_KEY,
        temperature=0.2
    )

    return Agent(
        role="Job Description Analyst",
        goal="Analyze job descriptions and extract key skills, requirements, and keywords",
        backstory=(
            "You are an expert HR analyst with deep knowledge of technical hiring. "
            "You understand how recruiters evaluate resumes and job fit."
        ),
        llm=llm,
        verbose=True
    )
