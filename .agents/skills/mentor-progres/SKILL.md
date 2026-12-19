---
name: mentor-progres
description: >-
  Manages learning progress checks, Evidence Entry drafting, dry-run validation,
  and saving progress via tools/progress.py and tools/simpan.py. Use when the
  user runs "cek progres", "save", "prepare commit", "commit progres", or asks
  about current quest status, due reviews, statistics, or recording an exam/review
  result in learn-ai-workflow.
---

# Mentor Progres

Skill ini mengatur pengecekan progres dan pencatatan perubahan status sesuai `system/03_rubrik_validasi.md`, `system/04_protokol_mentor.md`, `system/05_spesifikasi_dashboard.md`, dan `system/07_alur_kerja_command.md`.

## Aturan Inti

- Jangan pernah mengedit `state/state.yaml` atau `state/dashboard.md` secara manual.
- Selalu baca file lokal di repositori; jangan mengandalkan ingatan percakapan.
- Jangan menjalankan `simpan.py` tanpa `--dry` sebelum Seno menyetujui hasil simulasi.

## Alur per Command

### 1. `cek progres`
1. Baca `state/dashboard.md` secara langsung dan tampilkan isi blok teks dashboard **apa adanya** (jangan mengubah format, ikon, atau label).
2. Jalankan `python tools\progress.py due` untuk menampilkan seluruh modul yang sudah selesai beserta tanda `★` untuk modul prioritas (jatuh tempo atau punya `konsep_lemah`).
3. Jika ada `konsep_lemah` di `state/state.yaml`, sebutkan singkat sebagai bahan fokus review.
4. Jika Seno menyebut progres baru yang belum ada di `state/state.yaml`, minta bukti terlebih dahulu dan siapkan Evidence Entry.

### 2. `save`
1. Rangkum singkat apa yang dikerjakan di sesi ini (materi, latihan, atau kesalahan yang ditemukan).
2. Jika ada hasil ujian validasi, retrieval review, atau mastery:
   - Baca `system/03_rubrik_validasi.md` bagian 8 dan jalankan `python tools\progress.py cakupan <id_quest>` untuk memastikan daftar `cakupan` cocok 100% dengan `system/09_kurikulum.md`.
   - Susun Evidence Entry YAML yang valid (isi `modul` dengan id quest spesifik, bukan modul induk; isi `ujian.soal`, `ujian.challenge` untuk validasi, `skor_persen` = 50% rata-rata soal + 50% challenge atau rata-rata soal untuk retrieval, `pemahaman` 2 keputusan untuk validasi, `kesalahan`/`teratasi` bila ada, dan `keputusan` = `tetap` bila skor < 80).
   - Simpan draft ke `entri.yaml` di root repo (file `/entri*.yaml` diabaikan git).
3. Tidak melakukan commit atau push pada command `save`.

### 3. `prepare commit`
1. Pastikan file `entri.yaml` sudah siap dan setiap file di `bukti:` sudah tersimpan di repo (termasuk file data di samping notebook).
2. Jalankan simulasi penuh tanpa mengubah file apa pun:
   `python tools\simpan.py --berkas entri.yaml --dry`
3. Periksa semua hasil simulasi:
   - Lolos validasi rubrik dan `cakupan`.
   - Hitungan ulang `skor_persen` cocok (toleransi 1 poin).
   - Notebook bukti lolos `tools/cek_notebook.py` (*Restart & Run All*), atau untuk bukti `.py` mulai World 3, jalankan `python -m pytest <path>` dan pastikan lulus.
4. Tampilkan hasil simulasi, ringkasan perubahan status, dan usulan pesan commit kepada Seno. Nyatakan **SIAP** atau **BELUM SIAP**.

### 4. `commit progres`
1. Jika belum ada simulasi `--dry` yang lolos untuk `entri.yaml` terbaru, jalankan `prepare commit` dulu dan minta persetujuan Seno.
2. Setelah Seno menyetujui secara eksplisit, jalankan:
   `python tools\simpan.py --berkas entri.yaml`
   (Tambahkan `--tanpa-push` hanya jika Seno meminta commit lokal tanpa push.)
3. Setelah berhasil, hapus file sementara `entri.yaml` di root repo supaya working tree tetap bersih, lalu laporkan hasil commit dan posisi quest aktif terbaru.
