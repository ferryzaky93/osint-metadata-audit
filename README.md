# OSINT Metadata & Public Config Audit (Dummy Testbed)

Purwarupa skrip Python ringan untuk memetakan kebocoran metadata dokumen (PDF, DOCX, JPG) dan jejak konfigurasi web terbuka (`robots.txt`, `.env.bak`, komentar `index.html`) pada aset dummy lokal secara pasif.

## Cara Menjalankan di Kali Linux

1. Siapkan environment & instal pustaka:
   `python3 -m venv venv && source venv/bin/activate && pip install pypdf python-docx pillow`
2. Buat 6 aset dummy lokal:
   `python3 buat_aset_dummy.py`
3. Jalankan audit & evaluasi sanitasi:
   `python3 audit_osint.py`

## Catatan Keamanan
Seluruh pengujian dijalankan 100% secara lokal menggunakan berkas sintetis/dummy buatan sendiri tanpa melakukan pemindaian terhadap server publik.
