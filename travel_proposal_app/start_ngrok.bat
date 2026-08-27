@echo off
title Travel Proposal App - Ngrok Tunnel
cd /d "C:\Users\ygr\.gemini\antigravity\scratch\travel_proposal_app"
echo ===================================================
echo   🌐 啟動 ngrok 公網連線隧道 (Port 5000)
echo ===================================================
echo.
echo 請確保 python app.py 已在另一個視窗啟動！
echo 啟動後，請複製終端機顯示的 Forwarding https://xxxx.ngrok-free.app 網址
echo 即可在手機瀏覽器開啟使用。
echo.
ngrok http 5000
pause
