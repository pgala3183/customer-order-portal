"""
Quick Single Agent Testing Script

Run this to test individual agents quickly.
"""

import sys

def test_order_agent():
    from backend.agents.order_agent import process_new_order
    print("\n" + "="*70)
    print("Testing ORDER AGENT")
    print("="*70)
    
    result = process_new_order({
        "order_id": 1001,
        "customer_id": "cus_test123",
        "items": [{"product_id": 1, "quantity": 2}],
        "total_amount": 99.99
    })
    
    print("\nRESULT:")
    print(f"  Status: {result.get('status')}")
    print(f"  Message: {result.get('message')}")
    return result


def test_fraud_agent():
    from backend.agents.fraud_agent import analyze_transaction
    print("\n" + "="*70)
    print("Testing FRAUD DETECTION AGENT")
    print("="*70)
    
    result = analyze_transaction({
        "customer_id": "cus_suspicious",
        "transaction_amount": 9999.0,
        "transaction_count_24h": 25,
        "customer_email": "test@example.com"
    })
    
    print("\nRESULT:")
    print(f"  Risk Level: {result.get('risk_level')}")
    print(f"  Message: {result.get('message')}")
    return result


def test_orchestrator():
    from backend.agents.orchestrator_agent import route_customer_query
    print("\n" + "="*70)
    print("Testing ORCHESTRATOR AGENT (Query Routing)")
    print("="*70)
    
    queries = [
        "I want to return my broken laptop",
        "Where is my order #12345?",
        "I think there's fraud on my account",
        "I want to speak to a manager about my terrible experience"
    ]
    
    for query in queries:
        print(f"\nQuery: '{query}'")
        result = route_customer_query(query, "customer@example.com")
        print(f"  -> Routed to: {result.get('specialist')}")
    
    return result


if __name__ == "__main__":
    print("\n" + "#"*70)
    print("# Single Agent Testing Tool")
    print("#" + "#"*70)
    
    if len(sys.argv) > 1:
        agent = sys.argv[1].lower()
        
        if agent == "order":
            test_order_agent()
        elif agent == "fraud":
            test_fraud_agent()
        elif agent == "orchestrator" or agent == "router":
            test_orchestrator()
        else:
            print(f"\nUnknown agent: {agent}")
            print("\nUsage: python test_single_agent.py [order|fraud|orchestrator]")
    else:
        print("\nAvailable tests:")
        print("  1. Order Agent")
        print("  2. Fraud Agent")
        print("  3. Orchestrator Agent")
        print("\nRunning all quick tests...\n")
        
        test_order_agent()
        test_fraud_agent()
        test_orchestrator()
        
        print("\n" + "="*70)
        print("All quick tests completed!")
        print("="*70 + "\n")
