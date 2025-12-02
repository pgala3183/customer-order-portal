"""
FASTER Python script to create 4 project parts - EXCLUDES node_modules
"""

import os
import shutil
from pathlib import Path
import zipfile

SOURCE_ROOT = Path(r"C:\Users\User\Desktop\ESP\customer-order-portal")
OUTPUT_ROOT = Path(r"C:\Users\User\Desktop\ESP\group-project-parts")

OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)

def should_ignore(path, names):
    """Ignore node_modules, __pycache__, .venv"""
    ignore = set()
    if 'node_modules' in names:
        ignore.add('node_modules')
    if '__pycache__' in names:
        ignore.add('__pycache__')
    if '.venv' in names:
        ignore.add('.venv')
    if '.git' in names:
        ignore.add('.git')
    return ignore

def create_zip(folder_path, zip_name):
    """Create a zip file from a folder"""
    zip_path = OUTPUT_ROOT / zip_name
    print(f"  Creating {zip_name}...")
    
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(folder_path):
            # Skip ignored directories
            if 'node_modules' in root or '__pycache__' in root or '.venv' in root:
                continue
            
            for file in files:
                file_path = Path(root) / file
                arcname = file_path.relative_to(folder_path.parent)
                zipf.write(file_path, arcname)
    
    size_mb = zip_path.stat().st_size / (1024 * 1024)
    print(f"    ✓ {zip_name} ({size_mb:.2f} MB)")
    return zip_path

print("Creating project parts (excluding node_modules, .venv, __pycache__)...")
print(f"Source: {SOURCE_ROOT}")
print(f"Output: {OUTPUT_ROOT}\n")

try:
    zips = []
    
    # Part 1: Frontend
    print("[Part 1: Frontend]")
    part1 = OUTPUT_ROOT / "part-1-frontend"
    part1.mkdir(exist_ok=True)
    print("  Copying frontend (without node_modules)...")
    shutil.copytree(SOURCE_ROOT / "frontend", part1 / "frontend", 
                   ignore=should_ignore, dirs_exist_ok=True)
    shutil.copy(SOURCE_ROOT / "README.md", part1 / "README.md")
    (part1 / "README-PART1.md").write_text("""# Part 1: Frontend

Run `npm install` in frontend folder to install dependencies.
Then `npm run dev` to start.""")
    zips.append(create_zip(part1, "part-1-frontend.zip"))
    
    # Part 2: AI Agents
    print("\n[Part 2: AI Agents]")
    part2 = OUTPUT_ROOT / "part-2-ai-agents"
    part2.mkdir(exist_ok=True)
    print("  Copying agents...")
    shutil.copytree(SOURCE_ROOT / "backend" / "agents", part2 / "backend" / "agents",
                   ignore=should_ignore, dirs_exist_ok=True)
    shutil.copy(SOURCE_ROOT / "requirements.txt", part2 / "requirements.txt")
    (part2 / "README-PART2.md").write_text("""# Part 2: AI Agents

Install: `pip install -r requirements.txt`
Requires: `ollama pull llama3.2:1b`""")
    zips.append(create_zip(part2, "part-2-ai-agents.zip"))
    
    # Part 3: Backend Services
    print("\n[Part 3: Backend Services]")
    part3 = OUTPUT_ROOT / "part-3-backend-services"
    part3.mkdir(exist_ok=True)
    print("  Copying services...")
    shutil.copytree(SOURCE_ROOT / "backend" / "services", part3 / "backend" / "services",
                   ignore=should_ignore, dirs_exist_ok=True)
    print("  Copying shared...")
    shutil.copytree(SOURCE_ROOT / "backend" / "shared", part3 / "backend" / "shared",
                   ignore=should_ignore, dirs_exist_ok=True)
    shutil.copy(SOURCE_ROOT / "requirements.txt", part3 / "requirements.txt")
    (part3 / "README-PART3.md").write_text("""# Part 3: Backend Services

9 FastAPI microservices.
Install: `pip install -r requirements.txt`
Run: `python run_services.py`""")
    zips.append(create_zip(part3, "part-3-backend-services.zip"))
    
    # Part 4: Infrastructure
    print("\n[Part 4: Infrastructure]")
    part4 = OUTPUT_ROOT / "part-4-infrastructure"
    part4.mkdir(exist_ok=True)
    print("  Copying infrastructure...")
    shutil.copytree(SOURCE_ROOT / "infrastructure", part4 / "infrastructure",
                   dirs_exist_ok=True)
    for file in [".env", ".gitignore", "requirements.txt", "README.md", 
                 "run_services.py", "seed_database.py"]:
        if (SOURCE_ROOT / file).exists():
            shutil.copy(SOURCE_ROOT / file, part4 / file)
    (part4 / "README-PART4.md").write_text("""# Part 4: Infrastructure

Docker Compose setup for PostgreSQL, Redis, RabbitMQ.
Run: `cd infrastructure && docker-compose up -d`""")
    zips.append(create_zip(part4, "part-4-infrastructure.zip"))
    
    print("\n" + "="*60)
    print("✓ SUCCESS! All 4 parts created")
    print("="*60)
    print(f"\nLocation: {OUTPUT_ROOT}\n")
    print("Zip files:")
    for z in zips:
        size_mb = z.stat().st_size / (1024 * 1024)
        print(f"  ✓ {z.name} - {size_mb:.2f} MB")
    
    print("\nNOTE: node_modules excluded - team members run 'npm install'")
    print("\nNext: Distribute these zip files to your 4 team members!")
    
except Exception as e:
    print(f"\nERROR: {e}")
    import traceback
    traceback.print_exc()
