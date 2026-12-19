# Arsip Roadmap v2

Folder ini menyimpan snapshot lengkap **Roadmap v2** (*Data Scientist / Data Analyst yang AI-native*) sebelum dimigrasikan ke **Roadmap v3** (*Data Scientist to Applied ML & AI Engineer*) pada **2026-12-19**.

Isi folder ini hanya untuk riwayat. Aturan aktif ada di `system/`, dan progres aktif ada di `state/`. Folder `notebooks/` dan `state/evidence/` tidak dipindahkan agar seluruh path bukti historis tetap utuh.

## Isi snapshot

| Berkas | Asal sebelum migrasi |
|---|---|
| `01_constitution_v2.1.md` | `system/01_constitution.md` (v2.1) |
| `02_roadmap_v2.md` | `system/02_roadmap.md` (Roadmap v2) |
| `09_kurikulum_v1.1.md` | `system/09_kurikulum.md` (v1.1) |
| `portfolio_v2.md` | `docs/portfolio.md` |
| `state_v2_2026-10-30.yaml` | `state/state.yaml` (checkpoint 2026-10-30) |
| `dashboard_v2_2026-10-30.md` | `state/dashboard.md` (checkpoint 2026-10-30) |

## Alasan migrasi (2026-12-19)

1. Arah karier dan misi jangka panjang Seno bergeser dari *AI-Enhanced Data Professional* menjadi transisi mulus **Data Scientist to Applied ML & AI Engineer** menuju sistem asisten pribadi seperti Mini-Jarvis.
2. Riset pasar kerja, standar teknis AI Engineering, dan permintaan freelance 2025–2026 menunjukkan celah penting yang belum menjadi inti di Roadmap v2: async Python & `httpx`, Pydantic v2, FastAPI, Docker, `pytest`, workflows-first, context engineering & prompt caching, ekstraksi dokumen terstruktur, hybrid RAG + reranking, memori bertingkat, MCP modern (`stdio` / Streamable HTTP), otomasi workflow/webhook, evals berbasis error analysis, observability, dan keamanan arsitektural (*Lethal Trifecta*).
3. Kurikulum S1 Sains Data Telkom University Surabaya (Semester 4–6) sudah menanggung sebagian besar materi DA/DS dan fondasi teori (Analisa Data, Metode Visualisasi Data, Pembelajaran Mesin, Perancangan Aplikasi Sains Data, Sistem Operasi, PBO, Big Data, Penambangan Teks, Cloud Azure AZ-900/DP-100, serta NoSQL/Vector DB).

## Modul dan quest v2 yang diparkir atau digantikan

Tidak ada progres tervalidasi yang dihapus. Seluruh item berikut saat migrasi masih berstatus `belum` (terkunci) dan diparkir karena ditanggung mata kuliah kampus, dirampingkan, atau digantikan struktur v3:

- **Seaborn (sisa dirampingkan):** `seaborn_regression`, `seaborn_grids`, `seaborn_aesthetics`
- **World 2 lain:** `jupyter_notebook_markdown`, `web_scraping`, `sql_select_where`, `sql_groupby_agg`, `sql_join_subquery`, `sql_relational_sqlite`, `sql_postgresql`, `statistika_terapan` (`stat_terapan_deskriptif`, `stat_terapan_inferensi`), `ai_untuk_data` (`ai_python_sql`, `ai_debugging`, `ai_eda_cleaning`, `ai_viz_docs_insight`), `data_storytelling` (`story_struktur_insight`, `story_visual_penjelas`), `portfolio_1`
- **World 3 lama (Matematika & Statistika sebagai World pengunci):** `linear_algebra` (`la_vektor_matriks`, `la_dot_product`, `la_eigen`), `calculus` (`calc_derivative`, `calc_gradient`), `statistics` (`stat_deskriptif`, `stat_distribusi_sampling`, `stat_korelasi_kovarians`), `probability` (`prob_dasar`, `prob_bersyarat_bayes`), `optimization`, `ai_literacy`, `portfolio_math`
- **World 4 lama:** `ml_fundamentals` (`mlf_konsep`, `mlf_preprocessing`), `supervised_learning` (`sl_regresi_linear`, `sl_logistic`, `sl_tree_forest`, `sl_knn_svm`), `unsupervised_learning` (`ul_kmeans`, `ul_pca`), `ml_evaluation` (`ev_klasifikasi`, `ev_regresi`, `ev_cross_validation`), `scikit_learn` (`sk_api_pipeline`, `sk_model_selection`), `se_formal` (`se_struktur_modular`, `se_testing_logging`), `portfolio_2`
- **World 5 lama:** `neural_network` (`nn_perceptron_mlp`, `nn_forward_backprop`), `deep_learning` (`dl_cnn`, `dl_rnn_lstm`, `dl_transformer_attention`, `dl_transfer_learning`), `dl_framework` (`fw_tensor_autograd`, `fw_training_loop`), `portfolio_3`
- **World 6 lama:** `genai_fundamentals` (`gf_llm_token_embedding`, `gf_attention_generation`, `gf_prompting_rag_ft`), `prompt_context` (`pc_prompting`, `pc_context`), `llm_api` (`api_dasar`, `api_structured_coding`), `rag` (`rag_konsep`, `rag_pipeline`), `workflow_vs_agent` (`wa_workflow`, `wa_agent`), `ai_automation` (`auto_konsep_n8n`, `auto_integrasi`), `ai_evaluation`, `guardrails_hitl`, `observability`, `mcp`, `deployment` (`dep_streamlit`, `dep_api_hosting`), `capstone`
