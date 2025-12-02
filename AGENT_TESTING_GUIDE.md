# Agent Testing Guide

This guide explains how to run and test the LangChain-based multi-agent system with Ollama.

## Prerequisites

### 1. Ensure Ollama is Running

Ollama must be running locally with a compatible model:

```powershell
# Check if Ollama is running and list available models
ollama list

# You should see models like:
# llama3.2:1b    (faster, smaller)
# llama3.1:8b    (more accurate, larger)
```

If Ollama is not running, start it in the background (it usually runs as a service on Windows).

### 2. Verify Virtual Environment

Ensure you're using the project's virtual environment with all dependencies:

```powershell
# Navigate to project directory
cd c:\Users\User\Desktop\ESP\customer-order-portal

# Check if dependencies are installed (using venv Python)
c:\Users\User\Desktop\ESP\.venv\Scripts\python.exe -c "import langchain_ollama; print('Dependencies OK')"
```

## Running the Test Suite

### Full Test Suite (All 7 Agents)

Run the comprehensive test suite that tests all agents:

```powershell
# Run all agent tests
c:\Users\User\Desktop\ESP\.venv\Scripts\python.exe test_all_agents.py
```

**Expected output:**
- Each agent will be tested sequentially
- You'll see agent reasoning steps and tool calls
- Final summary showing which agents passed/failed
- Success message if all 7 agents pass

**Test duration:** ~2-5 minutes depending on your system

### Individual Agent Tests

You can also test agents individually:

```powershell
# Test Order Agent only
c:\Users\User\Desktop\ESP\.venv\Scripts\python.exe -c "from backend.agents.order_agent import process_new_order; print(process_new_order({'order_id': 1001, 'customer_id': 'test123', 'items': [{'product_id': 1, 'quantity': 1}], 'total_amount': 50.0}))"

# Test Fraud Agent only
c:\Users\User\Desktop\ESP\.venv\Scripts\python.exe -c "from backend.agents.fraud_agent import analyze_transaction; print(analyze_transaction({'customer_id': 'test456', 'transaction_amount': 5500.0, 'transaction_count_24h': 15, 'customer_email': 'test@example.com'}))"

# Test Orchestrator Agent only
c:\Users\User\Desktop\ESP\.venv\Scripts\python.exe -c "from backend.agents.orchestrator_agent import route_customer_query; print(route_customer_query('I want to return my order', 'customer@example.com'))"
```

## Configuration Options

### Switching Between Models

The agents use environment variables for configuration. By default, they use `llama3.2:1b`.

To use a different model (e.g., the more accurate `llama3.1:8b`):

```powershell
# Set environment variable for current session
$env:OLLAMA_MODEL_NAME = "llama3.1:8b"

# Then run tests
c:\Users\User\Desktop\ESP\.venv\Scripts\python.exe test_all_agents.py
```

**Model Comparison:**
- **llama3.2:1b**: Faster, uses less memory, good for development
- **llama3.1:8b**: More accurate, better reasoning, recommended for production

### Adjusting Agent Behavior

You can modify agent parameters in each agent file:

**Example:** [`backend/agents/order_agent.py`](file:///c:/Users/User/Desktop/ESP/customer-order-portal/backend/agents/order_agent.py)

```python
agent = BaseAgent(
    role='Order Processing Specialist',
    goal='Process customer orders efficiently',
    backstory="...",
    tools=[check_inventory, process_payment, create_order],
    verbose=True,        # Set to False to hide agent reasoning
    max_iterations=5     # Increase if agent needs more steps
)
```

## Testing the Full Portal

### Backend Services

To test agents integrated with the full Customer Order Portal:

```powershell
# 1. Start backend microservices (in separate terminals)
cd c:\Users\User\Desktop\ESP\customer-order-portal\backend\services\order_service
c:\Users\User\Desktop\ESP\.venv\Scripts\python.exe -m uvicorn main:app --reload --port 8001

cd c:\Users\User\Desktop\ESP\customer-order-portal\backend\services\customer_service
c:\Users\User\Desktop\ESP\.venv\Scripts\python.exe -m uvicorn main:app --reload --port 8002

# etc. for other services...
```

### Frontend with Agent Integration

```powershell
# Start the frontend (in a separate terminal)
cd c:\Users\User\Desktop\ESP\customer-order-portal\frontend
npm run dev
```

Then open your browser to `http://localhost:3000` and use the chat interface to interact with agents.

## Troubleshooting

### Error: "Model not found"

**Problem:** Ollama model isn't available

**Solution:**
```powershell
# Pull the required model
ollama pull llama3.2:1b
```

### Error: "Connection refused to localhost:11434"

**Problem:** Ollama service isn't running

**Solution:**
- Check if Ollama is installed: `ollama --version`
- Restart Ollama service or run `ollama serve` in a separate terminal

### Error: "ModuleNotFoundError: No module named 'langchain_ollama'"

**Problem:** Dependencies not installed in virtual environment

**Solution:**
```powershell
c:\Users\User\Desktop\ESP\.venv\Scripts\python.exe -m pip install langchain-ollama langchain-core
```

### Agent not using tools correctly

**Problem:** Smaller models sometimes struggle with tool usage

**Solution:**
1. Switch to a larger model (`llama3.1:8b`)
2. Increase `max_iterations` in agent configuration
3. Simplify the task or make tool descriptions more explicit

### Unicode encoding errors on Windows

**Problem:** Console can't display special characters

**Solution:** The test scripts have been updated to use ASCII characters only. If you see errors, ensure you're using the latest version of `test_all_agents.py`.

## Quick Start Commands

### Most Common Test Workflow

```powershell
# 1. Navigate to project
cd c:\Users\User\Desktop\ESP\customer-order-portal

# 2. Verify Ollama is running
ollama list

# 3. Run full test suite
c:\Users\User\Desktop\ESP\.venv\Scripts\python.exe test_all_agents.py

# 4. (Optional) Test with larger model for better accuracy
$env:OLLAMA_MODEL_NAME = "llama3.1:8b"
c:\Users\User\Desktop\ESP\.venv\Scripts\python.exe test_all_agents.py
```

## Understanding Test Output

When running tests, you'll see:

1. **Agent Headers**: Shows which agent is being tested
2. **Iteration Steps**: Agent reasoning process
3. **Tool Calls**: Functions being invoked by the agent
4. **Tool Results**: Return values from tools
5. **Final Status**: Success/failure for each agent
6. **Summary**: Overall pass/fail count

**Example successful output:**
```
======================================================================
  1. Testing Order Agent
======================================================================

--- Iteration 1 ---
Response: [Tool calls]
Tool Call: check_inventory({'product_id': 1})
Tool Result: {'product_id': 1, 'available': 50, 'status': 'IN_STOCK'}

--- Iteration 2 ---
Response: [Tool calls]
Tool Call: process_payment({'amount': 50.0, 'customer_id': 'cus_test123'})
...

[OK] Order Agent Test:
  Status: ORDER_PLACED
  Message: Successfully created order...
```

## Next Steps

- **Production Deployment**: Consider using `llama3.1:8b` or larger models
- **Performance Optimization**: Adjust `max_iterations` based on your needs
- **Monitoring**: Add logging to track agent performance in production
- **Custom Agents**: Use the `BaseAgent` framework to create new specialized agents

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review agent logs (set `verbose=True` in agent configuration)
3. Test with a larger model if experiencing accuracy issues
