@echo off
echo --- Auto-Syncing to GitHub ---
git add .
set /p commit_msg="Enter commit message (Press Enter for 'Update'): "
if "%commit_msg%"=="" set commit_msg=Update
git commit -m "%commit_msg%"
git push
echo.
echo --- Done! Changes are now on GitHub. ---
pause
