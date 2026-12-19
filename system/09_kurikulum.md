---
dokumen: kurikulum
versi: 2.0
tanggal: 2026-12-19
peran: Rincian setiap modul Roadmap v3 menjadi quest beserta fungsi/konsep wajib. Dipakai mentor untuk menyajikan materi, menyusun ujian, dan retrieval review.
otoritas: Di bawah roadmap (system/02_roadmap.md). Roadmap menentukan modul dan urutannya; kurikulum ini merinci isi setiap modul.
---

# Kurikulum Learn A.I Workflow

## Cara memakai

- Setiap quest punya **id** yang sama persis dengan id di `state/state.yaml`. Kolom `modul` di Evidence Entry diisi id ini.
- **Wajib** adalah daftar fungsi/konsep yang harus diajarkan (`lanjut`) dan **semuanya** diujikan saat validasi quest itu. Ujian yang hanya mencakup sebagian daftar tidak boleh memvalidasi quest; mentor menunda validasi sampai sisanya diajarkan dan diuji.
- Satu item = satu bagian yang dipisah koma (koma di dalam kurung tidak memisah). Pada daftar bertingkat, satu sub-butir = satu item dengan kunci label sebelum titik dua. Kolom `cakupan` di Evidence Entry diisi item-item ini dan diperiksa `tools/progress.py`; daftar siap salin: `python tools/progress.py cakupan <id>`.
- **Fokus ujian** memberi arah soal dan challenge sesuai `system/03_rubrik_validasi.md`.
- Modul yang sudah selesai (status legacy/validated) tidak diubah statusnya. Rinciannya di sini menjadi **cakupan retrieval review**: soal review diambil dari daftar wajibnya.
- Modul **review** (misalnya Seaborn Review) menguji gabungan quest di modulnya pada dataset baru (challenge L3), termasuk item yang belum sempat diujikan.
- Modul **opsional** (`sql_analitik_magang`, `voice_jarvis`) tidak memblokir quest wajib dan dapat divalidasi kapan saja setelah posisinya dilewati quest aktif atau seluruh modul wajib selesai.
- Kurikulum hanya berubah dengan persetujuan Seno, dicatat di `docs/changelog.md`. Celah yang ditemukan saat riset dilaporkan di bagian akhir dokumen, bukan langsung ditambahkan.

---

# 🌍 WORLD 1 — PYTHON FOUNDATION *(selesai — cakupan retrieval)*

#### `python_fundamentals` — Python Fundamentals
- **Wajib:** variabel dan tipe data (`int`, `float`, `str`, `bool`, `None`), `type()`, konversi (`int()`, `float()`, `str()`), operator aritmatika (`+ - * / // % **`), perbandingan, logika (`and or not`), `input()`, `print()`, f-string, `if/elif/else`, `for` + `range()`, `while`, `break`/`continue`, method string (`upper`, `lower`, `strip`, `split`, `join`, `replace`, `find`), slicing string
- **Fokus ujian:** menulis program kecil berlogika bercabang dan berulang; memilih tipe data yang tepat

#### `data_structures` — Data Structures
- **Wajib:** list (`append`, `extend`, `insert`, `remove`, `pop`, `sort`/`sorted`, slicing), tuple (immutability, unpacking), dict (`keys`, `values`, `items`, `get`, `update`, iterasi), set (`add`, union, intersection, difference), list/dict/set comprehension, struktur bersarang (list of dict)
- **Fokus ujian:** memilih struktur data yang tepat untuk masalah; mengolah list of dict

#### `functions_modules` — Functions & Modules
- **Wajib:** `def`, `return`, parameter default, keyword argument, `*args`, `**kwargs`, scope lokal/global, `lambda`, docstring, `import`, `from ... import`, `as`, modul buatan sendiri, `if __name__ == "__main__":`, standard library (`math`, `random`, `datetime`)
- **Fokus ujian:** memecah program jadi fungsi yang bisa dipakai ulang

#### `error_handling` — Error Handling
- **Wajib:** `try/except/else/finally`, beberapa `except`, `raise`, custom exception, exception umum (`ValueError`, `TypeError`, `KeyError`, `IndexError`, `ZeroDivisionError`, `FileNotFoundError`), membaca traceback
- **Fokus ujian:** menangani input tidak valid tanpa program berhenti

#### `file_io` — File I/O
- **Wajib:** `open()` dengan mode `r/w/a`, `with`, `read`/`readline`/`readlines`, `write`, `encoding="utf-8"`, `pathlib.Path`, modul `csv`, modul `json` (`load`, `dump`)
- **Fokus ujian:** menyimpan dan membaca data program ke/dari file

#### `venv_pip` — Virtual Environment & pip
- **Wajib:** `python -m venv`, aktivasi di Windows, `pip install/uninstall/list/freeze`, `requirements.txt`, `pip install -r`
- **Fokus ujian:** menyiapkan environment proyek yang bisa diulang di komputer lain

#### `oop_dasar` — OOP Dasar
- **Wajib:** `class`, `__init__`, `self`, atribut dan method, atribut kelas vs instance, `__str__`/`__repr__`, inheritance, `super()`, konvensi enkapsulasi (`_atribut`)
- **Fokus ujian:** memodelkan objek sederhana (misalnya rekening, produk) dengan class

#### `python_mini_project` — Python Mini Project
- **Wajib:** program CLI modular, penyimpanan data ke file, error handling, Git & GitHub (`init`, `add`, `commit`, `push`), `.gitignore`, README dasar
- **Fokus ujian:** proyek berjalan, README menjelaskan cara pakai dan keputusan desain

---

# 🌍 WORLD 2 — DATA & EVALUATION TOOLKIT

## 📦 NumPy *(selesai — cakupan retrieval)*

#### `numpy` — NumPy
- **Wajib:**
  - Membuat array: `np.array`, `arange`, `linspace`, `zeros`, `ones`, `empty`, `eye`, `full`
  - Atribut: `ndim`, `shape`, `size`, `dtype`, `itemsize`, `nbytes`, `T`
  - Indexing & slicing 1D/2D, fancy indexing, boolean indexing
  - Manipulasi: `reshape`, `flatten`/`ravel`, `concatenate`, `vstack`/`hstack`, `split`
  - Broadcasting, vectorization, ufunc (`sqrt`, `exp`, `log`, `abs`)
  - Agregasi dengan `axis`: `sum`, `mean`, `median`, `std`, `var`, `min`, `max`; `argmax`/`argmin`; `any`/`all`
  - Sorting & searching: `sort`, `argsort`, `where`, `unique`
  - Linear algebra dasar: `dot`, `@`, `linalg.inv`, `linalg.det`
  - Random: `np.random.default_rng`, `integers`, `random`, `normal`, `choice`, seed
  - File I/O: `save`/`load`, `savetxt`/`loadtxt`
  - Performa: loop vs vectorization (`%timeit`)
  - NumPy Capstone
- **Fokus retrieval:** operasi berbasis `axis`, boolean indexing, broadcasting

## 🐼 Pandas *(selesai — cakupan retrieval)*

#### `pandas` — Pandas
- **Wajib:**
  - Fundamentals: `Series`, `DataFrame`, membuat data dari dict/list, `index`, `columns`, `shape`, `head`, `tail`, `info`, `describe`, `dtypes`
  - Seleksi: `df["kol"]`, `df[["a","b"]]`, `loc`, `iloc`
  - Filtering: perbandingan, kondisi ganda `&`/`|`, `isin`, `between`, `query`
  - Manipulasi: kolom baru, `rename`, `drop`, `astype`, `apply`/`map`, tambah/hapus baris
  - Missing values: `isna`, `fillna`, `dropna`
  - Sorting: `sort_values`, `sort_index`
  - Statistik: `mean`, `sum`, `count`, `min`, `max`, `median`, `mode`, `std`, `value_counts`
  - Grouping & combining: `groupby`, `agg`, agregasi ganda, `merge`, `concat`, `join`
  - Import/Export: CSV, Excel, JSON
  - Pandas Capstone
- **Fokus retrieval:** `groupby` + `agg`, `merge`, filtering bersyarat ganda

## 📈 Matplotlib *(selesai — cakupan retrieval)*

#### `line_plot` — Pengenalan & Line Plot
- **Wajib:** `plt.plot`, `label`, `marker`, `linestyle`, `color`, `plt.show`
#### `bar_plot` — Bar Plot
- **Wajib:** `plt.bar`, `plt.barh`, bar berkelompok sederhana
#### `histogram` — Histogram
- **Wajib:** `plt.hist`, `bins`, `density`, `alpha`
#### `scatter_plot` — Scatter Plot
- **Wajib:** `plt.scatter`, `c`, `s`, `alpha`, `cmap`, colorbar
#### `subplots` — Subplots
- **Wajib:** `plt.subplots(nrows, ncols)`, indexing `ax[i, j]`, `sharex`/`sharey`, `tight_layout`
#### `styling_labels` — Styling & Labels
- **Wajib:** `title`, `xlabel`, `ylabel`, `grid`, `plt.style.use`, ukuran font
#### `figure_axes` — Figure & Axes
- **Wajib:** objek `fig` dan `ax`, gaya object-oriented (`ax.plot`, `ax.set_title`), `figsize`
#### `boxplot` — Boxplot
- **Wajib:** `ax.boxplot`, membaca median/IQR/outlier
#### `errorbar` — Errorbar
- **Wajib:** `ax.errorbar`, `yerr`/`xerr`, `fmt`, `capsize`
#### `axis_limits_scale` — Axis Limits & Scale
- **Wajib:** `set_xlim`/`set_ylim`, `set_xscale`/`set_yscale("log")`
#### `legend_tick_formatting` — Legend & Tick Formatting
- **Wajib:** `legend(loc=...)`, `set_xticks`, `set_xticklabels`, `tick_params`, rotasi label
#### `savefig` — savefig()
- **Wajib:** `savefig` vs `show`, format (`png`, `pdf`), `dpi`, `bbox_inches="tight"`
#### `matplotlib_review` — Matplotlib Review
- **Wajib:** challenge transfer L3 pada dataset baru yang memakai ≥2 skill Matplotlib + 3 soal retrieval

## 🎨 Seaborn

Rujukan: [seaborn API reference](https://seaborn.pydata.org/api) (dibaca 2026-10-29). Antarmuka objek (`seaborn.objects`) tidak termasuk cakupan; fokus pada function interface.

#### `seaborn_distribusi` — Pengenalan & Distribution Plots *(validated 2026-10-29)*
- **Wajib:** `sns.load_dataset`, figure-level vs axes-level, `histplot` (`bins`, `binwidth`, `hue`, `stat`, `kde`), `kdeplot` (`bw_adjust`, `fill`, `hue`), `ecdfplot`, `rugplot`, `displot` (`kind`, `col`/`row`)
- **Fokus ujian:** memilih plot distribusi yang tepat dan membaca bentuk distribusi
- **Catatan:** ujian 29 Okt belum mencakup `ecdfplot` dan `rugplot`; keduanya wajib muncul di Seaborn Review

#### `seaborn_categorical` — Categorical Plots
- **Wajib:** `stripplot`, `swarmplot`, `boxplot`, `violinplot`, `boxenplot`, `pointplot`, `barplot` (`estimator`, `errorbar`), `countplot`, `catplot` (`kind`, `col`)
- **Fokus ujian:** membandingkan kategori; kapan memakai box vs violin vs bar; arti error bar

#### `seaborn_relational` — Relational Plots
- **Wajib:** `scatterplot` (`hue`, `size`, `style`), `lineplot` (`estimator`, `errorbar`, data time series), `relplot` (`kind`, `col`/`row`)
- **Fokus ujian:** menampilkan hubungan dua variabel numerik dengan dimensi tambahan

#### `seaborn_matrix` — Matrix Plots (Heatmap Korelasi & Confusion Matrix)
- **Wajib:** `heatmap` (`annot`, `fmt`, `cmap`, `center`, `vmin`/`vmax`) untuk `df.corr()` dan tabel pivot, confusion matrix dari `pd.crosstab` (aktual vs prediksi, `normalize="index"`) ditampilkan dengan `heatmap`, `clustermap`
- **Fokus ujian:** membaca korelasi dan confusion matrix ternormalisasi secara akurat untuk diagnosis error model

#### `seaborn_review` — Seaborn Review
- **Wajib:** challenge transfer L3 pada dataset baru yang memakai ≥3 keluarga plot (distribusi, kategorikal, relasional, matriks) + Pandas untuk menyiapkan data, termasuk `ecdfplot` dan satu confusion matrix; 3 soal retrieval
- **Fokus ujian:** memilih visualisasi EDA dan evaluasi model sendiri serta menulis insight yang jujur

## 📓 Jupyter Reproducibility

#### `jupyter_reproducibility` — Reproducibility & Kernel/Runtime
- **Wajib:** urutan eksekusi dan state tersembunyi, *Restart & Run All*, `%pip install` di notebook, `requirements.txt`, random seed, path relatif, runtime Colab (CPU/GPU, sesi yang hilang), magic command (`%timeit`, `%matplotlib inline`), export (`.ipynb`, `.py`, HTML/PDF)
- **Fokus ujian:** notebook yang berjalan dari awal sampai akhir di mesin lain tanpa error

## ⚡ Polars Dasar

Rujukan: dokumentasi resmi Polars. Dipelajari sebagai engine DataFrame modern berkecepatan tinggi dengan lazy evaluation untuk dataset besar dan kompetisi (tetap relevan sekarang maupun setelah upgrade RAM ke 24 GB).

#### `polars_dasar` — Polars Dasar
- **Wajib:** `pl.read_csv`/`pl.scan_csv`, `select`, `filter`, `with_columns`, ekspresi `pl.col`, `group_by` + `agg`, `join`, lazy API (`collect`, `explain`), konversi `to_pandas`/`from_pandas`, perbandingan performa dengan Pandas
- **Fokus ujian:** menerjemahkan alur transformasi Pandas ke ekspresi Polars lazy dan menjelaskan alasan perbedaan performanya

## 🗄️ SQLite Dasar

#### `sql_query_dasar` — SELECT, WHERE, GROUP BY & JOIN
- **Wajib:** `SELECT`/`DISTINCT`/alias `AS`, `WHERE` (`IN`, `BETWEEN`, `LIKE`, `IS NULL`), `ORDER BY`/`LIMIT`, agregasi (`COUNT`, `SUM`, `AVG`, `MIN`, `MAX`), `GROUP BY`/`HAVING`, `INNER JOIN`/`LEFT JOIN`, subquery dasar
- **Fokus ujian:** menerjemahkan pertanyaan data ke query SQL yang benar dan mendeteksi duplikat atau baris hilang saat join

#### `sqlite_python_fts` — SQLite dari Python & FTS5
- **Wajib:** `sqlite3` (`connect`, `execute`, parameter `?`, `commit`), `CREATE TABLE` dengan primary key dan foreign key, `INSERT`/`UPDATE`/`DELETE`, `pd.read_sql_query`, `DataFrame.to_sql`, tabel virtual FTS5 (`CREATE VIRTUAL TABLE ... USING fts5`), query `MATCH` dan ranking `bm25()`
- **Fokus ujian:** merancang skema kecil dari Python yang aman dari SQL injection dan menjalankan pencarian teks penuh FTS5

## 📊 SQL Analitik Magang DA/DS *(opsional)*

Paket jaring pengaman interview magang Data Analyst dan Data Scientist. Dapat divalidasi kapan saja menjelang melamar magang setelah quest aktif melewati World 2. Bank dataset latihan termasuk `assets/data/toko.db`.

#### `sql_analitik_magang` — SQL Analitik Magang DA/DS
- **Wajib:** CTE (`WITH`), window functions (`ROW_NUMBER`, `RANK`, `DENSE_RANK`), `LAG`/`LEAD`, agregasi bergulir (`SUM() OVER`), `CASE WHEN`, analisis kohort retensi, funnel drop-off, edge case (`NULL`, duplikat, transaksi batal), studi kasus metrik bisnis (GMV, AOV, churn, NPL)
- **Fokus ujian:** menyelesaikan soal SQL analitik gaya interview e-commerce/fintech dan menjelaskan keputusan penanganan edge case

---

# 🌍 WORLD 3 — APPLIED DATA SCIENCE & MACHINE LEARNING

Bukti validasi mulai World 3 boleh berupa file `.py` modular beserta kelulusan `pytest` selain notebook `.ipynb`.

## 🤖 ML Pipeline & Cross-validation

#### `ml_leakage_cv` — Leakage-proof Split & Cross-validation
- **Wajib:** train/validation/test split, data leakage (target leakage, preprocessing di luar fold), `StratifiedKFold`, `GroupKFold`, `TimeSeriesSplit`, `cross_val_score`/`cross_validate`, baseline model (`DummyClassifier`, `DummyRegressor`)
- **Fokus ujian:** memilih skema validasi yang sesuai struktur data dan mendeteksi kebocoran data pada pipeline

#### `ml_sklearn_pipeline` — Scikit-learn Pipeline & Preprocessing
- **Wajib:** `Pipeline`, `ColumnTransformer`, `SimpleImputer`, `StandardScaler`, `OneHotEncoder`, target encoding di dalam fold (`TargetEncoder`), `GridSearchCV`/`RandomizedSearchCV`, penanganan imbalance (`class_weight`, resampling di dalam fold)
- **Fokus ujian:** membangun pipeline bebas leakage yang dapat direproduksi penuh dan dibandingkan lintas eksperimen

## 🚀 Gradient Boosting & Evaluasi

#### `ml_gbdt_stacking` — XGBoost, LightGBM, CatBoost & OOF Stacking
- **Wajib:** XGBoost (`XGBClassifier`, early stopping), LightGBM (`LGBMClassifier`), CatBoost (fitur kategorikal native), feature importance (gain, permutation importance), out-of-fold prediction, stacking/blending dengan OOF, seed averaging
- **Fokus ujian:** membandingkan ketiga GBDT dengan OOF bebas leakage dan menjelaskan kapan ensembling layak dipakai

#### `ml_eval_calibration` — Metrik, Kalibrasi, Threshold & Error Analysis
- **Wajib:** metrik klasifikasi (precision, recall, F1, ROC-AUC, PR-AUC), metrik regresi (MAE, RMSE, R²), confusion matrix dan classification report, kalibrasi probabilitas (`CalibratedClassifierCV`, reliability curve), optimasi threshold untuk metrik bisnis, error analysis per segmen
- **Fokus ujian:** memilih metrik serta threshold sesuai biaya kesalahan bisnis dan mendiagnosis pola error per segmen

## 🛠️ Software Engineering Level 1

#### `swe_modular_uv_pydantic` — Struktur Proyek, uv & Pydantic
- **Wajib:** struktur proyek `src/` + `pyproject.toml`, `uv` (`uv init`, `uv add`, `uv run`, `uv.lock`), konfigurasi dan environment variables (`.env`), `logging`, type hints, Pydantic v2 (`BaseModel`, `Field`, `model_validate`), CLI sederhana (`argparse`)
- **Fokus ujian:** memindahkan logika dari notebook ke paket Python modular yang rapi, tervalidasi skema, dan terkonfigurasi lewat `.env`

#### `swe_git_pytest` — Git Workflow & pytest
- **Wajib:** Git branch dan merge, commit message yang jelas, `.gitignore` untuk data dan rahasia, pull request dan code review sederhana, `pytest` (fungsi test, `assert`, fixture, `parametrize`), test untuk transformasi data dan pipeline, pre-commit dasar (`ruff`)
- **Fokus ujian:** menjaga kualitas kode dengan pengujian otomatis yang benar-benar menangkap bug transformasi data

## 📊 Portfolio #1

#### `portfolio_ml_modular` — Portfolio #1: Modular ML Repository
- **Wajib:** masalah dan dataset nyata, pipeline anti-leakage, model GBDT dengan evaluasi dan kalibrasi, kode modular di `src/`, test `pytest`, satu perintah untuk menjalankan ulang, README bahasa Inggris (problem, decisions, results, limitations), publikasi di GitHub
- **Fokus penilaian:** rubrik portfolio di `system/03_rubrik_validasi.md`

---

# 🌍 WORLD 4 — DEEP LEARNING & ASYNC MODEL SERVING

## 🧠 PyTorch Terapan

#### `dl_nn_autograd` — Tensor, Autograd & Training Loop
- **Wajib:** tensor dan device (CPU/GPU), autograd (`requires_grad`, `backward`), `nn.Module`, loss function dan optimizer, `Dataset`/`DataLoader`, training loop dan validation loop, debugging training (overfit satu batch, cek gradien, learning rate), mixed precision (`torch.autocast`, `GradScaler`)
- **Fokus ujian:** menulis dan mendiagnosis training loop PyTorch dari nol tanpa bug diam-diam

#### `dl_transfer_tracking` — Transfer Learning, Experiment Tracking & Profil Inferensi
- **Wajib:** transfer learning model pretrained (vision atau teks), fine-tuning vs freeze, augmentasi data, checkpoint dan resume (`state_dict`), experiment tracking ringan (MLflow atau W&B), training di Kaggle GPU dengan batas waktu, profil latensi dan biaya inferensi, ekspor model untuk serving
- **Fokus ujian:** mengatur eksperimen Kaggle yang aman timeout, mencatat metrik terstruktur, dan mengukur latensi inferensi

## 🛠️ Software Engineering Level 2

#### `python_async_httpx` — Async Python & httpx
- **Wajib:** `async`/`await`, `asyncio.run`, `asyncio.gather`, `httpx.AsyncClient`, timeout, retry dengan exponential backoff, rate limit dan `asyncio.Semaphore`, sync vs async (kapan dipakai)
- **Fokus ujian:** menangani panggilan HTTP konkuren dengan aman terhadap timeout dan rate limit

#### `fastapi_serving` — FastAPI Model Serving
- **Wajib:** routing (`@app.get`, `@app.post`), request dan response model Pydantic v2, validasi dan error handling (`HTTPException`), dependency injection (`Depends`), memuat model saat startup (lifespan), endpoint async, streaming response (SSE), test endpoint dengan `TestClient`
- **Fokus ujian:** membangun API inferensi async yang tervalidasi skema, tahan error, dan teruji otomatis

#### `docker_dasar` — Docker Dasar
- **Wajib:** image vs container, `Dockerfile` (`FROM`, `COPY`, `RUN`, `CMD`), `.dockerignore`, multi-stage build ramping, environment variables saat runtime, `docker build`/`docker run`, port mapping, batas memori Docker Desktop (WSL2) di laptop 8 GB
- **Fokus ujian:** mengemas satu layanan FastAPI ke image ramping yang berjalan konsisten lintas mesin

## 📊 Portfolio #2

#### `portfolio_dl_serving` — Portfolio #2: Deployed Model-as-a-Service API
- **Wajib:** model DL hasil fine-tuning di Kaggle, API FastAPI async dengan validasi Pydantic, Dockerfile ramping, test `pytest` untuk endpoint, pengukuran latensi, README bahasa Inggris (architecture, decisions, limitations), publikasi di GitHub
- **Fokus penilaian:** rubrik portfolio di `system/03_rubrik_validasi.md`

---

# 🌍 WORLD 5 — AI ENGINEERING, AGENTIC SYSTEMS & MINI-JARVIS

## 🚀 LLM, Workflows & Context Engineering

#### `llm_api_structured` — LLM API & Structured Output
- **Wajib:** konsep LLM (token, context window, temperature), panggilan API dengan SDK resmi, structured output dengan skema Pydantic, error handling API (rate limit, retry), estimasi token dan biaya, perbandingan model cloud vs model lokal kecil
- **Fokus ujian:** memperoleh output JSON tervalidasi dengan estimasi biaya dan penanganan gagal API yang rapi

#### `workflows_context_caching` — Workflows, Context Engineering & Prompt Caching
- **Wajib:** prompt chaining, routing, parallelization, evaluator-optimizer, workflow vs agent (kapan memakai agent), context engineering (system prompt terstruktur, memilih konteks), compaction dan ringkasan sesi panjang, prompt caching
- **Fokus ujian:** memilih pola workflow paling sederhana yang efektif dan mengelola anggaran konteks agar hemat biaya

## 📚 Dokumen, RAG & Memori

#### `doc_extraction_structured` — Ekstraksi Dokumen Terstruktur
- **Wajib:** parsing PDF dan tabel (Docling atau parser setara), OCR/vision model untuk foto dokumen, chunking berbasis struktur dokumen, ekstraksi field ke JSON tervalidasi Pydantic, validasi aturan bisnis (total, tanggal), antrean review manusia untuk kasus gagal
- **Fokus ujian:** mengubah dokumen kotor (PDF/invoice/tabel) menjadi data terstruktur tervalidasi dengan jalur exception manusia

#### `hybrid_rag_sqlite` — Hybrid RAG di SQLite
- **Wajib:** kapan context stuffing cukup vs RAG, embedding, BM25 dengan SQLite FTS5, vector search dengan `sqlite-vec`, Reciprocal Rank Fusion, reranking, contextual retrieval, evaluasi retrieval (recall@k, MRR)
- **Fokus ujian:** membandingkan baseline vector-only vs hybrid search + reranking dengan metrik retrieval terukur

#### `agent_memory_tiers` — Memori Agen Bertingkat
- **Wajib:** working memory, episodic memory, semantic memory, procedural memory, skema SQLite untuk memori, distilasi fakta dari percakapan, pengambilan memori relevan saat sesi baru
- **Fokus ujian:** merancang memori persisten di SQLite yang tetap ringkas dan akurat lintas sesi

## 🔌 Tools, MCP & Otomasi

#### `tool_ergonomics_mcp` — Tool Ergonomics & MCP
- **Wajib:** desain tool (nama, deskripsi, parameter), output ringkas dan paginasi, pesan error yang bisa ditindaklanjuti model, loop tool calling dengan SDK mentah, MCP server/client, transport `stdio` dan Streamable HTTP, scope izin tool
- **Fokus ujian:** membangun satu loop tool calling bersih dan satu server MCP modern yang ramah token dan jelas error-nya

#### `workflow_automation_freelance` — Integrasi Workflow & Otomasi
- **Wajib:** webhook masuk dan keluar, n8n (trigger, node kode, self-hosted), FastAPI sebagai backend kustom, job terjadwal, idempotensi dan retry, approval manusia sebelum aksi, scoping kebutuhan klien dan estimasi ROI
- **Fokus ujian:** menghubungkan otomasi workflow ke backend Python kustom yang tahan retry dan siap ditawarkan sebagai jasa teknis

## 🧪 Evals, Observability & Security

#### `evals_error_analysis` — Error Analysis & Evals
- **Wajib:** membaca trace nyata (30–100 contoh), open coding dan axial coding, taksonomi kegagalan, tes biner pass/fail, golden dataset, LLM-as-a-judge yang diselaraskan dengan label manusia, regression test di CI
- **Fokus ujian:** membangun eval harness berbasis kegagalan nyata dan memverifikasi kesepakatan evaluator otomatis terhadap label manusia

#### `observability_security_agent` — Observability & Keamanan Agen
- **Wajib:** logging dan tracing (OpenTelemetry GenAI atau Langfuse), metrik latensi dan biaya per tugas, prompt injection langsung dan tidak langsung, Lethal Trifecta, least privilege, human-in-the-loop untuk aksi berisiko, sandbox eksekusi
- **Fokus ujian:** menelusuri kegagalan agen lewat trace dan memutus risiko keamanan di level arsitektur, bukan sekadar prompt

## 👑 Capstone Mini-Jarvis v1

#### `capstone_mini_jarvis` — Capstone: Mini-Jarvis v1
- **Wajib:** backend FastAPI async, memori SQLite bertingkat, RAG hybrid atas dokumen pribadi, tools via MCP, eval harness dengan failure cases, tracing biaya dan latensi, keamanan arsitektural dan approval manusia, antarmuka web ringan, Dockerfile, README bahasa Inggris dan diagram arsitektur, demo
- **Fokus penilaian:** rubrik portfolio di `system/03_rubrik_validasi.md`

## 🎙️ Voice Jarvis *(opsional)*

Bonus opsional setelah Capstone Mini-Jarvis v1 selesai agar versi inti berbasis teks, RAG, MCP, dan memori bisa dirilis lebih cepat.

#### `voice_jarvis` — Voice Jarvis (Cloud STT-LLM-TTS)
- **Wajib:** speech-to-text cloud, text-to-speech streaming, pipeline STT-LLM-TTS vs speech-to-speech (Realtime API), voice activity detection dan turn detection, anggaran latensi, interupsi (barge-in)
- **Fokus ujian:** membandingkan trade-off latensi, biaya, dan kontrol tool calling antara pipeline modular dan Realtime API

---

## Catatan celah riset dan perkembangan ekosistem

Area berikut sengaja belum dijadikan item wajib di v3 dan hanya dipantau untuk evaluasi berkala (sesuai "Aturan Audit Roadmap" di `system/02_roadmap.md`):

- Tabular Foundation Models (misalnya TabPFN) sebagai baseline cepat di dataset kecil-menengah.
- Durable execution engine (misalnya LangGraph atau Temporal) untuk workflow multi-agen berdurasi panjang.
- Graph memory / GraphRAG untuk basis pengetahuan berskala besar ketika memori bertingkat SQLite sudah tidak mencukupi.
- Kubernetes dan orkestrasi multi-container tingkat lanjut (di luar cakupan target junior/mid Applied ML & AI Engineer).
