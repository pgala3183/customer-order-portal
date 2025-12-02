from backend.agents.order_agent import process_new_order
import os

# os.environ["OPENAI_API_BASE"] = "http://localhost:11434/v1"
# os.environ["OPENAI_API_KEY"] = "NA"
# os.environ["OPENAI_MODEL_NAME"] = "llama3.2:1b"

order_data = {
    "order_id": 1001,
    "customer_id": 1,
    "items": [{"product_id": 1, "quantity": 1}],
    "total_amount": 100.0
}

print("Starting isolation test...")
try:
    result = process_new_order(order_data)
    print("Result:", result)
except Exception as e:
    print(f"Error: {e}")
