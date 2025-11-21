from crewai import Agent, Task, Crew
from langchain_openai import ChatOpenAI
from langchain.tools import tool
import os

llm = ChatOpenAI(
    model=os.getenv("OPENAI_MODEL_NAME", "gpt-4"),
    api_key=os.getenv("OPENAI_API_KEY")
)

@tool
def analyze_transaction_pattern(user_id: int, amount: float) -> str:
    """
    Analyzes transaction history for suspicious patterns.
    Returns 'SAFE' or 'SUSPICIOUS'.
    """
    # Mock logic for demonstration
    if amount > 5000:
        return "SUSPICIOUS"
    return "SAFE"

fraud_agent = Agent(
    role='Fraud Detection Analyst',
    goal='Detect and prevent fraudulent transactions',
    backstory="""You are a security expert with years of experience in financial fraud detection.
    You analyze transaction patterns to identify high-risk activities.""",
    verbose=True,
    allow_delegation=False,
    tools=[analyze_transaction_pattern],
    llm=llm
)

def check_fraud(order_data: dict):
    fraud_check_task = Task(
        description=f"""
        Analyze the transaction for user {order_data['user_id']} with amount ${order_data['total_amount']}.
        Determine if it is fraudulent.
        """,
        agent=fraud_agent
    )

    crew = Crew(
        agents=[fraud_agent],
        tasks=[fraud_check_task],
        verbose=2
    )

    result = crew.kickoff()
    return result
