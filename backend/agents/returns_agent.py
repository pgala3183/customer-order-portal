from crewai import Agent, Task, Crew
from langchain_openai import ChatOpenAI
from backend.agents.tools.payment_tools import refund_payment
from backend.agents.tools.inventory_tools import update_inventory
import os

llm = ChatOpenAI(
    model=os.getenv("OPENAI_MODEL_NAME", "gpt-4"),
    api_key=os.getenv("OPENAI_API_KEY")
)

returns_agent = Agent(
    role='Returns & Refunds Specialist',
    goal='Process return requests and issue refunds accurately',
    backstory="""You handle customer returns with empathy and efficiency.
    You ensure that refunds are processed only for valid returns and inventory is updated.""",
    verbose=True,
    allow_delegation=False,
    tools=[refund_payment, update_inventory],
    llm=llm
)

def process_return(return_data: dict):
    refund_task = Task(
        description=f"""
        Process a refund for order {return_data['order_id']}.
        Refund amount: ${return_data['refund_amount']}.
        Update inventory to add the returned items back.
        """,
        agent=returns_agent
    )

    crew = Crew(
        agents=[returns_agent],
        tasks=[refund_task],
        verbose=2
    )

    result = crew.kickoff()
    return result
