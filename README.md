# AI Job Search Assistant

A multi-agent AI-powered job search assistant that analyzes real job listings and generates customized resumes and outreach messages.

## 🔧 Tech Stack
- Python
- CrewAI (Multi-Agent Orchestration)
- Gemini 2.0 Flash
- Flask
- LangChain
- USAJobs API

## Features
- Fetch real job listings from USAJobs
- Analyze job descriptions using AI agents
- Generate tailored resumes and cover letters
- Generate LinkedIn and email outreach messages
- Log application data for tracking and analytics
- Web-based interface using Flask

## Architecture
- Job Analyst Agent
- Resume Generator Agent
- Messaging Agent
- Sequential CrewAI workflow

## How to Run
```bash
pip install -r requirements.txt
python app.py
