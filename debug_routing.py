import sys
import os

# Add the current directory to python path
sys.path.append(os.getcwd())

from backend.agents.orchestrator_agent import route_customer_query

def test_routing():
    print("Testing Orchestrator Routing Logic...")
    
    test_queries = [
        "I want to buy a windows laptop",
        "Do you have dell laptops?",
        "I need to return my order",
        "Where is my order #123?",
        "I see a fraud charge"
    ]
    
    user_email = "test@example.com"
    
    for query in test_queries:
        print(f"\n--------------------------------")
        print(f"Query: '{query}'")
        
        try:
            result = route_customer_query(query, user_email)
            print(f"ROUTED TO: {result.get('specialist')}")
            print(f"Full Result: {result}")
        except Exception as e:
            print(f"ERROR: {e}")

if __name__ == "__main__":
    test_routing()
