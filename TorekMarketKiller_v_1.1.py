# === AUTOMATYCZNA INSTALACJA WYMAGANYCH BIBLIOTEK ===
import subprocess
import sys

def install_libraries():
    required_libraries = [
        "requests",
        "plyer",
        "Pillow",
        "pystray",
        "ngrok",
        "pyngrok"
    ]

    missing_libraries = []

    for lib in required_libraries:
        try:
            __import__(lib if lib != "Pillow" else "PIL")
        except ImportError:
            missing_libraries.append(lib)

    if missing_libraries:
        print(f"🔧 Brakuje bibliotek: {', '.join(missing_libraries)}. Instalowanie...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", *missing_libraries])
            print("✅ Wszystkie biblioteki zostały zainstalowane.")
        except subprocess.CalledProcessError as e:
            print(f"❌ Błąd podczas instalacji: {e}")
            sys.exit(1)
    else:
        print("✅ Wszystkie wymagane biblioteki są już zainstalowane.")

install_libraries()


# === RESZTA TWOJEGO KODU ===
import os
import threading
import time
import socket
import requests
from plyer import notification
from PIL import Image
import pystray
import logging
from logging.handlers import RotatingFileHandler
import ctypes

# === USTAWIENIE AppUserModelID NA WINDOWSIE ===
if sys.platform == "win32":
    appid = u"torekmarketkiller.bot"
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(appid)

# === KONFIGURACJA ===
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FASTAPI_SCRIPT = "BotServer.py"
NGROK_AUTH_TOKEN = "2vxaaJebhA4Y2b4Akq2ZQR2tsJz_3XuLFJ8Bb3FPqPoeDmVR3"
NGROK_DOMAIN = "happy-obliging-coral.ngrok-free.app"
ICON_PATH = r"C:\\Users\\krych\\Desktop\\FOREX\\TRADING BOT\\Iconka-Meow-Cat-fish.ico"
WEBHOOK_URL = f"https://{NGROK_DOMAIN}/webhook-test"
LOG_FILE = os.path.join(BASE_DIR, "bot.log")

# === KONFIGURACJA LOGGERA ===
logger = logging.getLogger("TorekMarketKiller")
logger.setLevel(logging.INFO)

console_handler = logging.StreamHandler(sys.stdout)
console_handler.setLevel(logging.INFO)
console_formatter = logging.Formatter('[%(asctime)s] %(message)s', "%Y-%m-%d %H:%M:%S")
console_handler.setFormatter(console_formatter)

file_handler = RotatingFileHandler(LOG_FILE, maxBytes=5*1024*1024, backupCount=50, encoding="utf-8")
file_handler.setLevel(logging.INFO)
file_formatter = logging.Formatter('[%(asctime)s] %(message)s', "%Y-%m-%d %H:%M:%S")
file_handler.setFormatter(file_formatter)

logger.addHandler(console_handler)
logger.addHandler(file_handler)

# === GLOBALNE PROCESY ===
fastapi_process = None
ngrok_process = None
webhook_monitor_thread = None
monitoring_active = False
monitoring_message_shown = False

# === FUNKCJE POMOCNICZE ===
def get_creationflags():
    if sys.platform == "win32":
        return subprocess.CREATE_NO_WINDOW
    return 0

def log_event(message):
    logger.info(message)

def show_notification(title, message):
    try:
        notification.notify(
            title=title,
            message=message,
            app_name="TorekMarketKiller",
            timeout=5
        )
    except Exception:
        pass

def check_internet_connection():
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=5)
        return True
    except OSError:
        return False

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

def stop_fastapi():
    global fastapi_process
    if fastapi_process:
        fastapi_process.terminate()
        fastapi_process = None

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

def stop_ngrok():
    global ngrok_process
    if ngrok_process:
        ngrok_process.terminate()
        ngrok_process = None

# === MONITORING TUNELU ===
def monitor_webhook():
    global monitoring_active, monitoring_message_shown
    while monitoring_active:
        if not check_internet_connection():
            time.sleep(10)
            continue

        try:
            response = requests.post(
                WEBHOOK_URL,
                json={"test": "ok"},
                timeout=5
            )
            if response.status_code == 200:
                if not monitoring_message_shown:
                    log_event("✅ Webhook działa poprawnie.")
                    monitoring_message_shown = True
            else:
                log_event(f"❗ Webhook zwrócił błąd: {response.status_code}")
                time.sleep(10)
                reset_bot()
        except requests.exceptions.RequestException:
            log_event("❗ Webhook nie odpowiada. Restart.")
            time.sleep(10)
            reset_bot()
        time.sleep(45)

def start_webhook_monitoring():
    global webhook_monitor_thread, monitoring_active, monitoring_message_shown
    monitoring_active = True
    monitoring_message_shown = False
    webhook_monitor_thread = threading.Thread(target=monitor_webhook, daemon=True)
    webhook_monitor_thread.start()

def stop_webhook_monitoring():
    global monitoring_active
    monitoring_active = False

# === START CAŁEGO BOTA ===
def start_bot():
    log_event("🚀 Start bota rozpoczęty.")
    show_notification("TorekMarketKiller", "Uruchamianie Bota")

    start_fastapi()
    time.sleep(4)

    start_ngrok()
    time.sleep(6)

    try:
        response = requests.post(WEBHOOK_URL, json={"test": "ok"}, timeout=5)
        if response.status_code != 200:
            log_event(f"⚠️ Webhook zwrócił błąd: {response.status_code}")
            time.sleep(10)
            reset_bot()
            return
    except requests.exceptions.RequestException:
        log_event("❌ Nie udało się połączyć z webhookiem. Restart.")
        time.sleep(10)
        reset_bot()
        return

    log_event("✅ Bot w pełni uruchomiony.")
    show_notification("TorekMarketKiller", "Bot w pełni uruchomiony!")
    start_webhook_monitoring()

# === RESET BOTA ===
def reset_bot():
    log_event("🔄 Restart bota zainicjowany.")
    show_notification("TorekMarketKiller", "Restartowanie bota...")
    stop_webhook_monitoring()
    stop_ngrok()
    stop_fastapi()
    time.sleep(2)
    start_bot()

# === STOP CAŁEGO BOTA ===
def stop_bot():
    stop_webhook_monitoring()
    stop_ngrok()
    stop_fastapi()

# === MONITOR INTERNETU ===
def monitor_internet():
    online = check_internet_connection()

    if online:
        log_event("🌐 STATUS: ONLINE")
        start_bot()
    else:
        log_event("📴 STATUS: OFFLINE — Brak internetu. Oczekiwanie...")
        show_notification("TorekMarketKiller", "Brak internetu. Oczekiwanie...")

    while True:
        time.sleep(10)
        current_status = check_internet_connection()

        if current_status and not online:
            log_event("🔌 Internet przywrócony.")
            show_notification("TorekMarketKiller", "Połączenie przywrócone! Sprawdzanie procesów...")

            if fastapi_process is None or ngrok_process is None:
                log_event("Procesy nie działają — uruchamiam bota.")
                start_bot()
            else:
                log_event("Procesy już działają — pomijam restart.")

            online = True

        elif not current_status and online:
            log_event("📴 Internet utracony. Zatrzymuję bota.")
            show_notification("TorekMarketKiller", "Brak internetu! Bot zatrzymany.")
            stop_bot()
            online = False

# === RĘCZNY RESTART BOTA ===
def manual_restart():
    if not check_internet_connection():
        log_event("❌ Brak internetu. Niemożliwe jest ręczne zrestartowanie bota.")
        show_notification("TorekMarketKiller", "Brak internetu. Czekam na połączenie...")
        return

    show_notification("TorekMarketKiller", "Restartowanie bota...")
    reset_bot()

# === GŁÓWNA FUNKCJA ===
def main():
    log_event("📦 Aplikacja uruchomiona.")
    threading.Thread(target=monitor_internet, daemon=True).start()

    if os.path.exists(ICON_PATH):
        icon_image = Image.open(ICON_PATH)
        menu = pystray.Menu(
            pystray.MenuItem('Wyjdź', lambda icon, item: exit_app()),
            pystray.MenuItem('Restart bota', lambda icon, item: manual_restart())
        )
        icon = pystray.Icon("TorekMarketKiller", icon_image, "TorekMarketKiller", menu)
        icon.run()
    else:
        while True:
            time.sleep(1)

def exit_app():
    stop_bot()
    log_event("⛔ Aplikacja zamknięta przez użytkownika.")
    os._exit(0)

if __name__ == "__main__":
    main()
