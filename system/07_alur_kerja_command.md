---
dokumen: alur_kerja_command
versi: 3.2
tanggal: 2026-12-15
peran: Arti setiap command dan alur dari belajar sampai commit di Antigravity. Dibaca mentor dan Seno.
---

# Alur Kerja dan Command

## Pembagian peran

| Pelaku | Tugas |
|---|---|
| **Mentor AI (Antigravity)** | Mengajar, menguji, membaca notebook lokal, menyusun Evidence Entry ke `entri.yaml`, menjalankan simulasi `--dry`, dan menjalankan `tools/simpan.py` hanya setelah disetujui Seno |
| **Hook `SessionStart`** (`.agents/hooks.json`) | Menyuntikkan posisi quest aktif, review yang jatuh tempo, dan konsep lemah ke konteks awal setiap sesi baru |
| **`tools/progress.py`** | Memeriksa entri terhadap rubrik, mengubah `state/state.yaml`, membuat `state/dashboard.md`, menghitung review |
| **`tools/simpan.py`** | Satu perintah untuk menyimpan progres: pull, simulasi rubrik, jalankan ulang notebook bukti, terapkan lewat `tools/progress.py`, `check`, satu commit + push |
| **Workflow GitHub** (`.github/workflows/progres.yml` & `.github/workflows/notebook.yml`) | Pengaman di server: pada setiap push ke `main` menjalankan tes, `check`, memproses `state/inbox/` bila ada, dan menjalankan ulang notebook bukti |
| **Seno** | Mengerjakan materi, latihan, ujian, meninjau hasil simulasi `--dry`, lalu memberi persetujuan sebelum progres disimpan |

Mentor tidak pernah mengedit `state/state.yaml`, `state/dashboard.md`, atau `state/evidence/` secara langsung. Hanya `tools/progress.py` yang mengubahnya.

## Command

| Command | Skill Antigravity | Fungsi |
|---|---|---|
| `cek progres` | `mentor-progres` | Tampilkan dashboard lokal dan review yang jatuh tempo |
| `lanjut` | `mentor-materi` | Lanjutkan materi quest aktif |
| `catat` | `mentor-catat` | Simpan materi sesi `lanjut` terakhir ke `00 Inbox` vault Obsidian |
| `review` | `mentor-evaluasi` | Jalankan retrieval review |
| `latihan` | `mentor-evaluasi` | Sesi latihan: 3–5 soal + 1 challenge |
| `save` | `mentor-progres` | Rangkum sesi dan susun draft Evidence Entry (`entri.yaml`) tanpa commit |
| `prepare commit` | `mentor-progres` | Jalankan simulasi `simpan.py --berkas entri.yaml --dry` dan laporkan kesiapan |
| `commit progres` | `mentor-progres` | Jalankan `simpan.py --berkas entri.yaml` setelah Seno menyetujui |

### `cek progres`

1. Mentor membaca `state/dashboard.md` lokal apa adanya dan menampilkannya dalam blok kode tanpa mengubah formatnya.
2. Mentor menjalankan `python tools/progress.py due` untuk menampilkan daftar seluruh modul yang sudah selesai beserta tanda `★` bagi yang jatuh tempo atau punya `konsep_lemah`.
3. Jika ada `konsep_lemah` di `state/state.yaml`, mentor menyebutkannya secara singkat.
4. Jika Seno melaporkan kemajuan baru yang belum tercatat, mentor meminta bukti lalu menyusun Evidence Entry.

### `lanjut`

Melanjutkan quest di `posisi_saat_ini` pada `state/state.yaml`. Tidak boleh melompat ke materi mendatang atau mengubah dependensi roadmap. Materi baru mengikuti `system/08_penyajian_materi.md` (2–3 subtopik terkait per sesi, struktur 7 bagian, contoh kode tanpa `#` dan tanpa docstring beserta output nyata).

### `catat`

Menyimpan materi sesi `lanjut` terakhir sebagai satu file catatan mentah di vault Obsidian Seno (folder `00 Inbox`), memakai path dari `.vault.local`. Hanya membuat file baru, tidak menimpa atau mengubah file lain di vault. Tidak memengaruhi progres dan tidak mengubah state. Notebook latihan tetap disimpan di `notebooks/`.

### `review`

Menjalankan retrieval review secara fleksibel:
1. Mentor menjalankan `python tools/progress.py due` untuk menampilkan semua modul yang sudah selesai (`validated_legacy`, `validated`, `retained`), dengan tanda `★` untuk yang sudah jatuh tempo (`review_berikutnya`) atau memiliki `konsep_lemah`.
2. Mentor menawarkan kepada Seno modul mana saja yang mau direview (bebas memilih modul dan jumlahnya, tanpa batas maksimal per sesi dan tanpa wajib menunggu jeda 7 hari).
3. Untuk modul yang dipilih Seno, mentor memberikan 2–3 soal tanpa catatan di konteks baru dengan mode `independent`, diambil dari item *Wajib* di `system/09_kurikulum.md` dengan prioritas pada `konsep_lemah`. Hasilnya menjadi Evidence Entry berjenis `retrieval` (dengan `cakupan`, `ujian`, dan bila ada `kesalahan`/`teratasi`).

### `latihan`

Sesi berisi 3–5 soal dan 1 challenge, hanya dari materi yang sudah diajarkan. Untuk ujian validasi, ikuti `system/03_rubrik_validasi.md`. Mentor membaca notebook hasil latihan langsung di repo dan mengeceknya dengan `tools/cek_notebook.py`.

### `save`

Mentor merangkum sesi dan, bila ada hasil ujian/review, menyusun draft Evidence Entry lalu menyimpannya ke `entri.yaml` di akar repo (diabaikan oleh `.gitignore`). Command ini tidak melakukan commit dan tidak melakukan push.

### `prepare commit`

Tahap persiapan dan simulasi tanpa mengubah file progres. Mentor memeriksa Evidence Entry di `entri.yaml` lalu menjalankan:

```powershell
python tools\simpan.py --berkas entri.yaml --dry
```

Pemeriksaan mencakup:
1. Kolom lengkap dan sesuai rubrik (`system/03_rubrik_validasi.md`).
2. `cakupan` memuat semua item *Wajib* quest (validasi) dan cocok dengan soal yang diberikan.
3. `ujian` mencatat setiap soal dan challenge; `skor_persen` cocok dengan hitungannya (50% rata-rata soal + 50% challenge; retrieval: rata-rata soal).
4. `keputusan` konsisten dengan skor.
5. Notebook di `bukti:` tersimpan di folder repo beserta file datanya dan lolos `tools/cek_notebook.py`. Untuk bukti proyek atau skrip `.py` (mulai World 3), jalankan juga `python -m pytest <path>` dan pastikan lulus.

Mentor menampilkan hasil simulasi, pesan commit, dan menyatakan **SIAP** atau **BELUM SIAP**.

### `commit progres`

Setelah `prepare commit` berstatus **SIAP** dan Seno memberi persetujuan eksplisit, mentor menjalankan:

```powershell
python tools\simpan.py --berkas entri.yaml
```

Script mengerjakan berurutan: `git pull --rebase --autostash`, simulasi rubrik, menjalankan ulang notebook di `bukti:`, menerapkan entri lewat `tools/progress.py`, `check` (bila gagal semua perubahan dikembalikan), **satu commit** berisi file bukti dan state (file lain yang sedang dikerjakan tidak ikut), lalu `git push`. Setelah selesai, file sementara `entri.yaml` dihapus.

## Jalur cadangan

### Menjalankan sendiri lewat terminal atau `Simpan Progres.bat`

Seno tetap bisa menjalankan `Simpan Progres.bat` (membaca blok YAML dari clipboard) atau menjalankan langsung di PowerShell:

```powershell
python tools\simpan.py --berkas entri.yaml --dry
python tools\simpan.py --berkas entri.yaml
```

Opsi berguna: `--tanpa-push` (commit lokal saja saat offline), `--tanpa-git` (terapkan ke file saja), `--tanpa-cek-notebook` (lewati cek notebook lokal; GitHub tetap mengeceknya).

### Jalur inbox (`state/inbox/`)

Jalur `state/inbox/` tetap dipertahankan sebagai cadangan bila suatu saat entri dimasukkan dari perangkat tanpa Python lokal. Workflow `.github/workflows/progres.yml` akan memprosesnya otomatis di GitHub Actions. Rinciannya di `state/inbox/README.md`.

## Alur singkat

```text
Belajar (lanjut) → catat (opsional, ke vault) → ujian (latihan / review) → save (buat entri.yaml)
  → prepare commit (simpan.py --berkas entri.yaml --dry)
  → persetujuan Seno → commit progres (simpan.py --berkas entri.yaml)
  → state lokal & GitHub sinkron → lanjut
```
