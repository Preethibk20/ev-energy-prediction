@echo off
echo ========================================
echo   Push Changes to GitHub
echo ========================================
echo.

echo Step 1: Checking status...
git status
echo.

echo Step 2: Adding all changes...
git add .
echo.

echo Step 3: Enter commit message (or press Enter for default):
set /p commit_msg="Commit message: "

if "%commit_msg%"=="" (
    set commit_msg=Update: Add AI chatbot and pre-trained models
)

echo.
echo Committing with message: %commit_msg%
git commit -m "%commit_msg%"
echo.

echo Step 4: Pushing to GitHub...
git push origin main
echo.

if %errorlevel% neq 0 (
    echo.
    echo Push failed! Trying to pull first...
    git pull origin main
    echo.
    echo Now pushing again...
    git push origin main
)

echo.
echo ========================================
echo   Done! Check GitHub to verify.
echo ========================================
pause
