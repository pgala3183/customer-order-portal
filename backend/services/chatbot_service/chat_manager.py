from backend.agents.orchestrator_agent import handle_customer_query

async def process_message(message: str, user_email: str) -> str:
    # Use the orchestrator agent to handle the message
    result = handle_customer_query(message, user_email)
    return str(result)
