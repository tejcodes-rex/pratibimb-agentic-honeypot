@echo off
title PRATIBIMB AI: ULTIMATE DEMO LAUNCHER
echo ========================================================
echo        PRATIBIMB AI: NEURAL SOC ENGINE STARTING
echo ========================================================
echo.

:: 1. START BACKEND
echo [1/3] Launching Cognitive Brain (Backend)...
start "PRATIBIMB_BACKEND" cmd /k "python main.py"
timeout /t 5

:: 2. START DASHBOARD
echo [2/3] Launching Neural Dashboard (UI)...
start "PRATIBIMB_DASHBOARD" cmd /k "streamlit run dashboard.py"
timeout /t 5

:: 3. START TUNNEL (OPTIONAL BUT RECOMMENDED)
echo [3/3] Launching External Gateway (Tunnel)...
start "PRATIBIMB_TUNNEL" cmd /k ".\PRATIBIMB_DEMO_TUNNEL.bat"

echo.
echo ========================================================
echo        SYSTEM LIVE! READY FOR THREAT SIMULATION
echo ========================================================
echo.
echo Step 4: Run the Simulation in this window:
echo python tests/trigger_phishing_demo.py
echo.
pause
