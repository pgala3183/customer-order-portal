from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI
from backend.agents.tools.inventory_tools import check_inventory, update_inventory
from backend.agents.tools.payment_tools import process_payment
import os

# Initialize LLM
llm = ChatOpenAI(
    model=os.getenv("OPENAI_MODEL_NAME", "gpt-4"),
    api_key=os.getenv("OPENAI_API_KEY")
)

# Define Agent
order_agent = Agent(
    role='Order Processing Specialist',
    goal='Validate orders, check inventory, and process payments efficiently',
    backstory="""You are an expert in order fulfillment. 
    You ensure that every order is valid, items are in stock, and payments are secured before confirming an order.""",
    verbose=True,
    allow_delegation=False,
    tools=[check_inventory, update_inventory, process_payment],
    llm=llm
)

def process_new_order(order_data: dict):
    # Define Tasks
    inventory_check_task = Task(
        description=f"""
        Check inventory for the following items: {order_data['items']}.
        If any item is out of stock, stop the process and return 'OUT_OF_STOCK'.
        If all items are available, reserve them by updating inventory.
        """,
        agent=order_agent
    )

    payment_task = Task(
        description=f"""
        Process payment for the total amount of ${order_data['total_amount']}.
        Use the default payment source.
        If payment fails, return 'PAYMENT_FAILED'.
        If successful, return 'ORDER_CONFIRMED'.
        """,
        agent=order_agent
    )

    # Create Crew
    crew = Crew(
        agents=[order_agent],
        tasks=[inventory_check_task, payment_task],
        verbose=2,
        process=Process.sequential
    )

    result = crew.kickoff()
    return result
