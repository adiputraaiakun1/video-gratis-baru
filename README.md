# Bot Video Gratisan (Modular v9)

Repo mandiri khusus **Bot Video Gratisan** — tanpa MongoDB dan tanpa Pyrogram. Cukup `requests`, `certifi`, dan Python 3.12 (`.python-version` sudah dikunci).

## Struktur File
- `bot.py` — Entrypoint HTTP keep-alive (`/health`), dual mode **Polling** atau **Webhook**.
- `config.py` — Pusat pengaturan **7 grup wajib**, link web, durasi acak `40:00–59:59`, auto-hapus 1 jam, & env vars.
- `tokens.py` — Generator & validator token acak 36 karakter (`HMAC-SHA256`, terkunci khusus Gratisan).
- `tg_api.py` — Wrapper Bot API dengan session pool, retry `429 FloodWait`, `deleteMessage`, & error handling.
- `storage.py` — Penyimpanan JSON lokal atomik + sinkron opsional ke MySQL (`web_bridge/bot_api.php`).
- `handlers.py` — Gate 7 grup, auto-hapus 1 jam, antrean upload/forward, auto-proses, batch 20 link, export `.txt`, broadcast `/pesan`.
- `render.yaml` & `Procfile` — Blueprint deploy Render / VPS.
- `.github/workflows/ci.yml` — Cek sintaks & unit test otomatis tiap push ke GitHub.
- `web_bridge/` — Opsional: API PHP + MySQL (`schema.sql`, `bot_api.php`, `go.php`, `db_config.example.php`).

## Langkah Deploy Cepat (GitHub -> Render)
1. Upload semua isi repo ini ke **1 repo GitHub baru** (disarankan *private*).
2. Di Render: **New → Web Service** (atau gunakan Blueprint `render.yaml`).
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python bot.py`
   - Health Check Path: `/health`
3. Isi **Environment Variables** di Render:
   - `BOT_TOKEN` = token Bot Gratisan dari `@BotFather`
   - `ADMIN_IDS` = `8658916296` (tambah koma jika lebih dari 1 admin)
   - `DB_CHANNEL_ID` *(sangat disarankan)* = ID channel privat gudang `-100...` (jadikan bot & bot cadangan admin di sana)
   - `TOKEN_SECRET` *(sangat disarankan)* = string acak tetap supaya link lama tetap valid jika `BOT_TOKEN` suatu saat di-revoke
   - `FREE_DELETE_AFTER_SECONDS` = `3600` (1 jam)
   - `USE_WEBHOOK` = `0` (polling default) atau `1` (webhook otomatis pakai URL Render, lebih tahan `409 Conflict` saat redeploy)
4. Opsional (biar data user & jadwal auto-hapus 1 jam tidak hilang saat redeploy + link tidak terikat username bot):
   - Import `web_bridge/schema.sql` ke MySQL hosting (`zonanyaman.web.id`).
   - Salin `web_bridge/db_config.example.php` menjadi `db_config.php`, isi koneksi MySQL & `api_key`.
   - Upload `db_config.php`, `bot_api.php`, dan `go.php` ke folder web (mis. `/filmku/`).
   - Isi di Render: `REMOTE_API_URL`, `REMOTE_API_KEY`, dan opsional `REDIRECT_BASE_URL` (contoh: `https://zonanyaman.web.id/filmku/go.php?c=`).

## Catatan 7 Grup Wajib
Nama `Grup 1` pada `https://t.me/+fnNxlt3bSJIxNjA9` bisa langsung kamu ganti di `config.py` (`REQUIRED_GROUPS`). Verifikasi grup saat ini masih bersifat tombol *soft-gate*; untuk verifikasi asli via `getChatMember`, bot harus jadi admin di 7 grup dan masing-masing ID `-100...` ditambahkan.

## Command Admin
`/status` (`/statusbot`), `/cek <link>`, `/auto <detik|off>`, `/proses`, `/antrean`, `/reset`, `/gabung`, `/pesan` + `/batalpesan`, `/backup` + `/restore`, `/myid`.
