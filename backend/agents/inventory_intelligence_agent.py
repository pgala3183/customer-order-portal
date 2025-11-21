from crewai import Agent, Task, Crew
from langchain_openai import ChatOpenAI
from backend.agents.tools.inventory_tools import check_inventory, update_inventory
import os

llm = ChatOpenAI(
    model=os.getenv("OPENAI_MODEL_NAME", "gpt-4"),
    api_key=os.getenv("OPENAI_API_KEY")
)

inventory_intelligence_agent = Agent(
    role='Inventory Intelligence Analyst',
    goal='Optimize stock levels and predict demand',
    backstory="""You analyze inventory trends to prevent stockouts and overstocking.
    You suggest reorder points and identify slow-moving items.""",
    verbose=True,
    allow_delegation=False,
    tools=[check_inventory, update_inventory],
    llm=llm
)

def analyze_stock(product_id: int):
    analysis_task = Task(
        description=f"""
        Check the current stock for product {product_id}.
        Analyze if a reorder is needed based on a threshold of 10 units.
        If stock < 10, recommend a reorder quantity.
        """,
        agent=inventory_intelligence_agent
    )

    crew = Crew(
        agents=[inventory_intelligence_agent],
        tasks=[analysis_task],
        verbose=2
    )

    result = crew.kickoff()
    return result
