@echo off
title Travel Proposal App - Cloudflare Free Tunnel
cd /d "C:\Users\ygr\.gemini\antigravity\scratch\travel_proposal_app"
echo ===================================================
echo   🌐 啟動 Cloudflare 免費外網隧道 (全域全球存取)
echo ===================================================
echo.
echo 正在建立外網安全通道...
echo 成功後請複製畫面上顯示的 https://xxxx.trycloudflare.com 網址
echo 即可在外面使用手機 4G/5G 隨時連入！
echo.
npx @cloudflare/cloudflared tunnel --url http://localhost:5000
pause
