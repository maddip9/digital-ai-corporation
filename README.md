# Digital AI Corporation
Prototipe multi-agent: delapan identitas dan system prompt terpisah, sembilan panggilan model per siklus, koordinasi Arthur, penyimpanan laporan SQLite. Agen berjalan berurutan, bukan proses otonom permanen. Tidak ada alat transaksi, publikasi atau akses eksternal selain API model. Tidak ada integrasi Drive/Gmail/GitHub aktif.

## Instalasi
Python 3.10+, `pip install -r requirements.txt`. Atur environment variable OPENAI_API_KEY dan OPENAI_MODEL (model yang tersedia pada akun API Anda). Jangan simpan kunci dalam repositori. API dapat berbayar.

Jalankan `python main.py "Riset peluang bisnis digital dengan modal minimum"`.
Laporan tersimpan di company.db dan latest_report.md. Jika panggilan gagal, siklus berhenti dan laporan yang sudah tersimpan tetap ada. Setiap siklus baru tidak otomatis membaca siklus sebelumnya. Semua hasil merupakan draf untuk diperiksa Owner.

## GitHub Actions
Buat repositori private kosong, unggah isi folder termasuk .github/workflows/company.yml. Di Settings > Secrets and variables > Actions, buat secret OPENAI_API_KEY dan variable OPENAI_MODEL. Di Actions > Digital AI Corporation > Run workflow, masukkan goal. Live=false hanya memeriksa sintaks dan jumlah prompt; live=true menjalankan sembilan panggilan API yang dapat berbayar. Unduh company-report dari halaman run. Database tidak dipulihkan otomatis antar-run. Tidak ada jadwal otomatis sampai Owner menyetujui biaya dan jadwal.
