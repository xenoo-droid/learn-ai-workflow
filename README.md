# Learn AI Workflow

Sistem belajar mandiri untuk perjalanan dari **Data Scientist** ke **Applied ML & AI Engineer**, selaras dengan perkuliahan S1 Sains Data dan bermuara pada pembangunan asisten AI pribadi **Mini-Jarvis**.

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![Roadmap](https://img.shields.io/badge/Roadmap-v3-purple.svg)](system/02_roadmap.md)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> **Progres terbaru:** lihat tampilan skill tree yang dibuat otomatis di [`state/dashboard.md`](state/dashboard.md).

---

## Kenapa sistem ini dibuat?

Belajar otodidak bareng AI punya satu masalah klasik: progres sering cuma ada di ingatan chat. Begitu sesi berganti, AI lupa sudah sampai mana, atau menganggap materi yang baru dibahas sudah dikuasai.

Repositori ini dibuat untuk membalik kebiasaan itu:

- **Progres disimpan di file, bukan di ingatan AI.** Semua pencapaian dicatat lewat bukti nyata yang diperiksa otomatis oleh skrip.
- **Belajar berurutan dan terukur.** Materi tidak bisa dilompati sebelum lulus latihan atau proyeknya.
- **Menjembatani kuliah dan dunia kerja.** Fondasi teori dan analisis dasar dijaga lewat kuliah S1 Sains Data, sementara sistem ini fokus menutup celah praktik software engineering, deployment, dan AI engineering.

---

## Peta Belajar (5 World)

Roadmap v3 tersusun dalam lima tahap berurutan ketat. Setiap tahap menambahkan porsi rekayasa perangkat lunak sedikit demi sedikit sesuai kebutuhan proyeknya.

| Tahap | Fokus utama | Hasil akhir |
|---|---|---|
| **World 1 — Python Foundation** | Dasar Python, struktur data, fungsi, error handling, File I/O, OOP dasar | Selesai *(legacy)* |
| **World 2 — Data & Evaluation Toolkit** | NumPy, Pandas, Matplotlib, Seaborn praktis (EDA & evaluasi model), Polars, SQLite & FTS5 | Siap EDA & evaluasi model *(opsional: SQL Analitik Magang DA/DS)* |
| **World 3 — Applied DS & Machine Learning** | Validasi bebas bocor data, XGBoost/LightGBM/CatBoost, kalibrasi, serta kode modular, `uv`, Pydantic, Git, dan `pytest` | Portfolio #1: Modular ML Repository *(README English)* |
| **World 4 — Deep Learning & Async Serving** | PyTorch & transfer learning di Kaggle GPU, async Python, FastAPI, dan Docker | Portfolio #2: Deployed Model-as-a-Service API *(README English)* |
| **World 5 — AI Engineering & Mini-Jarvis** | LLM workflows, context engineering, ekstraksi dokumen, Hybrid RAG di SQLite, memori bertingkat, MCP, otomasi workflow, evals, dan keamanan | Capstone: Mini-Jarvis v1 *(opsional: Voice Jarvis)* |

Rincian lengkap ada di [`system/02_roadmap.md`](system/02_roadmap.md). Versi lama tersimpan rapi di [`archive/roadmap-v2/`](archive/roadmap-v2/README.md).

---

## Cara kerja sehari-hari

Sistem ini dijalankan bersama mentor AI di **Google Antigravity** (aturan ada di [`AGENTS.md`](AGENTS.md) dan `.agents/`).

1. **Cek posisi** — ketik `cek progres` untuk melihat quest aktif dan review yang disarankan.
2. **Belajar** — ketik `lanjut` untuk mempelajari 2–3 subtopik terkait lengkap dengan contoh kode dan output nyata.
3. **Catat (opsional)** — ketik `catat` untuk menyimpan ringkasan sesi ke vault Obsidian pribadi.
4. **Uji pemahaman** — ketik `latihan` (atau `review` untuk mengulang modul lama) lalu kerjakan di notebook `.ipynb` atau skrip `.py` + `pytest`.
5. **Validasi otomatis** — ketik `save` lalu `prepare commit` agar skrip memeriksa aturan, skor, dan menjalankan ulang bukti.
6. **Simpan ke GitHub** — setelah disetujui, ketik `commit progres` untuk memperbarui progres dan mengirimkannya ke GitHub.

Prinsip sederhananya: **bukti dulu, validasi otomatis, baru boleh lanjut**.

---

## Arti 5 status progres

Supaya jujur dan tidak sekadar mencentang daftar, setiap modul punya lima tingkat status (aturan lengkap di [`system/03_rubrik_validasi.md`](system/03_rubrik_validasi.md)):

| Status | Artinya |
|---|---|
| **Learned** | Materi sudah dipelajari, belum lulus ujian |
| **Validated** | Lulus ujian (skor ≥ 80%), cakupan wajib lengkap, dan bukti lolos pemeriksaan |
| **Retained** | Masih bisa mengerjakan di konteks baru tanpa catatan dan tanpa bantuan AI |
| **Mastered** | Terbukti dipakai mandiri di minimal dua konteks berbeda |
| **Validated (legacy)** | Selesai sebelum sistem rubrik baru dipakai; tetap dihitung selesai dan bisa diuji ulang kapan saja |

---

## Struktur singkat repositori

```text
learn-ai-workflow/
├── AGENTS.md        aturan mentor AI untuk Antigravity
├── .agents/         skills perintah mentor & pengingat posisi awal sesi
├── system/          konstitusi, roadmap v3, rubrik, aturan materi, kurikulum
├── state/           data progres (state.yaml), dashboard, dan file bukti
├── tools/           skrip penjaga aturan (progress.py, simpan.py, cek_notebook.py)
├── tests/           tes otomatis untuk skrip dan konsistensi dokumen
├── notebooks/       notebook belajar dan latihan (World 1–2)
├── projects/        proyek portofolio modular (mulai World 3)
├── src/             kode pendukung proyek
├── assets/          bank dataset latihan
├── docs/            panduan harian, daftar sumber belajar, portofolio, changelog
└── archive/         riwayat versi lama (Roadmap v1, v2, sistem lama)
```

---

## Mulai cepat

Kebutuhan: Python 3.9+ dan PyYAML.

```powershell
pip install -r requirements.txt
python tools\progress.py check
python tools\progress.py dashboard
```

Perintah lain yang sering dipakai:

| Perintah | Kegunaan |
|---|---|
| `python tools\progress.py due` | Lihat modul selesai dan saran review |
| `python tools\progress.py statistik` | Lihat tren skor dan konsep yang perlu diperkuat |
| `python tools\cek_notebook.py` | Jalankan ulang semua notebook bukti |
| `python tools\simpan.py --berkas entri.yaml --dry` | Simulasi simpan progres sebelum commit |
| `python -m unittest discover -s tests` | Jalankan seluruh tes otomatis |

---

## Bacaan lanjut

- **Panduan harian lengkap:** [`docs/guide_learn_ai_workflow.md`](docs/guide_learn_ai_workflow.md)
- **Panduan menyimpan progres:** [`docs/panduan_save_progres.md`](docs/panduan_save_progres.md)
- **Daftar proyek portofolio:** [`docs/portfolio.md`](docs/portfolio.md)
- **Sumber belajar per World:** [`docs/sumber-belajar.md`](docs/sumber-belajar.md)
- **Riwayat perubahan sistem:** [`docs/changelog.md`](docs/changelog.md)

## Lisensi

MIT — lihat [`LICENSE`](LICENSE).
