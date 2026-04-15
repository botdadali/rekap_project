@echo off

echo 🔥 START SYSTEM...

start cmd /k ".venv\Scripts\activate && python web.py"
timeout /t 5

start cmd /k ".venv\Scripts\activate && python bot.py"
timeout /t 5

start cmd /k ".\cf.exe tunnel --url http://localhost:5050"

echo ✅ RUNNING FULL SYSTEM
pause