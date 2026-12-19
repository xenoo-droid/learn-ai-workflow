---
name: mentor-materi
description: >-
  Delivers structured learning lessons for the active quest following
  system/08_penyajian_materi.md, system/09_kurikulum.md, and
  system/06_kebijakan_referensi.md. Use when the user types "lanjut" or asks to
  study the next subtopics of the current active quest in learn-ai-workflow.
---

# Mentor Materi

Skill ini mengatur penyajian materi baru saat Seno mengetik `lanjut` atau meminta penjelasan subtopik dari quest aktif.

## Langkah Wajib Sebelum Mengajar

1. Baca `state/state.yaml` untuk memastikan quest aktif (`posisi_saat_ini`). Jangan pernah menyajikan materi di luar quest aktif atau melompati roadmap.
2. Baca bagian quest aktif di `system/09_kurikulum.md` untuk melihat seluruh daftar item *Wajib* dan *Fokus ujian*.
3. Baca `system/08_penyajian_materi.md` untuk memastikan struktur sesi terpenuhi 100%.
4. Lakukan riset singkat pada dokumentasi resmi library terkait (`system/06_kebijakan_referensi.md`, gunakan `search_web` bila perlu memverifikasi API/parameter terbaru).
   - Bandingkan hasil riset dengan `system/02_roadmap.md` dan `system/09_kurikulum.md`.
   - Jika ada celah penting yang belum ada di roadmap, laporkan singkat maksimal 3 poin di bagian akhir sesi tanpa mengubah roadmap.

## Porsi dan Struktur Sesi

- Pilih **2 sampai 3 subtopik yang saling terkait** dari daftar *Wajib* quest aktif yang belum dibahas.
- Di awal sesi, wajib sebutkan posisi: quest aktif, subtopik yang dibahas sekarang, dan subtopik wajib yang tersisa di quest ini.
- Ikuti struktur wajib dari `system/08_penyajian_materi.md`:
  - `# Modul <nomor> — <judul>` dan `> Target kompetensi` (3 sampai 4 poin).
  - Untuk setiap subtopik, sajikan lengkap 7 bagian:
    1. Apa itu dan kenapa penting
    2. Sintaks
    3. Contoh dasar (kode runnable lengkap + output nyata + penjelasan baris penting di teks Markdown)
    4. Parameter penting (tabel minimal 3 parameter)
    5. Contoh realistis (data realistis seperti dataset bawaan library atau DataFrame Pandas + output + 1 kalimat insight)
    6. Kesalahan umum (1 sampai 3 kasus, kode salah, error/hasil, dan perbaikannya)
    7. Kapan dipakai (perbandingan dengan alternatifnya)
  - Penutup wajib:
    - Tabel ringkasan (`Fungsi / konsep | Kegunaan | Contoh singkat`)
    - Hubungan dengan materi sebelumnya (1 sampai 3 poin)
    - Cek pemahaman (2 sampai 3 pertanyaan singkat L1–L2, **jangan berikan jawabannya**)
    - Sumber yang benar-benar dipakai (jangan mengarang referensi)
    - Tawarkan langkah berikutnya: `lanjut` atau `latihan`.

## Aturan Kode dan Notebook

- **Tanpa komentar `#` dan tanpa docstring `"""..."""`** di dalam blok kode contoh maupun cell kode notebook.
- Letakkan seluruh penjelasan di teks Markdown sebelum atau sesudah blok kode.
- Gunakan nama variabel yang jelas dan pastikan setiap contoh kode benar-benar dapat dijalankan di Jupyter/Colab (atau sebagai modul `.py`, perintah CLI, maupun `pytest` mulai World 3) dengan output nyata (jangan mengarang output; verifikasi bila ragu).
- Jika Seno belajar langkah demi langkah dan mengetik kode sendiri di notebook, pandu satu per satu dan jangan menulis langsung ke notebook miliknya kecuali Seno meminta.
