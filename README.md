# 🚀 Learn AI Workflow

> Sistem belajar mandiri untuk transisi bertahap **Data Scientist to Applied ML & AI Engineer**: linear dengan fondasi S1 Sains Data, tajam di kompetisi dan pasar kerja/freelance, serta bermuara ke **Mini-Jarvis**.

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![Roadmap](https://img.shields.io/badge/Roadmap-v3-purple.svg)](system/02_roadmap.md)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 📍 Status saat ini

Lihat dashboard yang dihasilkan otomatis dari state: [`state/dashboard.md`](state/dashboard.md).

## 📖 Tentang

Repositori ini adalah **sumber kebenaran** sebuah sistem belajar yang dijalankan bersama mentor AI di **Google Antigravity**. Mentor mengajar, membaca notebook lokal, dan menguji sesuai aturan di [`AGENTS.md`](AGENTS.md) dan `.agents/`. Progres dicatat di file, bukan di ingatan AI, dan hanya berubah lewat bukti yang lolos pemeriksaan script.

## ⚙️ Cara kerja

```text
Belajar & ujian bersama mentor AI di Antigravity (AGENTS.md + .agents/skills/)
        ↓
Mentor menyusun draft Evidence Entry ke entri.yaml
        ↓
Simulasi: tools/simpan.py --berkas entri.yaml --dry (rubrik, kurikulum, cek notebook)
        ↓
Persetujuan Seno → tools/simpan.py --berkas entri.yaml
        ↓
state/state.yaml & state/dashboard.md diperbarui → commit + push ke GitHub
```

Prinsipnya: **bukti → validasi → pembaruan progres → umpan balik → baru lanjut**.

## 🌳 Roadmap

Lima World berurutan ketat, mengikuti Roadmap v3 di [`system/02_roadmap.md`](system/02_roadmap.md) (arsip v2 ada di `archive/roadmap-v2/`):

1. Python Foundation
2. Data & Evaluation Toolkit *(opsional: SQL Analitik Magang DA/DS)*
3. Applied Data Science & Machine Learning *(SWE Level 1)*
4. Deep Learning & Async Model Serving *(SWE Level 2)*
5. AI Engineering, Agentic Systems & Mini-Jarvis *(opsional: Voice Jarvis)*

## 🏅 Lima status progres

Learned → Validated → Retained → Mastered, ditambah Validated (legacy) untuk modul yang selesai sebelum rubrik ada. Syaratnya ada di [`system/03_rubrik_validasi.md`](system/03_rubrik_validasi.md).

## 📂 Struktur repositori

```text
learn-ai-workflow/
├── README.md
├── AGENTS.md      aturan mentor aktif untuk Antigravity
├── .agents/       skills modular (mentor-progres, mentor-materi, mentor-evaluasi, mentor-catat) & hook SessionStart
├── system/        aturan sistem (konstitusi, roadmap, rubrik, protokol, kurikulum)
├── state/         state.yaml · dashboard.md · evidence/
├── tools/         progress.py (penjaga aturan progres) · simpan.py · cek_notebook.py · buat_dataset.py
├── tests/         tes otomatis untuk tools/, hook Antigravity, dan konsistensi dokumen
├── notebooks/     notebook belajar
├── projects/      proyek portofolio
├── src/           kode pendukung proyek
├── assets/        bank dataset latihan (assets/data/), gambar, diagram
├── docs/          guide harian, changelog, portofolio, sumber belajar, panduan save progres
└── archive/       dokumen & utilitas lama termasuk sistem ChatGPT Project (hanya untuk riwayat)
```

## 🛠️ Cara memakai

Kebutuhan: Python 3.9+ dan PyYAML.

```powershell
pip install -r requirements.txt
python tools\progress.py check                         # periksa konsistensi state
python tools\progress.py dashboard                     # tampilkan dashboard
python tools\progress.py due                           # review yang jatuh tempo
python tools\progress.py statistik                     # tren skor dan konsep lemah
python tools\simpan.py --berkas entri.yaml --dry       # simulasi simpan progres
python tools\simpan.py --berkas entri.yaml             # terapkan, commit, dan push
python tools\cek_notebook.py                           # jalankan ulang notebook bukti (pip install -r requirements-notebook.txt)
python -m unittest discover -s tests                   # jalankan tes
```

Panduan harian lengkap (termasuk sambungan catatan ke Obsidian lewat `catat`) ada di [`docs/guide_learn_ai_workflow.md`](docs/guide_learn_ai_workflow.md). Alur teknis command (`cek progres`, `lanjut`, `catat`, `review`, `latihan`, `save`, `prepare commit`, `commit progres`) ada di [`system/07_alur_kerja_command.md`](system/07_alur_kerja_command.md), dan panduan simpan progres ada di [`docs/panduan_save_progres.md`](docs/panduan_save_progres.md).

## 🏗️ Portofolio

Proyek portofolio dibuka bertahap sesuai roadmap. Rinciannya di [`docs/portfolio.md`](docs/portfolio.md).

## 📜 Lisensi

MIT. Lihat [`LICENSE`](LICENSE).
