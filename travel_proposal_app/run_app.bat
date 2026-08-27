@echo off
title Travel Proposal App Server
cd /d "C:\Users\ygr\.gemini\antigravity\scratch\travel_proposal_app"
echo ===================================================
echo   🚀 專業旅遊企劃書生成 APP 啟動中...
echo ===================================================
echo.
python get_ip.py
echo.
python app.py
pause
