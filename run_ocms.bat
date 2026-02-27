@echo off
echo Starting Online Course Management System (OCMS)...
echo.
echo 1. Starting Backend Server...
start "OCMS Backend" /min python manage.py runserver
echo 2. Opening OCMS Learning Portal...
start "" "frontend\index.html"
echo.
echo Project is running!
echo Backend:  http://127.0.0.1:8000/
echo Admin:    http://127.0.0.1:8000/admin/
echo Frontend: file:///%CD%\frontend\login.html
echo.
echo Login with:
echo Email:    student@ocms.com
echo Password: student123
echo.
pause
