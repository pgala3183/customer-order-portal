# PowerShell script to create Part 4: Infrastructure & DevOps
# This script COPIES files (doesn't move) to preserve originals

$sourceRoot = "C:\Users\User\Desktop\ESP\customer-order-portal"
$destRoot = "C:\Users\User\Desktop\ESP\group-project-parts\part-4-infrastructure"

# Create destination directory
New-Item -ItemType Directory -Force -Path $destRoot | Out-Null

Write-Host "Creating Part 4: Infrastructure & DevOps..." -ForegroundColor Green

# Copy infrastructure folder
Write-Host "Copying infrastructure folder..." -ForegroundColor Yellow
Copy-Item -Path "$sourceRoot\infrastructure" -Destination "$destRoot\infrastructure" -Recurse -Force

# Copy root configuration files
Write-Host "Copying configuration files..." -ForegroundColor Yellow
Copy-Item -Path "$sourceRoot\requirements.txt" -Destination "$destRoot\requirements.txt" -Force
Copy-Item -Path "$sourceRoot\.env" -Destination "$destRoot\.env" -Force
Copy-Item -Path "$sourceRoot\.gitignore" -Destination "$destRoot\.gitignore" -Force

# Copy orchestration scripts
Write-Host "Copying service scripts..." -ForegroundColor Yellow
Copy-Item -Path "$sourceRoot\run_services.py" -Destination "$destRoot\run_services.py" -Force
Copy-Item -Path "$sourceRoot\seed_database.py" -Destination "$destRoot\seed_database.py" -Force
Copy-Item -Path "$sourceRoot\start_services.ps1" -Destination "$destRoot\start_services.ps1" -Force -ErrorAction SilentlyContinue
Copy-Item -Path "$sourceRoot\stop_services.ps1" -Destination "$destRoot\stop_services.ps1" -Force -ErrorAction SilentlyContinue

# Copy documentation
Write-Host "Copying documentation..." -ForegroundColor Yellow
Copy-Item -Path "$sourceRoot\README.md" -Destination "$destRoot\README.md" -Force
Copy-Item -Path "$sourceRoot\QUICK_START.md" -Destination "$destRoot\QUICK_START.md" -Force

# Create Part 4 specific README
$part4Readme = @"
# Part 4: Infrastructure & DevOps

## Team Member Responsibility
Infrastructure setup, containerization, and deployment

## What's Included
- Docker Compose configuration
- Database setup (PostgreSQL)
- Message broker (RabbitMQ)
- Cache layer (Redis)
- Monitoring (Prometheus + Grafana)
- Service orchestration scripts
- Environment configuration

## Infrastructure Components

### 1. PostgreSQL (Port 5432)
- Primary database for all services
- Stores orders, inventory, returns, customers

### 2. Redis (Port 6379)
- Caching layer
- Session management
- Rate limiting

### 3. RabbitMQ (Ports 5672, 15672)
- Message broker for async communication
- Event-driven architecture
- Management UI at http://localhost:15672

### 4. Prometheus (Port 9090)
- Metrics collection
- Service monitoring
- Alerting

### 5. Grafana (Port 3000)
- Metrics visualization
- Dashboards
- Login: admin/admin

## Setup Instructions

### Prerequisites
- Docker Desktop installed and running

### Start Infrastructure
``````bash
cd infrastructure
docker-compose up -d
``````

### Verify Services Running
``````bash
docker-compose ps
``````

You should see 5 containers:
- cop_postgres
- cop_redis
- cop_rabbitmq
- cop_prometheus
- cop_grafana

### Access Management UIs
- RabbitMQ: http://localhost:15672 (user/password)
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000 (admin/admin)

## Database Initialization

### Seed Database with Sample Data
``````bash
python seed_database.py
``````

This creates sample:
- Inventory items (laptops, keyboards, etc.)
- Orders
- Customers

## Service Orchestration

### Start All Backend Services
``````bash
python run_services.py
``````

Starts 9 microservices on ports 8000-8008.

### Stop Services
``````bash
# Windows PowerShell
.\stop_services.ps1

# Or Ctrl+C in terminal
``````

## Environment Variables (.env)

``````env
# Database
POSTGRES_USER=user
POSTGRES_PASSWORD=password
POSTGRES_DB=customer_order_portal
POSTGRES_HOST=localhost
POSTGRES_PORT=5432

# Redis
REDIS_HOST=localhost
REDIS_PORT=6379

# RabbitMQ
RABBITMQ_USER=user
RABBITMQ_PASSWORD=password
RABBITMQ_HOST=localhost
RABBITMQ_PORT=5672

# Ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL_NAME=llama3.2:1b

# Auth
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
``````

## Docker Compose Services

### PostgreSQL
``````yaml
postgres:
  image: postgres:15-alpine
  ports:
    - "5432:5432"
  environment:
    POSTGRES_USER: user
    POSTGRES_PASSWORD: password
    POSTGRES_DB: customer_order_portal
``````

### Redis
``````yaml
redis:
  image: redis:7-alpine
  ports:
    - "6379:6379"
``````

### RabbitMQ
``````yaml
rabbitmq:
  image: rabbitmq:3-management-alpine
  ports:
    - "5672:5672"
    - "15672:15672"
``````

## Health Checks

### Check PostgreSQL
``````bash
docker exec cop_postgres pg_isready -U user
``````

### Check Redis
``````bash
docker exec cop_redis redis-cli ping
``````

### Check RabbitMQ
``````bash
docker exec cop_rabbitmq rabbitmq-diagnostics -q ping
``````

## Troubleshooting

### Containers Not Starting
``````bash
# View container logs
docker-compose logs postgres
docker-compose logs redis
docker-compose logs rabbitmq

# Restart all containers
docker-compose restart
``````

### Port Conflicts
If ports are already in use, modify `docker-compose.yml`:
``````yaml
ports:
  - "5433:5432"  # Change 5432 to 5433
``````

### Clean Restart
``````bash
# Stop and remove all containers
docker-compose down

# Remove volumes (WARNING: Deletes data)
docker-compose down -v

# Restart fresh
docker-compose up -d
``````

## Integration Points
- **Part 3 (Backend)**: All services connect to these infrastructure components
- **Part 2 (AI)**: Uses Ollama (separate installation)

## Git Workflow
``````bash
git checkout -b part-4-infrastructure
git add .
git commit -m "Add Part 4: Infrastructure & DevOps"
git push origin part-4-infrastructure
``````

## Production Deployment

### Kubernetes Migration
This infrastructure can be migrated to Kubernetes:
- Each service → Deployment
- PostgreSQL → StatefulSet
- Redis → StatefulSet
- RabbitMQ → StatefulSet
- ConfigMaps for environment variables
- Secrets for passwords

### Cloud Deployment Options
- AWS ECS/EKS
- Google Cloud Run/GKE
- Azure Container Instances/AKS
- DigitalOcean Kubernetes
"@

Set-Content -Path "$destRoot\README-PART4.md" -Value $part4Readme

Write-Host "Part 4 folder created successfully!" -ForegroundColor Green
Write-Host "Location: $destRoot" -ForegroundColor Cyan

# Create zip file
Write-Host "Creating zip file..." -ForegroundColor Yellow
$zipPath = "C:\Users\User\Desktop\ESP\group-project-parts\part-4-infrastructure.zip"
Compress-Archive -Path $destRoot -DestinationPath $zipPath -Force

Write-Host "✅ Part 4 zip created: $zipPath" -ForegroundColor Green
