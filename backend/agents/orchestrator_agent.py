from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI
from backend.agents.tools.salesforce_tools import create_salesforce_case
import os

llm = ChatOpenAI(
    model=os.getenv("OPENAI_MODEL_NAME", "gpt-4"),
    api_key=os.getenv("OPENAI_API_KEY")
)

orchestrator_agent = Agent(
    role='Customer Service Coordinator',
    goal='Triages customer requests and delegates to specialized agents',
    backstory="""You are the first point of contact for customer queries.
    You analyze the request and decide whether to handle it yourself,
    create a support ticket, or escalate to a specialist.""",
    verbose=True,
    allow_delegation=True,
    tools=[create_salesforce_case],
    llm=llm
)

def handle_customer_query(query: str, user_email: str):
    triage_task = Task(
        description=f"""
        Analyze the customer query: "{query}" from {user_email}.
        If it is a simple inquiry, answer it.
        If it requires a return, delegate to the Returns Specialist.
        If it is a complaint, create a Salesforce case.
        """,
        agent=orchestrator_agent
    )

    crew = Crew(
        agents=[orchestrator_agent],
        tasks=[triage_task],
        verbose=2,
        process=Process.hierarchical,
        manager_llm=llm
    )

    result = crew.kickoff()
    return result
