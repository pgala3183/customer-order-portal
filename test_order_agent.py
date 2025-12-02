"""
Quick test of Order Agent with LangChain framework
"""

from backend.agents.order_agent import process_new_order

print("=" * 60)
print("Testing Order Agent with LangChain Framework")
print("=" * 60)

# Test data
order_data = {
    "order_id": 1001,
    "customer_id": "cus_test123",
    "items": [
        {"product_id": 1, "quantity": 2}
    ],
    "total_amount": 100.0
}

print("\nOrder Data:")
print(f"  Order ID: {order_data['order_id']}")
print(f"  Customer: {order_data['customer_id']}")
print(f"  Items: {order_data['items']}")
print(f"  Total: ${order_data['total_amount']}")
print("\nProcessing order...\n")

try:
    result = process_new_order(order_data)
    print("\n" + "=" * 60)
    print("RESULT:")
    print("=" * 60)
    print(f"Status: {result.get('status')}")
    print(f"Message: {result.get('message')}")
    print(f"Order ID: {result.get('order_id')}")
    if 'payment_details' in result:
        print(f"Payment: {result.get('payment_details')}")
    print("=" * 60)
except Exception as e:
    print(f"\nERROR: {str(e)}")
    import traceback
    traceback.print_exc()
