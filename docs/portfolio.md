# 🏗️ Portfolio Roadmap

> Setiap proyek portofolio menutup satu World utama di Roadmap v3 (`system/02_roadmap.md`) dan menjadi bukti kemampuan untuk pasar kerja, remote global, maupun freelance.

Dokumen ini hanya menjelaskan **isi** setiap proyek. **Status** proyek (terkunci, aktif, validated) tidak ditulis di sini, karena sumber kebenarannya `state/state.yaml` dan tampilannya `state/dashboard.md`. Sebuah portfolio terbuka otomatis setelah semua modul non-opsional di World-nya selesai, dan divalidasi dengan rubrik portfolio di `system/03_rubrik_validasi.md` bagian 2. Rincian wajibnya ada di `system/09_kurikulum.md`.

Mulai World 3, setiap proyek disimpan di dalam subfolder proyek pada `projects/` (lihat `projects/README.md`) dan memakai `README.md` **berbahasa Inggris**.

---

# 🌍 WORLD 2 — DATA & EVALUATION TOOLKIT

World 2 tidak lagi mewajibkan `portfolio_1` karena kebutuhan Data Analysis Report dan visualisasi naratif sudah ditanggung mata kuliah Semester 4 (Analisa Data dan Metode Visualisasi Data). Sebagai jaring pengaman magang awal, modul opsional `sql_analitik_magang` tersedia di akhir World 2 dan dapat divalidasi kapan saja setelah quest aktif melewati posisinya.

---

# 🌍 WORLD 3 — APPLIED DATA SCIENCE & MACHINE LEARNING

## 🤖 Portfolio #1: Modular ML Repository (`portfolio_ml_modular`)

Prasyarat: semua modul non-opsional World 3 selesai.

- [ ] Rumusan masalah dan dataset nyata
- [ ] Pipeline anti-leakage dengan skema CV yang sesuai struktur data
- [ ] Perbandingan model GBDT (XGBoost/LightGBM/CatBoost) dengan evaluasi dan kalibrasi probabilitas/threshold
- [ ] Kode modular terpisah di `src/` dengan `uv` (`pyproject.toml` + `uv.lock`) dan konfigurasi `.env`
- [ ] Unit test otomatis `pytest` yang lulus
- [ ] Dapat dijalankan ulang lewat satu perintah
- [ ] `README.md` bahasa Inggris (problem, decisions, results, limitations)
- [ ] Publikasi di GitHub

---

# 🌍 WORLD 4 — DEEP LEARNING & ASYNC MODEL SERVING

## 🧠 Portfolio #2: Deployed Model-as-a-Service API (`portfolio_dl_serving`)

Prasyarat: semua modul non-opsional World 4 selesai.

- [ ] Model PyTorch hasil fine-tuning di Kaggle GPU
- [ ] Backend FastAPI async dengan validasi Pydantic v2 dan lifespan loading
- [ ] `Dockerfile` multi-stage ramping yang berjalan konsisten
- [ ] Test otomatis `pytest` (`TestClient`) untuk endpoint utama dan error handling
- [ ] Pengukuran latensi inferensi sederhana
- [ ] `README.md` bahasa Inggris (architecture, decisions, limitations)
- [ ] Publikasi di GitHub

---

# 🌍 WORLD 5 — AI ENGINEERING, AGENTIC SYSTEMS & MINI-JARVIS

## 👑 Capstone: Mini-Jarvis v1 (`capstone_mini_jarvis`)

Prasyarat: semua modul non-opsional World 5 selesai (termasuk `workflow_automation_freelance`).

- [ ] Backend FastAPI async
- [ ] Memori SQLite bertingkat (working, episodic, semantic, procedural)
- [ ] Hybrid RAG (SQLite FTS5 + `sqlite-vec` + RRF/reranking) atas dokumen pribadi
- [ ] Integrasi tools melalui MCP modern (`stdio` / Streamable HTTP)
- [ ] Eval harness berbasis analisis error (tes biner + failure cases)
- [ ] Tracing biaya token dan latensi (OpenTelemetry GenAI atau Langfuse)
- [ ] Keamanan arsitektural (least privilege + approval manusia untuk aksi berisiko)
- [ ] Antarmuka web ringan dan `Dockerfile`
- [ ] `README.md` bahasa Inggris lengkap dengan diagram arsitektur dan demo
- [ ] Publikasi di GitHub

> Modul opsional `voice_jarvis` (pipeline cloud STT-LLM-TTS atau Realtime API) dibuka sebagai bonus setelah Capstone v1 selesai.

---

# 🚀 Urutan

```text
📊 World 2: EDA, Evaluasi, Polars, SQLite + FTS5  (+ opsional: SQL Analitik Magang)
        │
        ▼
🤖 Portfolio #1: Modular ML Repository            (World 3, README EN)
        │
        ▼
🧠 Portfolio #2: Deployed Model-as-a-Service API  (World 4, README EN)
        │
        ▼
👑 Capstone: Mini-Jarvis v1                       (World 5, README EN, + opsional: Voice)
```

---

# 📝 Standar semua proyek

- Struktur folder rapi (contoh untuk proyek mulai World 3):

```text
projects/nama-proyek/
├── README.md        (English)
├── pyproject.toml
├── uv.lock
├── src/
├── tests/
├── Dockerfile       (World 4–5)
└── .gitignore
```

- File `.py` proyek mematuhi aturan komentar minimal (baris 1 judul program + 1 baris judul di atas tiap `def`/`class`, tanpa komentar inline/body/docstring).
- README menjelaskan masalah, arsitektur/keputusan teknis, hasil evaluasi, failure cases, dan keterbatasan.
- XP, rank, dan achievements belum dipakai; lihat `system/05_spesifikasi_dashboard.md`.
