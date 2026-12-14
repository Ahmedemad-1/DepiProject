@echo off
setlocal
set "ROOT=%~dp0"
set "CLIENT=%ROOT%client"
set "SERVER=%ROOT%server"
set "VENV_PYTHON=%SERVER%\.venv\Scripts\python.exe"

where node >nul 2>nul
if errorlevel 1 (
    echo Node.js is required. Install Node.js 20 or newer, then run this file again.
    pause
    exit /b 1
)

where npm >nul 2>nul
if errorlevel 1 (
    echo npm was not found. Reinstall Node.js with npm, then run this file again.
    pause
    exit /b 1
)

py -3 -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>nul
if errorlevel 1 (
    echo Python 3 is required. Install Python 3.10 or newer with the Python Launcher, then run this file again.
    pause
    exit /b 1
)

echo Installing frontend dependencies...
cd /d "%CLIENT%"
call npm install
if errorlevel 1 goto setup_failed

echo Preparing the Python environment...
if not exist "%VENV_PYTHON%" py -3 -m venv "%SERVER%\.venv"
if errorlevel 1 goto setup_failed

echo Installing backend dependencies...
"%VENV_PYTHON%" -m pip install -r "%SERVER%\requirements.txt"
if errorlevel 1 goto setup_failed

if not exist "%SERVER%\.env" (
    copy "%SERVER%\.env.example" "%SERVER%\.env" >nul
    if errorlevel 1 goto setup_failed
    "%VENV_PYTHON%" -c "import pathlib, secrets, sys; p = pathlib.Path(sys.argv[1]); text = p.read_text(encoding='utf-8'); p.write_text(text.replace('SECRET_KEY=change-me-to-a-long-random-string', f'SECRET_KEY={secrets.token_urlsafe(48)}', 1), encoding='utf-8')" "%SERVER%\.env"
    if errorlevel 1 goto setup_failed
)
if not exist "%CLIENT%\.env" copy "%CLIENT%\.env.example" "%CLIENT%\.env" >nul
if errorlevel 1 goto setup_failed

echo Starting the backend and website...
echo FastAPI will use the configured database and create any missing tables.
echo The launcher will not import or overwrite data from server\mock\db.json.
set "VITE_API_MODE=real"
set "VITE_API_URL=http://localhost:8000"
start "VELORA Backend" cmd /k "cd /d ""%SERVER%"" && ""%VENV_PYTHON%"" -m uvicorn app.main:app --reload"
start "VELORA Website" cmd /k "cd /d ""%CLIENT%"" && npm run dev"

echo Waiting for the servers to start...
timeout /t 6 /nobreak >nul

echo Opening the VELORA website...
start "" "http://localhost:5173/"
exit /b 0

:setup_failed
echo Setup failed. Read the error above, fix it, and run this file again.
pause
exit /b 1
