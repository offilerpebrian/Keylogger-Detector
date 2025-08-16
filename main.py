import psutil
import os

SUSPICIOUS_PROCESSES = ["keylogger", "logger", "spy", "recorder"]
WATCH_FOLDER = "C:/Users/Public"

def scan_processes():
    print("🔍 Memindai proses yang berjalan...")
    found = False
    for proc in psutil.process_iter(['pid', 'name']):
        try:
            name = proc.info['name'].lower()
            for bad in SUSPICIOUS_PROCESSES:
                if bad in name:
                    print(f"⚠ Proses mencurigakan ditemukan: {name} (PID {proc.info['pid']})")
                    found = True
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    if not found:
        print("✅ Tidak ada proses mencurigakan.")

def scan_logs():
    print(f"\n📂 Memindai file di folder: {WATCH_FOLDER}")
    found = False
    for root, _, files in os.walk(WATCH_FOLDER):
        for f in files:
            path = os.path.join(root, f)
            try:
                size = os.path.getsize(path)
                if f.endswith(".txt") and size > 1000:
                    print(f"⚠ File mencurigakan: {path} (size: {size} bytes)")
                    found = True
            except Exception:
                continue
    if not found:
        print("✅ Tidak ada file log mencurigakan.")

if __name__ == "__main__":
    scan_processes()
    scan_logs()
    print("\n🔒 Pemindaian selesai.")
