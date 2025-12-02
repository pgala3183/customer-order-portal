"""
Comprehensive Test Suite for All LangChain Agents

Tests all 7 migrated agents with Ollama integration.
"""

from backend.agents.order_agent import process_new_order
from backend.agents.fraud_agent import analyze_transaction
from backend.agents.returns_agent import process_return
from backend.agents.inventory_intelligence_agent import analyze_inventory_levels
from backend.agents.salesforce_agent import sync_customer_data
from backend.agents.escalation_agent import escalate_issue
from backend.agents.orchestrator_agent import route_customer_query


def print_header(text):
    print("\n" + "=" * 70)
    print(f"  {text}")
    print("=" * 70)


def print_result(agent_name, result):
    print(f"\n[OK] {agent_name} Test:")
    print(f"  Status: {result.get('status', 'N/A')}")
    print(f"  Message: {result.get('message', str(result))[:150]}...")


def test_order_agent():
    print_header("1. Testing Order Agent")
    try:
        result = process_new_order({
            "order_id": 1001,
            "customer_id": "cus_test123",
            "items": [{"product_id": 1, "quantity": 1}],
            "total_amount": 50.0
        })
        print_result("Order Agent", result)
        return True
    except Exception as e:
        print(f"[FAIL] Order Agent Failed: {str(e)}")
        return False


def test_fraud_agent():
    print_header("2. Testing Fraud Agent")
    try:
        result = analyze_transaction({
            "customer_id": "cus_test456",
            "transaction_amount": 5500.0,
            "transaction_count_24h": 15,
            "customer_email": "test@example.com"
        })
        print_result("Fraud Agent", result)
        return True
    except Exception as e:
        print(f"[FAIL] Fraud Agent Failed: {str(e)}")
        return False


def test_returns_agent():
    print_header("3. Testing Returns Agent")
    try:
        result = process_return({
            "return_id": 2001,
            "order_id": 1001,
            "customer_id": "cus_test123",
            "items": [{"product_id": 1, "quantity": 1}],
            "reason": "Product defective",
            "charge_id": "ch_test123"
        })
        print_result("Returns Agent", result)
        return True
    except Exception as e:
        print(f"[FAIL] Returns Agent Failed: {str(e)}")
        return False


def test_inventory_agent():
    print_header("4. Testing Inventory Intelligence Agent")
    try:
        result = analyze_inventory_levels(
            product_id=1,
            threshold=10
        )
        print_result("Inventory Agent", result)
        return True
    except Exception as e:
        print(f"[FAIL] Inventory Agent Failed: {str(e)}")
        return False


def test_salesforce_agent():
    print_header("5. Testing Salesforce Agent")
    try:
        result = sync_customer_data({
            "customer_email": "john.doe@example.com",
            "customer_name": "John Doe"
        })
        print_result("Salesforce Agent", result)
        return True
    except Exception as e:
        print(f"[FAIL] Salesforce Agent Failed: {str(e)}")
        return False


def test_escalation_agent():
    print_header("6. Testing Escalation Agent")
    try:
        result = escalate_issue({
            "customer_email": "angry@example.com",
            "issue_description": "Order never arrived after 2 weeks",
            "severity": "High"
        })
        print_result("Escalation Agent", result)
        return True
    except Exception as e:
        print(f"[FAIL] Escalation Agent Failed: {str(e)}")
        return False


def test_orchestrator_agent():
    print_header("7. Testing Orchestrator Agent")
    try:
        result = route_customer_query(
            query="I need help with order #1001",
            customer_email="customer@example.com"
        )
        print(f"\n[OK] Orchestrator Agent Test:")
        print(f"  Routed to: {result.get('specialist', 'N/A')}")
        print(f"  Analysis: {result.get('routing_analysis', '')[:100]}...")
        return True
    except Exception as e:
        print(f"[FAIL] Orchestrator Agent Failed: {str(e)}")
        return False


def main():
    print("\n" + "#" * 70)
    print("#  LangChain Agent Migration - Comprehensive Test Suite")
    print("#  Testing all 7 agents with Ollama (llama3.2:1b)")
    print("#" * 70)
    
    results = {
        "Order Agent": test_order_agent(),
        "Fraud Agent": test_fraud_agent(),
        "Returns Agent": test_returns_agent(),
        "Inventory Agent": test_inventory_agent(),
        "Salesforce Agent": test_salesforce_agent(),
        "Escalation Agent": test_escalation_agent(),
        "Orchestrator Agent": test_orchestrator_agent()
    }
    
    # Summary
    print_header("TEST SUMMARY")
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for agent, result in results.items():
        status = "[PASS]" if result else "[FAIL]"
        print(f"  {status}: {agent}")
    
    print(f"\n  Overall: {passed}/{total} agents passed")
    
    if passed == total:
        print("\n  SUCCESS: ALL AGENTS PASSED! Migration successful!")
    elif passed >= 5:
        print(f"\n  WARNING: {total - passed} agents need attention")
    else:
        print(f"\n  ERROR: Multiple agents failed - review needed")
    
    print("\n" + "=" * 70 + "\n")


if __name__ == "__main__":
    main()
