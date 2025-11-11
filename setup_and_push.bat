@echo off
echo ========================================
echo   Setup Git Remote and Push
echo ========================================
echo.

echo Enter your GitHub username:
set /p username="Username: "

echo.
echo Enter your repository name:
set /p reponame="Repository name: "

echo.
echo Setting up remote: https://github.com/%username%/%reponame%.git
git remote add origin https://github.com/%username%/%reponame%.git

echo.
echo Verifying remote...
git remote -v

echo.
echo Adding all files...
git add .

echo.
echo Committing...
git commit -m "Add AI chatbot and pre-trained models"

echo.
echo Pushing to GitHub (using master branch)...
git push -u origin master

echo.
echo ========================================
echo   Done! Check your GitHub repository.
echo ========================================
pause
