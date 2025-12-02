# PowerShell script to create Part 3: Core Backend Services
# This script COPIES files (doesn't move) to preserve originals

$sourceRoot = "C:\Users\User\Desktop\ESP\customer-order-portal"
$destRoot = "C:\Users\User\Desktop\ESP\group-project-parts\part-3-backend-services"

# Create destination directory
New-Item -ItemType Directory -Force -Path $destRoot | Out-Null

Write-Host "Creating Part 3: Core Backend Services..." -ForegroundColor Green

# Copy backend services folder
Write-Host "Copying backend services..." -ForegroundColor Yellow
Copy-Item -Path "$sourceRoot\backend\services" -Destination "$destRoot\backend\services" -Recurse -Force

# Copy shared backend code
Write-Host "Copying shared backend modules..." -ForegroundColor Yellow
Copy-Item -Path "$sourceRoot\backend\shared" -Destination "$destRoot\backend\shared" -Recurse -Force

# Copy test files
Write-Host "Copying test files..." -ForegroundColor Yellow
New-Item -ItemType Directory -Force -Path "$destRoot\tests" | Out-Null
Copy-Item -Path "$sourceRoot\test_integration.py" -Destination "$destRoot\tests\test_integration.py" -Force -ErrorAction SilentlyContinue
Copy-Item -Path "$sourceRoot\test_chat_endpoint.py" -Destination "$destRoot\tests\test_chat_endpoint.py" -Force -ErrorAction SilentlyContinue

# Copy requirements
Copy-Item -Path "$sourceRoot\requirements.txt" -Destination "$destRoot\requirements.txt" -Force

# Create Part 3 specific README
$part3Readme = @"
# Part 3: Core Backend Services

## Team Member Responsibility
Backend microservices and business logic

## What's Included
- 9 FastAPI microservices
- API Gateway
- Database models (SQLAlchemy)
- CRUD operations
- Shared utilities (database, auth, messaging, logging)

## Microservices

### 1. Gateway Service (Port 8000)
- Routes requests to appropriate services
- Single entry point for all APIs

### 2. Order Service (Port 8001)
- Order CRUD operations
- Order status management
- WebSocket for real-time updates

### 3. Returns Service (Port 8002)
- Return processing
- Refund management

### 4. Inventory Service (Port 8003)
- Product stock tracking
- Inventory updates

### 5. Customer Service (Port 8004)
- Customer data management
- Not fully implemented (stub)

### 6. Chatbot Service (Port 8005)
- Chat message processing
- Integrates with AI agents (Part 2)

### 7. Salesforce Service (Port 8006)
- CRM integration
- Account management

### 8. Notification Service (Port 8007)
- Email notifications (SendGrid)
- SMS notifications (Twilio)

### 9. Analytics Service (Port 8008)
- Business intelligence
- Reporting (stub)

## Setup Instructions

### Prerequisites
- Python 3.11+
- PostgreSQL running (from Part 4)
- Redis running (from Part 4)
- RabbitMQ running (from Part 4)

### Install Dependencies
``````bash
pip install -r requirements.txt
``````

### Start All Services
``````bash
python run_services.py
``````

Each service will start on its designated port.

## Technologies Used
- FastAPI
- SQLAlchemy (async ORM)
- Pydantic (data validation)
- AsyncPG (PostgreSQL driver)
- aio-pika (RabbitMQ)
- Redis client

## Database Schema

### Orders Table
- id, user_id, total_amount, status, created_at, updated_at

### Order Items Table
- id, order_id, product_id, quantity, price

### Inventory Table
- id, name, sku, stock, price, category

### Returns Table
- id, order_id, reason, status, refund_amount

## API Endpoints

### Order Service
- `POST /api/orders/` - Create order
- `GET /api/orders/` - List orders
- `GET /api/orders/{id}` - Get order details
- `PUT /api/orders/{id}/status` - Update status
- `WebSocket /api/orders/ws/{id}` - Real-time updates

### Inventory Service
- `GET /api/inventory/` - List products
- `GET /api/inventory/{id}` - Get product
- `PUT /api/inventory/{id}` - Update stock

### Returns Service
- `POST /api/returns/` - Create return
- `GET /api/returns/` - List returns

## Testing

### Test Order Creation:
``````bash
curl -X POST http://localhost:8000/api/orders/ \
-H "Content-Type: application/json" \
-d '{
  "user_id": 1,
  "total_amount": 1299.99,
  "items": [{"product_id": 1, "quantity": 1, "price": 1299.99}]
}'
``````

### View API Docs:
- Gateway: http://localhost:8000/docs
- Order Service: http://localhost:8001/docs
- Inventory Service: http://localhost:8003/docs

## Integration Points
- **Part 2 (AI Agents)**: Chatbot service calls agents
- **Part 4 (Infrastructure)**: Requires PostgreSQL, Redis, RabbitMQ

## Git Workflow
``````bash
git checkout -b part-3-backend-services
git add .
git commit -m "Add Part 3: Core Backend Services"
git push origin part-3-backend-services
``````
"@

Set-Content -Path "$destRoot\README-PART3.md" -Value $part3Readme

Write-Host "Part 3 folder created successfully!" -ForegroundColor Green
Write-Host "Location: $destRoot" -ForegroundColor Cyan

# Create zip file
Write-Host "Creating zip file..." -ForegroundColor Yellow
$zipPath = "C:\Users\User\Desktop\ESP\group-project-parts\part-3-backend-services.zip"
Compress-Archive -Path $destRoot -DestinationPath $zipPath -Force

Write-Host "✅ Part 3 zip created: $zipPath" -ForegroundColor Green
