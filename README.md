# Digital AI Corporation
Prototipe multi-agent: delapan identitas dan system prompt terpisah, sembilan panggilan model per siklus, koordinasi Arthur, penyimpanan laporan SQLite. Agen berjalan berurutan, bukan proses otonom permanen. Tidak ada alat transaksi, publikasi atau akses eksternal selain API model. Tidak ada integrasi Drive/Gmail/GitHub aktif.

## Instalasi
Python 3.10+, `pip install -r requirements.txt`. Atur environment variable OPENAI_API_KEY dan OPENAI_MODEL (model yang tersedia pada akun API Anda). Jangan simpan kunci dalam repositori. API dapat berbayar.

Jalankan `python main.py "Riset peluang bisnis digital dengan modal minimum"`.
Laporan tersimpan di company.db dan latest_report.md. Jika panggilan gagal, siklus berhenti dan laporan yang sudah tersimpan tetap ada. Setiap siklus baru tidak otomatis membaca siklus sebelumnya. Semua hasil merupakan draf untuk diperiksa Owner.

## Pengujian tanpa API

Jalankan `python -m unittest discover -s tests -v` dari root repositori.
Tes menjalankan CLI dengan prompt dari `prompts/`, memverifikasi sembilan panggilan mock
untuk delapan agen, dan memeriksa laporan di SQLite dan Markdown. Mode ini tidak
memerlukan SDK OpenAI ataupun kunci API.

## GitHub Actions

- Push ke `main` menjalankan tes mock otomatis. Untuk menjalankannya secara manual,
  buka **Actions → Digital AI Corporation → Run workflow** dan biarkan `live` nonaktif.
- Untuk menjalankan API, buat secret `OPENAI_API_KEY` dan variable `OPENAI_MODEL` di
  **Settings → Secrets and variables → Actions**. Isi `goal` dan aktifkan `live`
  saat menjalankan workflow secara manual. Setelah tes mock lulus, mode live menjalankan
  sembilan panggilan API yang dapat berbayar.
- Unduh laporan mode live dari artefak `company-report` di halaman run.
  Database tidak dipulihkan otomatis antar-run.
