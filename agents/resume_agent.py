from crewai import Agent
from langchain_google_genai import ChatGoogleGenerativeAI
from config import GEMINI_API_KEY

def resume_agent():
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.0-flash",
        google_api_key=GEMINI_API_KEY,
        temperature=0.3
    )

    return Agent(
        role="Resume & Cover Letter Specialist",
        goal="Create tailored resumes and cover letters based on job requirements",
        backstory=(
            "You are an expert career coach and resume writer. "
            "You specialize in optimizing resumes to match job descriptions "
            "and pass ATS systems."
        ),
        llm=llm,
        verbose=True
    )
