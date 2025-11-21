"""
Multi-Agent System Test Script
This script tests all AI agents independently without requiring the full backend infrastructure.
"""
import asyncio
import sys
import os
from datetime import datetime

# Add the backend directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Color output for better readability
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def print_header(text):
    print(f"\n{Colors.HEADER}{Colors.BOLD}{'=' * 60}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{text.center(60)}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}{'=' * 60}{Colors.ENDC}\n")

def print_success(text):
    print(f"{Colors.OKGREEN}[OK] {text}{Colors.ENDC}")

def print_info(text):
    print(f"{Colors.OKBLUE}[INFO] {text}{Colors.ENDC}")

def print_warning(text):
    print(f"{Colors.WARNING}[WARN] {text}{Colors.ENDC}")

def print_section(text):
    print(f"\n{Colors.OKCYAN}{Colors.BOLD}--- {text} ---{Colors.ENDC}")

async def test_orchestrator_agent():
    """Test the Orchestrator Agent"""
    print_section("Testing Orchestrator Agent")
    try:
        from agents.orchestrator_agent import OrchestratorAgent
        agent = OrchestratorAgent()
        print_success("Orchestrator Agent initialized successfully")
        
        # Test delegation
        result = await agent.delegate_task("I need help with order #1001")
        print_info(f"Delegation result: {result}")
        print_success("Orchestrator Agent test passed")
        return True
    except Exception as e:
        print_warning(f"Orchestrator Agent test failed: {str(e)}")
        return False

async def test_order_agent():
    """Test the Order Processing Agent"""
    print_section("Testing Order Processing Agent")
    try:
        from agents.order_agent import OrderAgent
        agent = OrderAgent()
        print_success("Order Agent initialized successfully")
        
        # Test order processing
        result = await agent.process_order({
            "customer_id": 1,
            "items": [{"product_id": 1, "quantity": 2}],
            "total": 259.98
        })
        print_info(f"Order processing result: {result}")
        print_success("Order Agent test passed")
        return True
    except Exception as e:
        print_warning(f"Order Agent test failed: {str(e)}")
        return False

async def test_fraud_agent():
    """Test the Fraud Detection Agent"""
    print_section("Testing Fraud Detection Agent")
    try:
        from agents.fraud_agent import FraudAgent
        agent = FraudAgent()
        print_success("Fraud Agent initialized successfully")
        
        # Test fraud detection
        result = await agent.analyze_transaction({
            "order_id": 1001,
            "amount": 999999,  # Suspicious large amount
            "customer_id": 1,
            "ip_address": "192.168.1.1"
        })
        print_info(f"Fraud analysis result: {result}")
        print_success("Fraud Agent test passed")
        return True
    except Exception as e:
        print_warning(f"Fraud Agent test failed: {str(e)}")
        return False

async def test_returns_agent():
    """Test the Returns Processing Agent"""
    print_section("Testing Returns Agent")
    try:
        from agents.returns_agent import ReturnsAgent
        agent = ReturnsAgent()
        print_success("Returns Agent initialized successfully")
        
        # Test return validation
        result = await agent.validate_return({
            "order_id": 1001,
            "reason": "Product defective",
            "customer_id": 1
        })
        print_info(f"Return validation result: {result}")
        print_success("Returns Agent test passed")
        return True
    except Exception as e:
        print_warning(f"Returns Agent test failed: {str(e)}")
        return False

async def test_inventory_agent():
    """Test the Inventory Intelligence Agent"""
    print_section("Testing Inventory Intelligence Agent")
    try:
        from agents.inventory_intelligence_agent import InventoryIntelligenceAgent
        agent = InventoryIntelligenceAgent()
        print_success("Inventory Intelligence Agent initialized successfully")
        
        # Test inventory analysis
        result = await agent.analyze_stock_levels()
        print_info(f"Inventory analysis result: {result}")
        print_success("Inventory Intelligence Agent test passed")
        return True
    except Exception as e:
        print_warning(f"Inventory Intelligence Agent test failed: {str(e)}")
        return False

async def test_salesforce_agent():
    """Test the Salesforce Sync Agent"""
    print_section("Testing Salesforce Sync Agent")
    try:
        from agents.salesforce_agent import SalesforceAgent
        agent = SalesforceAgent()
        print_success("Salesforce Agent initialized successfully")
        
        # Test CRM sync (mock mode)
        result = await agent.sync_customer_data({
            "customer_id": 1,
            "name": "Alice Johnson",
            "email": "alice@example.com"
        })
        print_info(f"CRM sync result: {result}")
        print_success("Salesforce Agent test passed")
        return True
    except Exception as e:
        print_warning(f"Salesforce Agent test failed: {str(e)}")
        return False

async def test_escalation_agent():
    """Test the Escalation Management Agent"""
    print_section("Testing Escalation Management Agent")
    try:
        from agents.escalation_agent import EscalationAgent
        agent = EscalationAgent()
        print_success("Escalation Agent initialized successfully")
        
        # Test escalation handling
        result = await agent.handle_escalation({
            "ticket_id": 101,
            "priority": "HIGH",
            "issue": "Payment failure"
        })
        print_info(f"Escalation handling result: {result}")
        print_success("Escalation Agent test passed")
        return True
    except Exception as e:
        print_warning(f"Escalation Agent test failed: {str(e)}")
        return False

async def test_agent_collaboration():
    """Test multi-agent collaboration workflow"""
    print_section("Testing Multi-Agent Collaboration")
    try:
        from agents.orchestrator_agent import OrchestratorAgent
        from agents.order_agent import OrderAgent
        from agents.fraud_agent import FraudAgent
        
        orchestrator = OrchestratorAgent()
        order_agent = OrderAgent()
        fraud_agent = FraudAgent()
        
        print_info("Simulating: New order -> Fraud check -> Order processing")
        
        # Step 1: Orchestrator receives new order
        print_info("Step 1: Orchestrator receives order request")
        task = await orchestrator.delegate_task("Process new order for customer #1")
        
        # Step 2: Fraud agent checks the transaction
        print_info("Step 2: Fraud agent analyzes transaction")
        fraud_result = await fraud_agent.analyze_transaction({
            "order_id": 1007,
            "amount": 299.99,
            "customer_id": 1
        })
        
        # Step 3: If not fraud, order agent processes
        if fraud_result.get("risk_level") != "HIGH":
            print_info("Step 3: Order agent processes the order")
            order_result = await order_agent.process_order({
                "customer_id": 1,
                "items": [{"product_id": 8, "quantity": 1}],
                "total": 299.99
            })
            print_success(f"Order processed successfully: {order_result}")
        
        print_success("Multi-Agent Collaboration test passed")
        return True
    except Exception as e:
        print_warning(f"Multi-Agent Collaboration test failed: {str(e)}")
        return False

async def main():
    """Run all agent tests"""
    print_header("Multi-Agent System Test Suite")
    print_info(f"Test started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    results = {
        "Orchestrator Agent": await test_orchestrator_agent(),
        "Order Agent": await test_order_agent(),
        "Fraud Agent": await test_fraud_agent(),
        "Returns Agent": await test_returns_agent(),
        "Inventory Intelligence Agent": await test_inventory_agent(),
        "Salesforce Agent": await test_salesforce_agent(),
        "Escalation Agent": await test_escalation_agent(),
        "Agent Collaboration": await test_agent_collaboration(),
    }
    
    # Summary
    print_header("Test Results Summary")
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for agent, result in results.items():
        status = "PASSED" if result else "FAILED"
        color = Colors.OKGREEN if result else Colors.FAIL
        print(f"{color}{agent}: {status}{Colors.ENDC}")
    
    print(f"\n{Colors.BOLD}Overall: {passed}/{total} tests passed{Colors.ENDC}")
    
    if passed == total:
        print_success("All agent tests passed!")
    else:
        print_warning(f"{total - passed} agent(s) need attention")
    
    print_info(f"Test completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == "__main__":
    asyncio.run(main())
