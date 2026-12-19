# 📂 Projects

Folder ini berisi seluruh project yang dibuat selama perjalanan belajar AI Workflow.

## Tujuan

Setiap project di folder ini adalah bukti praktik dari roadmap belajar. Project dipakai untuk mengubah teori menjadi hasil yang bisa dilihat, dijalankan, dan dipresentasikan.

Mulai **World 3** pada Roadmap v3 (`system/02_roadmap.md`), proyek portofolio dan capstone menggunakan tata letak modular (`src/` + `tests/` + `pyproject.toml` + `README.md` berbahasa Inggris):

```text
projects/nama-proyek/
├── README.md
├── pyproject.toml
├── uv.lock
├── data/
├── src/
├── tests/
├── Dockerfile
└── output/
```

## Aturan

- Satu folder untuk satu project.
- Wajib memiliki `README.md` (bahasa Inggris mulai World 3).
- Jelaskan tujuan, dataset, cara menjalankan, hasil evaluasi, failure cases, dan keterbatasan.
- Pada file `.py` proyek, komentar `#` hanya diizinkan pada baris 1 (judul program) dan 1 baris judul di atas tiap `def`/`class`, tanpa komentar inline/body/docstring.
- Simpan file mentah dan output terpisah.
- Nama folder harus singkat dan jelas.
