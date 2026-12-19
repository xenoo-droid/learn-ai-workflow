# Guide Learn AI Workflow

Panduan harian memakai sistem belajar **Learn A.I Workflow** (target: **Data Scientist to Applied ML & AI Engineer**) di **Google Antigravity** dengan catatan yang tersambung longgar ke vault Obsidian.

**Aturan induknya:** progres hidup di repo (`state/state.yaml`), catatan hidup di vault Obsidian. Keduanya terpisah, disambungkan satu arah lewat command `catat`.

---

## Pembagian rumah

| Tempat | Isi | Sifat |
|---|---|---|
| Repo `learn-ai-workflow` | Aturan mentor, roadmap, `state/state.yaml`, `state/dashboard.md`, `state/evidence/`, notebook latihan (`notebooks/`), proyek portofolio (`projects/`) | Publik di GitHub, sumber kebenaran progres |
| Vault Obsidian (`Data Scientist Material`) | Catatan mentah hasil sesi (`00 Inbox`), catatan konsep (`01 Konsep`), peta (`02 Peta`), rujukan (`03 Rujukan`) | Pribadi di OneDrive, khusus catatan belajar |

**Yang tidak boleh tercampur:**
- Catatan di Obsidian (status `draft` / `selesai`) tidak pernah mengubah progres di `state/state.yaml`.
- Mentor tidak pernah mengedit `state/state.yaml` atau `state/dashboard.md` secara manual. Semua perubahan progres wajib lewat `tools/simpan.py`.
- Notebook latihan tetap di `notebooks/` agar bisa diverifikasi otomatis oleh `tools/cek_notebook.py`, dan bukti proyek Python mulai World 3 disimpan di `src/` atau `projects/` beserta tes `pytest`.

---

## Daftar command di Antigravity

Saat membuka repo ini di Antigravity, hook `SessionStart` (`.agents/hooks.json`) otomatis menyuntikkan posisi quest aktif, antrean review, dan konsep lemah di awal sesi.

| Command | Skill | Kegunaan |
|---|---|---|
| `cek progres` | `mentor-progres` | Menampilkan `state/dashboard.md` lokal, daftar review jatuh tempo, dan konsep lemah |
| `lanjut` | `mentor-materi` | Mempelajari 2–3 subtopik terkait dari quest aktif sesuai `system/09_kurikulum.md` dan `system/08_penyajian_materi.md` |
| `catat` | `mentor-catat` | Menyimpan materi sesi `lanjut` terakhir sebagai file mentah baru ke `00 Inbox` vault Obsidian |
| `latihan` | `mentor-evaluasi` | Ujian validasi quest aktif: 3–5 soal + 1 challenge (atau 3 soal + 1 challenge L3 untuk modul review) |
| `review` | `mentor-evaluasi` | Retrieval review fleksibel kapan saja (2–3 soal tanpa catatan, mode `independent`) pada modul yang sudah selesai |
| `save` | `mentor-progres` | Merangkum sesi ujian/review dan membuat draft Evidence Entry ke file sementara `entri.yaml` |
| `prepare commit` | `mentor-progres` | Menjalankan simulasi `simpan.py --berkas entri.yaml --dry` (cek rubrik, cakupan, skor, serta notebook atau `pytest` mulai World 3) |
| `commit progres` | `mentor-progres` | Menjalankan `simpan.py --berkas entri.yaml` setelah disetujui Seno: update state, satu commit, dan push |

---

## Alur satu siklus belajar

```text
1. cek progres     → lihat quest aktif dan antrean review
2. lanjut          → pelajari 2–3 subtopik, praktikkan di notebooks/ (atau src/ dan projects/ mulai World 3)
3. catat           → (opsional) simpan materi sesi ke 00 Inbox vault Obsidian
4. latihan         → kerjakan 3–5 soal + 1 challenge di notebook repo (atau modul .py + pytest mulai World 3)
5. save            → mentor menyusun draft entri.yaml
6. prepare commit  → simulasi --dry, cek rubrik & Restart-Run-All notebook (atau pytest mulai World 3)
7. commit progres  → setelah disetujui Seno, state lokal & GitHub sinkron
```

Untuk retrieval review modul lama, alurnya sama tanpa langkah `lanjut`/`catat`:
`review` → `save` → `prepare commit` → setujui → `commit progres`.

---

## Cara kerja command `catat` (sambungan ke Obsidian)

1. Lokasi vault dibaca dari file lokal `.vault.local` di akar repo (satu baris berisi path root vault, sudah masuk `.gitignore` agar tidak ikut ter-commit).
2. Saat kamu ketik `catat`, skill `mentor-catat` mengambil materi sesi `lanjut` terakhir dan menulis satu file baru ke `<vault>\Data Scientist Material\00 Inbox\<Topik sesi> (mentah).md`.
3. Setiap catatan hasil `catat` diberi properti YAML di bagian atas:
   - `status: draft`
   - `sumber: mandiri`
   - `aliases: []`
   - `modul:` id modul dari `state/state.yaml`
   - `quest:` id quest aktif saat sesi
   - `tanggal:` tanggal sesi (`YYYY-MM-DD`)
4. **Pagar keamanan:** mentor hanya boleh membuat file baru di `00 Inbox`. Jika nama file sudah ada, mentor berhenti dan bertanya — tidak menimpa, mengedit, atau menghapus file lain di vault.
5. **Pemecahan ke konsep:** mentor tidak otomatis memecah catatan ke `01 Konsep`. Biarkan di `00 Inbox` sampai muncul salah satu dari tiga pemicu di Guide vault, lalu pecah sendiri (atau minta bantuan khusus saat siap).

---

## Lima status progres dan syarat naik

Aturan lengkapnya ada di [`system/03_rubrik_validasi.md`](../system/03_rubrik_validasi.md). Ringkasnya:

| Status | Arti | Syarat utama |
|---|---|---|
| **Learned** | Materi dipelajari, belum lulus ujian | Sesi materi selesai |
| **Validated** | Lulus ujian validasi | Skor gabungan ≥ 80% (50% soal + 50% challenge), jelaskan alasan 2 keputusan, cakupan item Wajib lengkap, bukti lolos `Restart & Run All` (`.ipynb`) atau `pytest` (`.py` mulai World 3), mode AI dicatat (`independent` / `assisted` / `review`) |
| **Retained** | Masih ingat di konteks baru tanpa catatan | Retrieval review kapan saja, 2–3 soal konteks baru, skor ≥ 80%, mode wajib `independent` |
| **Mastered** | Terbukti dipakai mandiri di dunia nyata | Dari status Retained, terbukti mandiri (`independent`) di ≥ 2 konteks berbeda |
| **Validated (legacy)** | Selesai sebelum rubrik ada | Bukti lama ditemukan atau lulus retrieval review |

Jika ujian belum lulus (< 80%), status tidak turun dan boleh mengulang kapan saja dengan soal berbeda. Modul bertanda `opsional` (`sql_analitik_magang` di World 2 dan `voice_jarvis` di World 5) tidak memblokir quest wajib dan boleh divalidasi kapan saja setelah posisinya dilewati quest aktif atau setelah seluruh modul wajib selesai.

---

## Aturan kode dan notebook

- Di semua contoh kode materi dan cell kode notebook `.ipynb`, **jangan pakai komentar `#`** dan **jangan pakai docstring `"""..."""`**. Taruh penjelasan di cell Markdown bernomor sebelum cell kode.
- Pada file `.py` proyek/framework pendamping (mulai World 3), komentar `#` hanya diizinkan pada baris 1 (judul program) dan tepat 1 baris judul di atas tiap `def`/`class` pada indentasi sama, tanpa komentar inline, tanpa komentar body, dan tanpa docstring.
- Mulai World 3, `README.md` proyek `portfolio`/`capstone` ditulis dalam bahasa Inggris.
- Notebook bukti disimpan di subfolder `notebooks/` beserta file data pendukungnya (atau mengambil dari `assets/data/`).
- Sebelum `prepare commit`, pastikan notebook bersih saat dijalankan lewat *Kernel → Restart & Run All* tanpa error. Cell yang memang sengaja memicu error diberi tag `raises-exception`.

---

## Perintah CLI praktis

Jalankan dari akar repo di PowerShell:

```powershell
python tools\progress.py check                    # cek konsistensi state
python tools\progress.py dashboard                # tampilkan dashboard
python tools\progress.py due                      # daftar modul selesai & prioritas review
python tools\progress.py cakupan <id_quest>       # daftar item Wajib suatu quest
python tools\progress.py statistik                # tren skor & konsep lemah
python tools\cek_notebook.py                      # jalankan ulang notebook bukti
python tools\simpan.py --berkas entri.yaml --dry  # simulasi simpan progres
python tools\simpan.py --berkas entri.yaml        # simpan, commit, dan push
python -m unittest discover -s tests -v           # jalankan seluruh tes repo
```

Jalur cadangan jika tidak memakai mentor untuk commit: double-click `Simpan Progres.bat` (membaca YAML dari clipboard) atau kirim entri lewat `state/inbox/` (diproses GitHub Actions). Rincian simpan progres ada di [`docs/panduan_save_progres.md`](panduan_save_progres.md).

---

## Setup di perangkat baru

```powershell
git clone https://github.com/xenoo-droid/learn-ai-workflow.git
cd learn-ai-workflow
pip install -r requirements.txt
```

Untuk mengaktifkan command `catat`, buat file `.vault.local` di akar repo berisi satu baris path menuju root vault Obsidian di perangkat tersebut, misalnya:

```text
C:\Users\Codext\OneDrive\Dokumen\Obsidian
```

---

## Peta dokumen penting

- [`AGENTS.md`](../AGENTS.md) — aturan ketat mentor dan peta skill Antigravity
- [`system/01_constitution.md`](../system/01_constitution.md) — konstitusi tertinggi sistem
- [`system/02_roadmap.md`](../system/02_roadmap.md) — Roadmap v3 (5 World)
- [`system/03_rubrik_validasi.md`](../system/03_rubrik_validasi.md) — syarat naik status dan aturan skor
- [`system/07_alur_kerja_command.md`](../system/07_alur_kerja_command.md) — detail teknis setiap command
- [`system/08_penyajian_materi.md`](../system/08_penyajian_materi.md) — standar 7 bagian per subtopik sesi `lanjut`
- [`system/09_kurikulum.md`](../system/09_kurikulum.md) — daftar item Wajib dan fokus ujian per quest
- [`docs/panduan_save_progres.md`](panduan_save_progres.md) — panduan detail `save` sampai `commit progres`
- [`docs/changelog.md`](changelog.md) — riwayat perubahan sistem
