from crewai import Agent, Task, Crew
from langchain_openai import ChatOpenAI
from backend.agents.tools.salesforce_tools import get_salesforce_client
from langchain.tools import tool
import os

llm = ChatOpenAI(
    model=os.getenv("OPENAI_MODEL_NAME", "gpt-4"),
    api_key=os.getenv("OPENAI_API_KEY")
)

@tool
def sync_customer_to_salesforce(user_data: dict) -> str:
    """
    Syncs a user to Salesforce as a Contact.
    """
    try:
        sf = get_salesforce_client()
        # Check if contact exists
        query = f"SELECT Id FROM Contact WHERE Email = '{user_data['email']}'"
        results = sf.query(query)
        
        if results['totalSize'] > 0:
            # Update
            contact_id = results['records'][0]['Id']
            sf.Contact.update(contact_id, {'LastName': user_data.get('last_name', 'Unknown')})
            return f"Updated Contact {contact_id}"
        else:
            # Create
            sf.Contact.create({
                'LastName': user_data.get('last_name', 'Unknown'),
                'Email': user_data['email']
            })
            return "Created new Contact"
    except Exception as e:
        return f"Sync failed: {str(e)}"

salesforce_agent = Agent(
    role='Salesforce Integration Specialist',
    goal='Ensure data consistency between the portal and Salesforce',
    backstory="""You monitor data changes and ensure that Salesforce is always up to date.
    You handle conflicts and synchronization errors.""",
    verbose=True,
    allow_delegation=False,
    tools=[sync_customer_to_salesforce],
    llm=llm
)

def sync_data(entity_type: str, data: dict):
    sync_task = Task(
        description=f"""
        Sync the following {entity_type} data to Salesforce: {data}.
        Ensure no duplicates are created.
        """,
        agent=salesforce_agent
    )

    crew = Crew(
        agents=[salesforce_agent],
        tasks=[sync_task],
        verbose=2
    )

    result = crew.kickoff()
    return result
