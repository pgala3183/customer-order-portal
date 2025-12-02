# PowerShell script to create Part 2: AI Multi-Agent System
# This script COPIES files (doesn't move) to preserve originals

$sourceRoot = "C:\Users\User\Desktop\ESP\customer-order-portal"
$destRoot = "C:\Users\User\Desktop\ESP\group-project-parts\part-2-ai-agents"

# Create destination directory
New-Item -ItemType Directory -Force -Path $destRoot | Out-Null

Write-Host "Creating Part 2: AI Multi-Agent System..." -ForegroundColor Green

# Copy agents folder
Write-Host "Copying agents folder..." -ForegroundColor Yellow
Copy-Item -Path "$sourceRoot\backend\agents" -Destination "$destRoot\backend\agents" -Recurse -Force

# Copy test files related to agents
Write-Host "Copying agent test files..." -ForegroundColor Yellow
New-Item -ItemType Directory -Force -Path "$destRoot\tests" | Out-Null
Copy-Item -Path "$sourceRoot\test_agents.py" -Destination "$destRoot\tests\test_agents.py" -Force -ErrorAction SilentlyContinue
Copy-Item -Path "$sourceRoot\test_single_agent.py" -Destination "$destRoot\tests\test_single_agent.py" -Force -ErrorAction SilentlyContinue
Copy-Item -Path "$sourceRoot\demo_agents.py" -Destination "$destRoot\tests\demo_agents.py" -Force -ErrorAction SilentlyContinue

# Copy requirements (for dependencies)
Copy-Item -Path "$sourceRoot\requirements.txt" -Destination "$destRoot\requirements.txt" -Force

# Create Part 2 specific README
$part2Readme = @"
# Part 2: AI Multi-Agent System

## Team Member Responsibility
AI agent development and orchestration logic

## What's Included
- 7 Specialized AI agents
- Orchestrator with intelligent routing
- Agent framework (BaseAgent class)
- Agent tools (inventory, payment, salesforce, chat)

## Setup Instructions

### Prerequisites
- Python 3.11+
- Ollama installed and running

### Install Ollama
``````bash
# Download from: https://ollama.com
ollama pull llama3.2:1b
``````

### Install Dependencies
``````bash
pip install -r requirements.txt
``````

## Agent Architecture

### Agents Included:
1. **Orchestrator Agent** - Routes queries to specialists
2. **Order Agent** - Handles new orders and tracking
3. **Returns Agent** - Processes returns and refunds
4. **Inventory Intelligence Agent** - Stock checking
5. **Fraud Agent** - Security concerns
6. **Salesforce Agent** - CRM integration
7. **Escalation Agent** - Manager escalation

### How It Works
1. Customer query → Orchestrator
2. Orchestrator analyzes intent (LLM + keyword matching)
3. Routes to appropriate specialist agent
4. Specialist agent uses tools to complete task
5. Response returned to customer

## Technologies Used
- LangChain
- Ollama (Llama 3.2 1B)
- Custom agent framework
- Tool calling system

## Testing Agents

### Test Individual Agent:
``````python
from backend.agents.order_agent import process_new_order

result = process_new_order({
    "order_id": 123,
    "customer_id": "user@example.com",
    "items": [{"product_id": 1, "quantity": 1}],
    "total_amount": 1299.99
})
print(result)
``````

### Test Orchestrator:
``````python
from backend.agents.orchestrator_agent import route_customer_query

result = route_customer_query("I want to buy a laptop", "user@example.com")
print(result)  # Should route to ORDER
``````

## Integration with Backend
This module integrates with **Part 3 (Backend Services)** via the chatbot service:
- Chatbot service calls orchestrator
- Agents use tools to call other microservices

## Files Overview
- `orchestrator_agent.py` - Main routing logic
- `agent_framework.py` - Base agent class
- `tools/` - Agent tools for API calls
- Individual agent files for each specialist

## Git Workflow
``````bash
git checkout -b part-2-ai-agents
git add .
git commit -m "Add Part 2: AI Multi-Agent System"
git push origin part-2-ai-agents
``````
"@

Set-Content -Path "$destRoot\README-PART2.md" -Value $part2Readme

Write-Host "Part 2 folder created successfully!" -ForegroundColor Green
Write-Host "Location: $destRoot" -ForegroundColor Cyan

# Create zip file
Write-Host "Creating zip file..." -ForegroundColor Yellow
$zipPath = "C:\Users\User\Desktop\ESP\group-project-parts\part-2-ai-agents.zip"
Compress-Archive -Path $destRoot -DestinationPath $zipPath -Force

Write-Host "✅ Part 2 zip created: $zipPath" -ForegroundColor Green
