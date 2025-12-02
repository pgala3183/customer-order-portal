"""
Quick script to create 4 project parts - excludes node_modules/.venv for speed
Team members will run 'npm install' and 'pip install -r requirements.txt'
"""

import os
import shutil
from pathlib import Path
import zipfile

SOURCE = Path(r"C:\Users\User\Desktop\ESP\customer-order-portal")
OUTPUT = Path(r"C:\Users\User\Desktop\ESP\group-project-parts")

# Clean and create output directory
if OUTPUT.exists():
    shutil.rmtree(OUTPUT)
OUTPUT.mkdir(parents=True)

def ignore_patterns(path, names):
    """Skip large folders"""
    ignore = {'node_modules', '__pycache__', '.venv', '.git', '.pytest_cache'}
    return ignore.intersection(names)

def create_zip(src_folder, zip_name):
    """Create zip file"""
    zip_path = OUTPUT / zip_name
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(src_folder):
            if any(x in root for x in ['node_modules', '__pycache__', '.venv', '.git']):
                continue
            for file in files:
                file_path = Path(root) / file
                arc_name = file_path.relative_to(src_folder.parent)
                zf.write(file_path, arc_name)
    size = zip_path.stat().st_size / (1024 * 1024)
    print(f"  ✓ {zip_name} ({size:.1f} MB)")
    return zip_path

print("="*60)
print("Creating 4 Project Parts (Fast Mode)")
print("="*60)
print(f"Source: {SOURCE}")
print(f"Output: {OUTPUT}\n")

# PART 1: Frontend
print("[1/4] Frontend...")
p1 = OUTPUT / "part-1-frontend"
p1.mkdir()
shutil.copytree(SOURCE / "frontend", p1 / "frontend", ignore=ignore_patterns)
shutil.copy(SOURCE / "README.md", p1)
(p1 / "README-PART1.md").write_text("# Part 1: Frontend\nRun: cd frontend && npm install && npm run dev")
z1 = create_zip(p1, "part-1-frontend.zip")

# PART 2: AI Agents
print("[2/4] AI Agents...")
p2 = OUTPUT / "part-2-ai-agents"
p2.mkdir()
shutil.copytree(SOURCE / "backend" / "agents", p2 / "backend" / "agents", ignore=ignore_patterns)
shutil.copy(SOURCE / "requirements.txt", p2)
(p2 / "README-PART2.md").write_text("# Part 2: AI Agents\nRun: pip install -r requirements.txt")
z2 = create_zip(p2, "part-2-ai-agents.zip")

# PART 3: Backend Services
print("[3/4] Backend Services...")
p3 = OUTPUT / "part-3-backend-services"
p3.mkdir()
shutil.copytree(SOURCE / "backend" / "services", p3 / "backend" / "services", ignore=ignore_patterns)
shutil.copytree(SOURCE / "backend" / "shared", p3 / "backend" / "shared", ignore=ignore_patterns)
shutil.copy(SOURCE / "requirements.txt", p3)
if (SOURCE / "run_services.py").exists():
    shutil.copy(SOURCE / "run_services.py", p3)
(p3 / "README-PART3.md").write_text("# Part 3: Backend\nRun: pip install -r requirements.txt")
z3 = create_zip(p3, "part-3-backend-services.zip")

# PART 4: Infrastructure
print("[4/4] Infrastructure...")
p4 = OUTPUT / "part-4-infrastructure"
p4.mkdir()
shutil.copytree(SOURCE / "infrastructure", p4 / "infrastructure")
for f in [".env", ".gitignore", "requirements.txt", "README.md", "run_services.py", "seed_database.py"]:
    if (SOURCE / f).exists():
        shutil.copy(SOURCE / f, p4)
(p4 / "README-PART4.md").write_text("# Part 4: Infrastructure\nRun: cd infrastructure && docker-compose up -d")
z4 = create_zip(p4, "part-4-infrastructure.zip")

print("\n" + "="*60)
print("✓ SUCCESS! All 4 parts created")
print("="*60)
print(f"\nLocation: {OUTPUT}\n")
print("Zip Files:")
for z in [z1, z2, z3, z4]:
    print(f"  {z.name}")
print("\nNOTE: node_modules/.venv excluded - team members run install commands")
print("Ready to distribute to your 4 team members!")
