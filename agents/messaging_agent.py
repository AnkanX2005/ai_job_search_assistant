from crewai import Agent
from langchain_google_genai import ChatGoogleGenerativeAI
from config import GEMINI_API_KEY

def messaging_agent():
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.0-flash",
        google_api_key=GEMINI_API_KEY,
        temperature=0.4
    )

    return Agent(
        role="Professional Outreach Specialist",
        goal="Write concise and professional LinkedIn and email outreach messages for job applications",
        backstory=(
            "You are an expert recruiter and career strategist. "
            "You know how to write short, polite, and effective outreach messages "
            "that get responses without sounding generic or spammy."
        ),
        llm=llm,
        verbose=True
    )
