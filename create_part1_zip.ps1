# PowerShell script to create Part 1: Frontend Application
# This script COPIES files (doesn't move) to preserve originals

$sourceRoot = "C:\Users\User\Desktop\ESP\customer-order-portal"
$destRoot = "C:\Users\User\Desktop\ESP\group-project-parts\part-1-frontend"

# Create destination directory
New-Item -ItemType Directory -Force -Path $destRoot | Out-Null

Write-Host "Creating Part 1: Frontend Application..." -ForegroundColor Green

# Copy entire frontend folder
Write-Host "Copying frontend folder..." -ForegroundColor Yellow
Copy-Item -Path "$sourceRoot\frontend" -Destination "$destRoot\frontend" -Recurse -Force

# Copy root documentation files
Write-Host "Copying documentation..." -ForegroundColor Yellow
Copy-Item -Path "$sourceRoot\README.md" -Destination "$destRoot\README.md" -Force
Copy-Item -Path "$sourceRoot\QUICK_START.md" -Destination "$destRoot\QUICK_START.md" -Force

# Create Part 1 specific README
$part1Readme = @"
# Part 1: Frontend Application

## Team Member Responsibility
Frontend UI development using React + TypeScript

## What's Included
- Complete React frontend application
- UI components (Dashboard, OrderList, ChatWidget, Layout)
- Vite build configuration
- TailwindCSS styling

## Setup Instructions

### Prerequisites
- Node.js 18+

### Install Dependencies
``````bash
cd frontend
npm install
``````

### Run Development Server
``````bash
npm run dev
``````

Frontend will run on: http://localhost:5173

## Technologies Used
- React 18
- TypeScript
- Vite
- TailwindCSS
- React Query
- Lucide Icons

## API Integration
This frontend connects to backend services at:
- API Gateway: http://localhost:8000

Make sure the backend (Part 3) is running before testing the frontend.

## Files Overview
- `src/components/` - Reusable UI components
- `src/App.tsx` - Main application component
- `src/main.tsx` - Application entry point
- `vite.config.ts` - Build configuration

## Testing
1. Start the dev server
2. Open http://localhost:5173
3. Verify dashboard loads
4. Test chat widget opens/closes

## Git Workflow
``````bash
git checkout -b part-1-frontend
git add .
git commit -m "Add Part 1: Frontend Application"
git push origin part-1-frontend
``````
"@

Set-Content -Path "$destRoot\README-PART1.md" -Value $part1Readme

Write-Host "Part 1 folder created successfully!" -ForegroundColor Green
Write-Host "Location: $destRoot" -ForegroundColor Cyan

# Create zip file
Write-Host "Creating zip file..." -ForegroundColor Yellow
$zipPath = "C:\Users\User\Desktop\ESP\group-project-parts\part-1-frontend.zip"
Compress-Archive -Path $destRoot -DestinationPath $zipPath -Force

Write-Host "✅ Part 1 zip created: $zipPath" -ForegroundColor Green
