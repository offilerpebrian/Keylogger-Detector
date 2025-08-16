# 🔐 Keylogger Detector – Anti Spyware Sederhana

## 📖 Deskripsi
**Keylogger Detector** adalah project Python sederhana untuk mendeteksi indikasi **keylogger/spyware** di komputer dengan:
- Memindai **proses aktif** yang namanya mengandung kata mencurigakan (`keylogger`, `logger`, `spy`, `recorder`).
- Memindai **file teks** berukuran tidak wajar di folder target (indikasi penyimpanan hasil ketikan).

> Tujuan: edukasi dasar **Cyber Security** & **Digital Forensics**.

---

## ✨ Fitur
- Deteksi proses berjalan yang mencurigakan.
- Pemindaian folder target untuk file log mencurigakan.
- Output peringatan langsung di console.
- Mudah dikembangkan (terminate process, alert Telegram/Email, dll).

---

## 🛠 Persyaratan
- Python 3.7+
- Dependensi:
  ```bash
  pip install psutil
