@echo off
echo.
echo ========================================================
echo   PRATIBIMB AI - SECURE EVALUATION TUNNEL (Neural-Link)
echo ========================================================
echo.
echo [1] Verifying Tunnel Dependencies...
call npm list -g localtunnel >nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Installing Secure Tunnel module...
    call npm install -g localtunnel
)

echo.
echo [2] Establishing Secure Handshake (Port 8001)...
echo.
echo --------------------------------------------------------
echo   EVALUATION ENDPOINT ACTIVE
echo   COPY THIS URL: https://xxxx.loca.lt
echo   APPEND: /honeypot/message/
echo --------------------------------------------------------
echo.
lt --port 8001
pause
