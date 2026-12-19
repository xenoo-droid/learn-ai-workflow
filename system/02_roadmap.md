# 🌳 Learn A.I Workflow — Roadmap v3

> **Target utama:** transisi mulus **Data Scientist to Applied ML & AI Engineer** — linear dengan S1 Sains Data, tajam di kompetisi ML dan pasar kerja, bernilai di pasar freelance, serta bermuara ke proyek **Mini-Jarvis**.

> Arsip versi sebelumnya tersedia di `archive/roadmap-v2/` dan `archive/roadmap-v1.md`.

---

# 🎯 ARSITEKTUR TRANSISI 5 WORLD (URUTAN KETAT)

```text
World 1  Python Foundation                          (SELESAI - legacy)
   ↓
World 2  Data & Evaluation Toolkit                  (EDA, Evaluasi, Polars, SQLite + FTS5)
   │     └── Opsional: SQL Analitik Magang DA/DS
   ↓
World 3  Applied Data Science & Machine Learning    (Leakage-proof CV, GBDT, Kalibrasi + SWE L1)
   ↓
World 4  Deep Learning & Async Model Serving        (PyTorch, Async FastAPI, Docker + SWE L2)
   ↓
World 5  AI Engineering, Agentic Systems            (Workflows, Hybrid RAG, Memori, MCP,
         & Mini-Jarvis                               Otomasi Freelance, Evals, Security)
         └── Opsional: Voice Jarvis (Cloud STT-LLM-TTS)
```

Prinsip utama:
- **Urutan ketat**, tidak membuka World berikutnya sebelum World saat ini selesai.
- **Dosis rekayasa perangkat lunak bertahap**: tidak belajar SWE di ruang hampa, tetapi naik satu tingkat di setiap World saat memang dibutuhkan oleh proyek nyata.
- **One Effort, Multiple Outputs**: setiap portofolio sejak World 3 menyertakan kode modular, pengujian otomatis, dan `README.md` berbahasa Inggris agar siap menjadi bukti di pasar kerja lokal, remote global, maupun freelance.

---

# 🌍 WORLD 1 — PYTHON FOUNDATION *(SELESAI — legacy)*

Fondasi sintaks Python, struktur data, fungsi, modul, error handling, File I/O, virtual environment, OOP dasar, dan Python Mini Project. Seluruh modul sudah berstatus `validated_legacy` dan tetap masuk cakupan retrieval review.

---

# 🌍 WORLD 2 — DATA & EVALUATION TOOLKIT

## Tujuan
Menutup fondasi analisis data dan visualisasi evaluasi model secara praktis tanpa menduplikasi mata kuliah visualisasi dan statistika bisnis di kampus.

- **NumPy** *(legacy)* & **Pandas** *(legacy)*
- **Matplotlib** *(selesai)*
- **Seaborn** (4 quest inti): Distribution Plots *(validated)*, Categorical Plots, Relational Plots, Matrix Plots (heatmap korelasi dan confusion matrix), lalu Seaborn Review (termasuk `ecdfplot`).
- **Jupyter Reproducibility**: notebook bersih, seed, *Restart & Run All*, manajemen kernel/environment.
- **Polars Dasar**: engine DataFrame modern berkecepatan tinggi dengan lazy API (`scan_csv`, `collect`, `explain`), bernilai baik saat memakai RAM 8 GB maupun setelah upgrade RAM ke 24 GB.
- **SQLite Dasar**: query inti (`SELECT`, `WHERE`, `GROUP BY`, `JOIN`, subquery), akses dari Python (`sqlite3`), dan pencarian teks penuh FTS5 sebagai bekal hybrid search nanti.
- **Dosis SWE:** disiplin reproduksibilitas notebook, environment terisolasi, dan penyimpanan data terstruktur lokal.

### Modul Opsional World 2
- **SQL Analitik Magang DA/DS (`sql_analitik_magang`)**: CTE, window functions (`ROW_NUMBER`, `RANK`, `DENSE_RANK`, `LAG`, `LEAD`), kohort, funnel drop-off, penanganan edge case, dan studi kasus metrik bisnis (GMV, AOV, churn, NPL). Tidak memblokir World 3 dan dapat divalidasi kapan saja menjelang melamar magang.

---

# 🌍 WORLD 3 — APPLIED DATA SCIENCE & MACHINE LEARNING

## Tujuan
Mencapai kesiapan **Data Scientist** yang siap kompetisi nasional (MLC, Satria Data) sekaligus menutup kesenjangan pertama dari notebook ke repositori Python modular.

- **ML Pipeline & Cross-validation**: split bebas leakage (`StratifiedKFold`, `GroupKFold`, `TimeSeriesSplit`), baseline model, `Pipeline`, `ColumnTransformer`, `TargetEncoder` di dalam fold, tuning, dan penanganan imbalance.
- **Gradient Boosting & Evaluasi**: XGBoost, LightGBM, CatBoost, feature importance, out-of-fold (OOF) prediction, stacking/blending, seed averaging, kalibrasi probabilitas, optimasi threshold untuk metrik bisnis, dan error analysis per segmen.
- **Dosis SWE Level 1 (Notebook → Script):** struktur `src/` dan `pyproject.toml`, `uv`, konfigurasi `.env`, `logging`, type hints, Pydantic v2 dasar, CLI `argparse`, Git branch/PR, `pytest`, dan `ruff`.
- **Portfolio #1 (`portfolio_ml_modular`):** repositori ML modular yang dapat dijalankan ulang lewat satu perintah, lengkap dengan `pytest` dan `README.md` bahasa Inggris.

---

# 🌍 WORLD 4 — DEEP LEARNING & ASYNC MODEL SERVING

## Tujuan
Menjadi jembatan resmi dari **Data Scientist** ke **Applied ML Engineer**: membawa model keluar dari notebook menjadi layanan API async di dalam container.

- **PyTorch Terapan**: tensor, autograd, `nn.Module`, `Dataset`/`DataLoader`, debugging training loop, AMP (mixed precision), transfer learning (vision atau teks), checkpoint/resume, experiment tracking ringan (MLflow/W&B), serta profil latensi dan biaya inferensi. Training berat dijalankan di Kaggle GPU.
- **Dosis SWE Level 2 (Script → Service):** `asyncio`, `httpx.AsyncClient`, timeout, retry exponential backoff, rate limiting (`Semaphore`), FastAPI async dengan validasi Pydantic v2, lifespan loading, streaming SSE, `TestClient`, dan `Dockerfile` multi-stage ramping.
- **Portfolio #2 (`portfolio_dl_serving`):** Model-as-a-Service API berbasis FastAPI dan Docker dari model hasil fine-tuning di Kaggle, lengkap dengan pengukuran latensi, `pytest`, dan `README.md` bahasa Inggris.

---

# 🌍 WORLD 5 — AI ENGINEERING, AGENTIC SYSTEMS & MINI-JARVIS

## Tujuan
Membangun kompetensi **AI Engineer** dengan fondasi DS dan Applied ML yang kuat: sistem LLM yang andal, terukur, aman secara arsitektural, bernilai di pasar freelance, dan bermuara pada **Mini-Jarvis v1**.

- **LLM, Workflows & Context Engineering**: SDK resmi, structured output Pydantic, pola workflow deterministik (chaining, routing, parallelization, evaluator-optimizer) sebelum agen otonom, context engineering, compaction sesi panjang, dan prompt caching.
- **Dokumen, RAG & Memori**: ekstraksi dokumen kotor (PDF, tabel, invoice) dengan validasi bisnis dan antrean review manusia; Hybrid RAG lokal di satu file SQLite (FTS5 + `sqlite-vec` + RRF + reranking + contextual retrieval); serta memori agen bertingkat (working, episodic, semantic, procedural).
- **Tools, MCP & Otomasi**: tool ergonomics, loop tool calling dengan SDK mentah, server/client MCP modern (`stdio` dan Streamable HTTP), serta **Integrasi Workflow & Otomasi (wajib)** berupa webhook, n8n self-hosted, backend FastAPI kustom, job terjadwal, idempotensi, dan framing ROI klien.
- **Evals, Observability & Security**: error analysis manual (30–100 trace, open/axial coding) sebelum automated evals, tes biner pass/fail, LLM-as-a-judge terkalibrasi, tracing biaya dan latensi (OpenTelemetry GenAI atau Langfuse), serta pertahanan arsitektural terhadap *Lethal Trifecta*, prompt injection, dan aksi berisiko lewat least privilege serta approval manusia.
- **Dosis SWE Level 3 (Service → System):** menyatukan FastAPI async, SQLite bertingkat, hybrid RAG, MCP, eval harness, tracing, Docker, dan UI web ringan dalam satu sistem utuh.
- **Capstone (`capstone_mini_jarvis`):** Mini-Jarvis v1 dengan `README.md` bahasa Inggris, diagram arsitektur, failure cases, eval harness, dan demo.

### Modul Opsional World 5
- **Voice Jarvis (`voice_jarvis`)**: cloud STT, streaming TTS, perbandingan pipeline modular vs speech-to-speech (Realtime API), VAD/turn detection, anggaran latensi, dan barge-in. Diletakkan setelah Capstone agar Mini-Jarvis v1 berbasis teks segera ter-deploy.

---

# 📐 REFERENSI ON-DEMAND (MATEMATIKA & STATISTIKA)

Materi Matematika dan Statistika (Aljabar Linier, Kalkulus, Peluang, Statistika Deskriptif dan Inferensial) tidak lagi menjadi World pengunci terpisah karena sudah dan sedang ditempuh lewat kurikulum S1 Sains Data (Semester 1–4). Konsepnya dibuka kembali secara *on-demand* saat muncul di modul ML, DL, atau evaluasi.

---

# 🎓 SINKRONISASI KULIAH S1 SAINS DATA (TELKOM UNIVERSITY SURABAYA)

| Semester | Mata kuliah utama | Peran terhadap Roadmap v3 & karier |
|---|---|---|
| **Sem 4** | Analisa Data, Metode Visualisasi Data, Pembelajaran Mesin, Perancangan Aplikasi Sains Data, Sistem Operasi | Menanggung jaring pengaman DA/DS (statistika inferensial, visualisasi naratif); menguatkan fondasi ML World 3, software engineering, dan pemahaman proses/memori untuk Docker. |
| **Sem 5** | PBO (Java), Infrastruktur & Teknologi Big Data, Analisis Deret Waktu | Menguatkan arsitektur OOP/MVC, ekosistem Hadoop/Spark, dan pemodelan runtun waktu. |
| **Sem 6** | Penambangan Teks, Cloud Computing (Azure AZ-900 / DP-100), Rekayasa & Organisasi Sistem Big Data (NoSQL / vector DB), Proyek Sains Data (Capstone) | Sinergi langsung dengan World 5: IR/RAG, vector database, cloud deployment, dan peluang Capstone/jurnal cadangan Cumlaude. |
| **Sem 7–8** | Kerja Praktik & slot Mata Kuliah Pilihan / MBKM | Ruang utama magang industri penuh dan Tugas Akhir. |

---

# 💻 CATATAN PERANGKAT

- Laptop saat ini: Intel Core i5-13420H, grafis terintegrasi Intel UHD (tanpa GPU diskrit), RAM 8 GB, dengan rencana upgrade RAM ke 24 GB.
- Training berat (PyTorch, fine-tuning, eksperimen besar) dijalankan di **Kaggle GPU/CPU**, bukan lokal.
- Stack lokal dipilih ringan dan tetap bertenaga setelah upgrade RAM: `uv`, SQLite (FTS5 + `sqlite-vec`), Polars, dan satu container Docker ramping bila diperlukan.

---

# 🚫 JEBAKAN YANG DIHINDARI

- Tidak memulai orkestrasi agen dari framework berat (misalnya LangChain lama) sebelum paham loop tool calling memakai SDK mentah atau Pydantic AI.
- Tidak memaksakan model lokal Ollama 7B–8B di CPU untuk belajar tool calling; gunakan frontier/cloud API murah sebagai baseline agar bug kode tidak tertukar dengan keterbatasan model kecil.
- Tidak menjalankan cluster vector DB atau multi-container Docker berat di laptop RAM 8 GB.
- Tidak memakai tutorial MCP transport SSE lawas; gunakan spesifikasi modern (`stdio` dan Streamable HTTP).
- Tidak melakukan fine-tuning LLM secara prematur sebelum prompt/context engineering, retrieval, dan eval dataset membuktikan celah kemampuan atau biaya.

---

# 🧭 ATURAN PRIORITAS & AUDIT ROADMAP

Urutan prioritas saat mengevaluasi materi baru:
1. Relevansi nyata terhadap pasar kerja (Applied ML / AI Engineer) dan jaring pengaman DS.
2. Keandalan produksi, evaluasi, dan kemampuan verifikasi.
3. Leverage ekonomi (remote global, freelance teknis, atau produk B2B).
4. Sinergi dengan kuliah S1 Sains Data dan kompetisi nasional.
5. Keseimbangan energi dan kejelasan sistem belajar.

Setiap usulan materi baru wajib melewati audit gap → nilai relevansi → rekomendasi mentor → persetujuan eksplisit Seno → catatan di `docs/changelog.md`.
