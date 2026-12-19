import os
import secrets
import time
from datetime import timedelta, timezone

# =====================================================================
# KONFIGURASI BOT VIDEO GRATISAN (MODULAR, TANPA MONGODB & PYROGRAM)
# Semua pengaturan grup, link web, durasi, dan auto-hapus ada di sini.
# =====================================================================
BOT_VERSION = "v9-gratis-modular"
ROLE = "gratis"
SESSION_ID = secrets.token_hex(2)
START_TIME_TS = time.time()

# Wajib isi di tab Environment Render (JANGAN tulis token asli di repo public!)
DEFAULT_BOT_TOKEN = "ISI_BOT_TOKEN_GRATIS_DARI_BOTFATHER"
DEFAULT_ADMIN_IDS = "8658916296"

BOT_TOKEN = (os.environ.get("BOT_TOKEN") or DEFAULT_BOT_TOKEN).strip()
BOT_ID = BOT_TOKEN.split(":", 1)[0].strip() if ":" in BOT_TOKEN else "unconfigured"
ADMIN_IDS = [
    int(x.strip())
    for x in (os.environ.get("ADMIN_IDS") or os.environ.get("ADMIN_ID") or DEFAULT_ADMIN_IDS).split(",")
    if x.strip().lstrip("-").isdigit()
]
PRIMARY_ADMIN_ID = ADMIN_IDS[0] if ADMIN_IDS else 0

# Sangat disarankan isi ID channel privat gudang (-100...) & jadikan bot admin di sana
DB_CHANNEL_ID = int((os.environ.get("DB_CHANNEL_ID") or "0").strip())

# Opsional: kunci rahasia tetap agar token lama tetap hidup meski BOT_TOKEN diganti/revoke
TOKEN_SECRET_SOURCE = (
    os.environ.get("TOKEN_SECRET") or f"zonanyaman-gratis-v8:{BOT_TOKEN}"
).strip()

# Opsional: Webhook mode (mengurangi risiko 409 Conflict saat Render redeploy)
USE_WEBHOOK = (os.environ.get("USE_WEBHOOK") or "0").strip().lower() in ("1", "true", "yes")
WEBHOOK_URL = (os.environ.get("WEBHOOK_URL") or "").strip()
WEBHOOK_SECRET = (os.environ.get("WEBHOOK_SECRET") or "").strip()
RENDER_EXTERNAL_URL = (os.environ.get("RENDER_EXTERNAL_URL") or "").strip()

# Opsional: Sinkronisasi MySQL via web_bridge/bot_api.php & link redirect go.php
REMOTE_API_URL = (os.environ.get("REMOTE_API_URL") or "").strip()
REMOTE_API_KEY = (os.environ.get("REMOTE_API_KEY") or "").strip()
REDIRECT_BASE_URL = (os.environ.get("REDIRECT_BASE_URL") or "").strip()  # contoh: https://zonanyaman.web.id/filmku/go.php?c=

# Konten, link web & 7 grup wajib (JANGAN diubah kecuali memang mau update grup/link)
ADMIN_USERNAME = "zonanyamanvip"
WEBSITE_URL = "https://zonanyaman.web.id/filmku/movie.php?slug=hot-vgk-new-enak-banget-d7562"

REQUIRED_GROUPS = [
    {"link": "https://t.me/+fnNxlt3bSJIxNjA9", "name": "Grup 1"},
    {"link": "https://t.me/+LULp3FniwEY1ZmI1", "name": "Asupan 1"},
    {"link": "https://t.me/+3sCKQI_813gwOTA1", "name": "Asupan 2"},
    {"link": "https://t.me/+Syq6cn9VonsyYjk9", "name": "Colay 1"},
    {"link": "https://t.me/+Bm_FgV3H-kY3YzM1", "name": "VGK"},
    {"link": "https://t.me/+s8EQsG6Gke9hMzQ1", "name": "Koleksi"},
    {"link": "https://t.me/+h9ddDZJ2Nx00M2Y1", "name": "Viral"},
]

# Auto-hapus video gratisan setelah 1 jam (3600 detik)
FREE_DELETE_AFTER_SECONDS = int(os.environ.get("FREE_DELETE_AFTER_SECONDS", "3600"))
AUTO_DELETE_CHECK_INTERVAL = 15

# Rentang durasi acak: 40:00 s/d 59:59 (tidak di bawah 40 menit & tidak menyentuh 60 menit)
DURATION_MIN_SECONDS = 40 * 60
DURATION_RANGE_SECONDS = 20 * 60

# Runtime & batas operasional
PORT = int(os.environ.get("PORT", "10000"))
WIB = timezone(timedelta(hours=7))
API_BASE = f"https://api.telegram.org/bot{BOT_TOKEN}"
FILE_BASE = f"https://api.telegram.org/file/bot{BOT_TOKEN}"
STATE_FILE = os.environ.get("STATE_FILE", f"state_gratis_{BOT_ID}.json")

BATCH_SIZE = 20
BATCH_DELAY_SECONDS = 1.5
BROADCAST_DELAY_SECONDS = int(os.environ.get("BROADCAST_DELAY_SECONDS", "30"))
USER_COOLDOWN_SECONDS = 2.0
DEFAULT_AUTO_PROCESS_SECONDS = int(os.environ.get("AUTO_PROCESS_SECONDS", "15"))

VIDEO_EXTENSIONS = (".mp4", ".mkv", ".mov", ".avi", ".webm", ".m4v", ".3gp", ".flv", ".wmv")
KNOWN_COMMANDS = {
    "start", "status", "statusbot", "cek", "antrean", "proses", "reset",
    "auto", "gabung", "pesan", "batalpesan", "backup", "restore", "myid",
}

# Domain kriptografi token (kompatibel penuh dengan token v8 Gratis)
ENC_DOMAIN = b"zn-free-enc-v8:"
MAC_DOMAIN = b"zn-free-mac-v8:"
ROLE_FLAG = 0x00
