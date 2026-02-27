@echo off
set "PROJECT_DIR=%~dp0"
echo ==========================================================
echo    STUDENT LEARNING PORTAL (OLMS) - SHARP PENCIL
echo ==========================================================
echo.
echo  [1] INITIALIZING BACKEND SERVER...
start "OLMS Backend" /min python manage.py runserver
echo.
echo  [2] LAUNCHING PORTAL WEB LINK...
timeout /t 5 /nobreak >nul
start "" "http://127.0.0.1:8000/"
echo.
echo  --------------------------------------------------------
echo    WEB ACCESS LINKS (HTTP):
echo  --------------------------------------------------------
echo    HOME PAGE:    http://127.0.0.1:8000/
echo    LOGIN PAGE:   http://127.0.0.1:8000/login/
echo    PORTAL APP:   http://127.0.0.1:8000/portal/
echo    ADMIN PANEL:  http://127.0.0.1:8000/admin/
echo  --------------------------------------------------------
echo.
echo    LOGIN CREDENTIALS:
echo    Student:  student@ocms.com / student123
echo    Admin:    admin@ocms.com   / admin123
echo.
echo ==========================================================
echo    Press any key to keep the server running...
pause >nul
