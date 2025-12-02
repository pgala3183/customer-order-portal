"""
Python script to create 4 project parts as zip files
This copies files (doesn't move) to preserve originals
"""

import os
import shutil
from pathlib import Path
import zipfile

# Paths
SOURCE_ROOT = Path(r"C:\Users\User\Desktop\ESP\customer-order-portal")
OUTPUT_ROOT = Path(r"C:\Users\User\Desktop\ESP\group-project-parts")

# Create output directory
OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)

def create_zip(folder_path, zip_name):
    """Create a zip file from a folder"""
    zip_path = OUTPUT_ROOT / zip_name
    print(f"  Creating {zip_name}...")
    
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(folder_path):
            for file in files:
                file_path = Path(root) / file
                arcname = file_path.relative_to(folder_path.parent)
                zipf.write(file_path, arcname)
    
    size_mb = zip_path.stat().st_size / (1024 * 1024)
    print(f"    ✓ Created {zip_name} ({size_mb:.2f} MB)")
    return zip_path

def copy_directory(src, dst):
    """Copy directory recursively"""
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst)

def create_part1():
    """Part 1: Frontend Application"""
    print("\n[Part 1: Frontend Application]")
    
    part_dir = OUTPUT_ROOT / "part-1-frontend"
    part_dir.mkdir(exist_ok=True)
    
    # Copy frontend
    print("  Copying frontend...")
    copy_directory(SOURCE_ROOT / "frontend", part_dir / "frontend")
    
    # Copy docs
    shutil.copy(SOURCE_ROOT / "README.md", part_dir / "README.md")
    if (SOURCE_ROOT / "QUICK_START.md").exists():
        shutil.copy(SOURCE_ROOT / "QUICK_START.md", part_dir / "QUICK_START.md")
    
    # Create README
    readme = """# Part 1: Frontend Application

## Team Member: Frontend Developer

### What's Included
- Complete React + TypeScript frontend
- Dashboard, OrderList, ChatWidget components
- Vite build configuration

### Setup
```bash
cd frontend
npm install
npm run dev
```

Frontend runs on: http://localhost:5173

### Git Workflow
```bash
git checkout -b part-1-frontend
git add .
git commit -m "Add Part 1: Frontend"
git push origin part-1-frontend
```
"""
    (part_dir / "README-PART1.md").write_text(readme)
    
    return create_zip(part_dir, "part-1-frontend.zip")

def create_part2():
    """Part 2: AI Multi-Agent System"""
    print("\n[Part 2: AI Multi-Agent System]")
    
    part_dir = OUTPUT_ROOT / "part-2-ai-agents"
    part_dir.mkdir(exist_ok=True)
    
    # Copy agents
    print("  Copying agents...")
    copy_directory(SOURCE_ROOT / "backend" / "agents", part_dir / "backend" / "agents")
    
    # Copy test files
    test_dir = part_dir / "tests"
    test_dir.mkdir(exist_ok=True)
    for test_file in ["test_agents.py", "test_single_agent.py", "demo_agents.py"]:
        if (SOURCE_ROOT / test_file).exists():
            shutil.copy(SOURCE_ROOT / test_file, test_dir / test_file)
    
    # Copy requirements
    shutil.copy(SOURCE_ROOT / "requirements.txt", part_dir / "requirements.txt")
    
    # Create README
    readme = """# Part 2: AI Multi-Agent System

## Team Member: AI/ML Developer

### What's Included
- 7 specialized AI agents
- Orchestrator with routing logic
- Agent tools for API integration

### Setup
```bash
pip install -r requirements.txt
ollama pull llama3.2:1b
```

### Agents
1. Orchestrator - Routes queries
2. Order - Handles orders
3. Returns - Processes returns
4. Inventory - Stock checking
5. Fraud - Security
6. Salesforce - CRM
7. Escalation - Manager requests

### Git Workflow
```bash
git checkout -b part-2-ai-agents
git add .
git commit -m "Add Part 2: AI Agents"
git push origin part-2-ai-agents
```
"""
    (part_dir / "README-PART2.md").write_text(readme)
    
    return create_zip(part_dir, "part-2-ai-agents.zip")

def create_part3():
    """Part 3: Core Backend Services"""
    print("\n[Part 3: Core Backend Services]")
    
    part_dir = OUTPUT_ROOT / "part-3-backend-services"
    part_dir.mkdir(exist_ok=True)
    
    # Copy services
    print("  Copying backend services...")
    copy_directory(SOURCE_ROOT / "backend" / "services", part_dir / "backend" / "services")
    
    # Copy shared
    print("  Copying shared modules...")
    copy_directory(SOURCE_ROOT / "backend" / "shared", part_dir / "backend" / "shared")
    
    # Copy requirements
    shutil.copy(SOURCE_ROOT / "requirements.txt", part_dir / "requirements.txt")
    
    # Create README
    readme = """# Part 3: Core Backend Services

## Team Member: Backend Developer

### What's Included
- 9 FastAPI microservices
- API Gateway
- Database models & CRUD
- Shared utilities

### Services
1. Gateway (8000) - API routing
2. Order (8001) - Orders
3. Returns (8002) - Returns
4. Inventory (8003) - Stock
5. Customer (8004) - Customers
6. Chatbot (8005) - Chat
7. Salesforce (8006) - CRM
8. Notification (8007) - Emails/SMS
9. Analytics (8008) - Reports

### Setup
```bash
pip install -r requirements.txt
python run_services.py
```

### Git Workflow
```bash
git checkout -b part-3-backend-services
git add .
git commit -m "Add Part 3: Backend Services"
git push origin part-3-backend-services
```
"""
    (part_dir / "README-PART3.md").write_text(readme)
    
    return create_zip(part_dir, "part-3-backend-services.zip")

def create_part4():
    """Part 4: Infrastructure & DevOps"""
    print("\n[Part 4: Infrastructure & DevOps]")
    
    part_dir = OUTPUT_ROOT / "part-4-infrastructure"
    part_dir.mkdir(exist_ok=True)
    
    # Copy infrastructure
    print("  Copying infrastructure...")
    copy_directory(SOURCE_ROOT / "infrastructure", part_dir / "infrastructure")
    
    # Copy config files
    for file in [".env", ".gitignore", "requirements.txt", "README.md", "QUICK_START.md"]:
        if (SOURCE_ROOT / file).exists():
            shutil.copy(SOURCE_ROOT / file, part_dir / file)
    
    # Copy scripts
    for file in ["run_services.py", "seed_database.py", "start_services.ps1", "stop_services.ps1"]:
        if (SOURCE_ROOT / file).exists():
            shutil.copy(SOURCE_ROOT / file, part_dir / file)
    
    # Create README
    readme = """# Part 4: Infrastructure & DevOps

## Team Member: DevOps Engineer

### What's Included
- Docker Compose setup
- PostgreSQL, Redis, RabbitMQ
- Prometheus + Grafana monitoring
- Service orchestration scripts

### Setup
```bash
# Start infrastructure
cd infrastructure
docker-compose up -d

# Verify
docker-compose ps
```

### Access
- RabbitMQ: http://localhost:15672 (user/password)
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000 (admin/admin)

### Git Workflow
```bash
git checkout -b part-4-infrastructure
git add .
git commit -m "Add Part 4: Infrastructure"
git push origin part-4-infrastructure
```
"""
    (part_dir / "README-PART4.md").write_text(readme)
    
    return create_zip(part_dir, "part-4-infrastructure.zip")

if __name__ == "__main__":
    print("Creating all 4 parts...")
    print(f"Source: {SOURCE_ROOT}")
    print(f"Output: {OUTPUT_ROOT}")
    
    try:
        zips = []
        zips.append(create_part1())
        zips.append(create_part2())
        zips.append(create_part3())
        zips.append(create_part4())
        
        print("\n" + "="*50)
        print("✓ ALL PARTS CREATED SUCCESSFULLY!")
        print("="*50)
        print(f"\nLocation: {OUTPUT_ROOT}")
        print("\nFiles created:")
        for zip_file in zips:
            size_mb = zip_file.stat().st_size / (1024 * 1024)
            print(f"  ✓ {zip_file.name} ({size_mb:.2f} MB)")
        
        print("\nNext steps:")
        print("  1. Distribute zip files to team members")
        print("  2. Each member extracts their part")
        print("  3. Follow README-PARTX.md for setup")
        print("  4. Commit using their branch")
        
    except Exception as e:
        print(f"\nERROR: {e}")
        import traceback
        traceback.print_exc()
