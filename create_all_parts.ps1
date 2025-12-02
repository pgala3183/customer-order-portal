# Master script to create all 4 parts
# This will create zip files for each part of the group project

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Creating Group Project Parts (1-4)   " -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Create output directory
$outputDir = "C:\Users\User\Desktop\ESP\group-project-parts"
New-Item -ItemType Directory -Force -Path $outputDir | Out-Null

# Run each part script
$scriptPath = "C:\Users\User\Desktop\ESP\customer-order-portal"

Write-Host "Creating Part 1: Frontend..." -ForegroundColor Green
& "$scriptPath\create_part1_zip.ps1"
Write-Host ""

Write-Host "Creating Part 2: AI Agents..." -ForegroundColor Green
& "$scriptPath\create_part2_zip.ps1"
Write-Host ""

Write-Host "Creating Part 3: Backend Services..." -ForegroundColor Green
& "$scriptPath\create_part3_zip.ps1"
Write-Host ""

Write-Host "Creating Part 4: Infrastructure..." -ForegroundColor Green
& "$scriptPath\create_part4_zip.ps1"
Write-Host ""

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "✅ ALL PARTS CREATED SUCCESSFULLY!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Zip files location:" -ForegroundColor Yellow
Write-Host "  $outputDir" -ForegroundColor Cyan
Write-Host ""
Write-Host "Files created:" -ForegroundColor Yellow
Get-ChildItem -Path $outputDir -Filter "*.zip" | ForEach-Object {
    $size = [math]::Round($_.Length / 1MB, 2)
    Write-Host "  checkmark $($_.Name) ($size MB)" -ForegroundColor Green
}
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "  1. Distribute zip files to team members" -ForegroundColor White
Write-Host "  2. Each member extracts their part" -ForegroundColor White
Write-Host "  3. Follow README-PARTX.md for setup" -ForegroundColor White
Write-Host "  4. Commit to GitHub using their branch" -ForegroundColor White
Write-Host "  5. Create Pull Requests to merge" -ForegroundColor White
Write-Host ""
