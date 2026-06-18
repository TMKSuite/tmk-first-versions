import subprocess
import os
import sys
import threading
import time
from plyer import notification

# === USTAWIENIE AppUserModelID NA WINDOWSIE ===
if sys.platform == "win32":
    import ctypes
    appid = u"torekmarketkiller.bot"
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(appid)

# === KONFIGURACJA ===
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FASTAPI_SCRIPT = "BotServer.py"  # zmień jeśli masz inny plik
NGROK_AUTH_TOKEN = "2vxaaJebhA4Y2b4Akq2ZQR2tsJz_3XuLFJ8Bb3FPqPoeDmVR3"  # wstaw swój token
NGROK_DOMAIN = "happy-obliging-coral.ngrok-free.app"  # wstaw swoją domenę

# === POWIADOMIENIA ===
def show_notification(title, message):
    try:
        notification.notify(
            title=title,
            message=message,
            app_name="TorekMarketKiller",
            timeout=5
        )
    except Exception as e:
        # Ignoruj błąd cicho, żeby nie wywalało exe
        pass

# === POMOCNICZE ===
def get_creationflags():
    if sys.platform == "win32":
        return subprocess.CREATE_NO_WINDOW
    return 0

# === FASTAPI ===
def start_fastapi():
    global fastapi_process
    os.chdir(BASE_DIR)
    fastapi_process = subprocess.Popen(
        ["python", FASTAPI_SCRIPT],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        creationflags=get_creationflags()
    )
    show_notification("TorekMarketKiller", "FastAPI odpalony!")

# === NGROK ===
def start_ngrok():
    global ngrok_process
    os.chdir(BASE_DIR)
    ngrok_process = subprocess.Popen(
        [
            "ngrok-asgi",
            "uvicorn",
            "BotServer:app",
            "--port", "80",
            "--authtoken", NGROK_AUTH_TOKEN,
            "--domain", NGROK_DOMAIN
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        creationflags=get_creationflags()
    )
    show_notification("TorekMarketKiller", "ngrok odpalony!")

# === GŁÓWNY START ===
if __name__ == "__main__":
    try:
        threading.Thread(target=start_fastapi, daemon=True).start()
        time.sleep(2)  # chwila przerwy
        threading.Thread(target=start_ngrok, daemon=True).start()
        show_notification("TorekMarketKiller", "Bot wystartował poprawnie.")
        while True:
            time.sleep(60)
    except KeyboardInterrupt:
        if fastapi_process:
            fastapi_process.terminate()
        if ngrok_process:
            ngrok_process.terminate()
