from crewai import Agent, Task, Crew
from langchain_openai import ChatOpenAI
from backend.agents.tools.salesforce_tools import create_salesforce_case
import os

llm = ChatOpenAI(
    model=os.getenv("OPENAI_MODEL_NAME", "gpt-4"),
    api_key=os.getenv("OPENAI_API_KEY")
)

escalation_agent = Agent(
    role='Escalation Manager',
    goal='Handle high-priority and sensitive customer issues',
    backstory="""You step in when standard support fails or when a VIP customer is involved.
    You have the authority to offer special compensation and expedite resolutions.""",
    verbose=True,
    allow_delegation=True,
    tools=[create_salesforce_case],
    llm=llm
)

def handle_escalation(ticket_id: int, issue_description: str):
    escalation_task = Task(
        description=f"""
        Review the escalated ticket {ticket_id}: "{issue_description}".
        Determine the best course of action to resolve the issue immediately.
        Create a high-priority Salesforce case if needed.
        """,
        agent=escalation_agent
    )

    crew = Crew(
        agents=[escalation_agent],
        tasks=[escalation_task],
        verbose=2
    )

    result = crew.kickoff()
    return result
