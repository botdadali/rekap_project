import subprocess
import os
import time

os.chdir(os.path.dirname(__file__))

# Jalankan web.py
subprocess.Popen([".venv\\Scripts\\python", "web.py"], shell=True)
time.sleep(3)

# Jalankan bot.py
subprocess.Popen([".venv\\Scripts\\python", "bot.py"], shell=True)
time.sleep(3)

# Jalankan cf.exe
subprocess.Popen([".\\cf.exe", "tunnel", "--url", "http://localhost:5050"], shell=True)

print("✅ ALL SYSTEMS RUNNING (Hidden)")