@echo off
REM Simple batch script to create project parts using Python

echo ========================================
echo   Creating Group Project Parts (1-4)
echo ========================================
echo.

REM Create output directory
if not exist "C:\Users\User\Desktop\ESP\group-project-parts" mkdir "C:\Users\User\Desktop\ESP\group-project-parts"

echo Creating parts using Python...
python create_parts_python.py

echo.
echo ========================================
echo DONE! Check C:\Users\User\Desktop\ESP\group-project-parts
echo ========================================
pause
