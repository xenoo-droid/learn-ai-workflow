---
dokumen: rubrik_validasi
versi: 1.3
tanggal: 2026-12-19
peran: Menjawab "kapan sebuah modul boleh naik status?" Dibaca oleh mentor AI dan oleh tools/progress.py.
otoritas: Di bawah constitution.md, di atas protokol_mentor.md
---

# Rubrik Validasi

Rubrik ini menentukan kapan sebuah modul boleh naik status. Aturannya bersifat **constraint**, bukan saran. Perubahan rubrik hanya sah dengan persetujuan eksplisit Seno.

## 1. Lima status

| Status | Arti | Syarat naik |
|---|---|---|
| **Learned** | Materi dan latihan terpandu selesai, belum diuji | Materi selesai dipelajari |
| **Validated** | Lulus ujian validasi | Lihat bagian 3 |
| **Retained** | Masih bisa di konteks baru tanpa catatan dan tanpa bantuan AI | Lihat bagian 5 |
| **Mastered** | Terbukti dipakai mandiri di situasi baru | Lihat bagian 6 |
| **Validated (legacy)** | Dinyatakan selesai sebelum rubrik ini ada; bukti belum terdokumentasi | Lihat bagian 7 |

Istilah `COMPLETED` tidak dipakai lagi. Skor tinggi atau challenge yang sukses tidak otomatis berarti Retained atau Mastered.

## 2. Bentuk ujian per tipe modul

| Tipe modul | Contoh | Bentuk ujian validasi |
|---|---|---|
| Quest materi | Scatter Plot, groupby() | 3–5 soal + 1 challenge (sesuai aturan sesi "latihan") |
| Review modul | Matplotlib Review | 1 challenge transfer Level 3 pada dataset baru yang memakai ≥2 skill sebelumnya + 3 soal retrieval |
| Portfolio | Data Analysis Report | Proyek lengkap + README + refleksi (apa masalahnya, keputusan, keterbatasan) |

Level soal: **L1** terpandu, **L2** terapan (memilih konsep sendiri), **L3** transfer (masalah baru, pendekatan dipilih sendiri). Setiap ujian memuat minimal satu soal L2 (atau L3), dan semakin tinggi World, semakin banyak L3.

Jumlah soal yang diperiksa script: quest materi **3–5 soal + 1 challenge**; review modul **tepat 3 soal + 1 challenge L3**; retrieval **2–3 soal tanpa challenge**.

## 3. Syarat Validated

Semua syarat harus terpenuhi:

1. **Akurasi ≥ 80%** pada skor gabungan (soal 50%, challenge 50%). Challenge tidak punya gerbang terpisah: bila challenge kurang berhasil, dampaknya cukup tercermin di skor gabungan.
2. **Pemahaman:** Seno menjelaskan alasan dari **dua keputusan** yang ia ambil (bukan hanya sintaks).
3. **Bukti tersimpan:** file bukti yang bisa dibuka dan diverifikasi kembali, dirujuk di Evidence Entry. Dua bentuk bukti yang sah:
   - **Notebook `.ipynb`** (utama di World 1–2 dan eksperimen ML/DL): wajib **bisa dijalankan ulang dari awal sampai akhir** (*Restart & Run All*) tanpa error, dengan file datanya tersimpan di samping notebook. Sel yang memang sengaja menampilkan error diberi tag `raises-exception`. `tools/simpan.py` dan workflow GitHub `notebook` menjalankannya ulang untuk memastikan.
   - **Proyek atau skrip Python `.py`** (mulai World 3–5): tersimpan di dalam repo (`src/` atau `projects/`), dapat dijalankan ulang, dan melampirkan hasil kelulusan `pytest` (dijalankan mentor saat `prepare commit`). Untuk modul bertipe `portfolio` dan `capstone` mulai World 3, wajib menyertakan `README.md` berbahasa Inggris.
4. **Cakupan lengkap:** kolom `cakupan` memuat **semua** item *Wajib* quest itu di `system/09_kurikulum.md`. Untuk modul review, `cakupan` berisi id quest yang dipakai di challenge (minimal sesuai angka "≥N" di kurikulumnya; bila tidak disebut, minimal 2).
5. **Rekaman ujian:** kolom `ujian` mencatat setiap soal (level, pertanyaan, skor) dan challenge (level, deskripsi, skor). Script menghitung ulang skor gabungan dari rekaman ini; `skor_persen` yang berbeda lebih dari 1 poin ditolak.

Syarat 4 dan 5 berlaku untuk validasi quest aktif (materi dan review). Modul legacy yang naik karena bukti lama ditemukan (bagian 7) tidak wajib mengisinya, dan Portfolio dinilai dengan rubrik portfolio.

Jika tidak lulus: status tetap Learned. Mentor memberi umpan balik, dan Seno boleh mengulang kapan saja dengan soal berbeda, tanpa batas jumlah percobaan. Rubrik ini dibuat untuk belajar otodidak: tujuannya mendiagnosis, bukan menghukum.

## 4. Mode bantuan AI

Tiga mode, selalu **dicatat** di Evidence Entry:

- **Independent**: Seno mencoba sendiri sepenuhnya.
- **Assisted**: AI memberi hint, debugging, atau umpan balik terarah.
- **Review**: AI mengkritik solusi yang sudah selesai.

Aturan:
- Untuk **Validated**, bantuan AI fleksibel (tidak dibatasi), tetapi modenya wajib dicatat dan keluaran AI tidak dianggap benar otomatis.
- Untuk **Retained** dan **Mastered**, mode wajib **Independent**. Mengingat dengan bantuan AI tidak membuktikan retensi.

## 5. Syarat Retained (retrieval review)

- Bisa dilakukan **kapan saja** pada modul yang sudah selesai (`validated_legacy`, `validated`, atau `retained`), tanpa wajib menunggu jeda 7 hari.
- 2–3 soal **retrieval** tanpa membuka catatan, pada **konteks baru** (bukan contoh yang sama dengan saat belajar). Soal diambil dari item *Wajib* modulnya (`cakupan` minimal satu item) dan diutamakan dari `konsep_lemah` modul itu di `state.yaml`. Rekaman `ujian` wajib; skornya rata-rata soal.
- Akurasi **≥ 80%**, mode **Independent**.
- Penanda prioritas (`review_berikutnya`): H+7 setelah tanggal Validated dan H+30 untuk konfirmasi retensi tetap dicatat otomatis sebagai **penanda prioritas** di daftar review, bukan batas wajib atau kewajiban.
- Setelah konfirmasi lulus, tidak ada penanda jadwal lagi; jalur berikutnya adalah Mastered.

Jika retrieval gagal: status **tidak turun** dan pencapaian tidak dihapus. Modul diberi tanda `perlu_review`, lalu dijadwalkan ulang H+3.

## 6. Syarat Mastered

- Skill terbukti dipakai **mandiri (Independent)** di **≥ 2 konteks berbeda** (dataset atau masalah berbeda), misalnya challenge L3 atau proyek portofolio.
- Bukti dirujuk dari kedua konteks.
- Hanya modul berstatus Retained yang boleh naik ke Mastered.

## 7. Aturan Validated (legacy)

- Tetap **dihitung sebagai progres selesai**. Tidak ada pencapaian yang hilang.
- Ada dua jalan keluar:
  - Bukti lama ditemukan dan ditambahkan → naik menjadi **Validated**.
  - Lulus retrieval review (bagian 5) → naik langsung menjadi **Retained**, karena retrieval itu sendiri adalah bukti baru.
- Modul legacy otomatis masuk antrean review.

## 7a. Aturan modul opsional (`opsional: true`)

- Modul opsional tidak pernah memblokir quest wajib berikutnya maupun membuka/mengunci World.
- Modul opsional **tidak** boleh divalidasi selama posisinya masih berada di depan quest aktif.
- Setelah quest aktif melewati posisi modul opsional (atau setelah seluruh modul wajib selesai), modul opsional boleh divalidasi kapan saja tanpa menggeser quest aktif.
- Validasi modul opsional tetap tunduk pada seluruh syarat rubrik yang sama: `cakupan`, rekaman `ujian`, `pemahaman`, mode AI tercatat, bukti tersimpan, dan ambang ≥ 80%.

## 8. Evidence Entry (bukti wajib)

Setiap perubahan status harus disertai satu entri dengan kolom berikut:

| Kolom | Isi |
|---|---|
| id | Pengenal unik, contoh `2026-10-22-matplotlib-review` |
| modul | `id` modul/quest di `state/state.yaml` (contoh `savefig`) |
| tanggal | YYYY-MM-DD |
| jenis | `validasi`, `retrieval`, atau `mastery` |
| skor_persen | Angka 0–100 |
| mode_ai | `independent`, `assisted`, atau `review` |
| level_soal | Ringkasan L1/L2/L3 yang diuji |
| bukti | Path file atau tautan commit |
| pemahaman | Dua keputusan beserta alasannya |
| konteks | Khusus `mastery`: minimal dua konteks berbeda beserta bukti masing-masing |
| cakupan | Item *Wajib* yang diuji, disalin dari `system/09_kurikulum.md` (lihat bagian 3 dan 5). Daftar siap salin: `python tools/progress.py cakupan <id>` |
| ujian | `soal:` daftar `{level, pertanyaan, skor}`; `challenge:` `{level, deskripsi, skor}` (validasi saja). Boleh ditambah `jawaban` atau `catatan` singkat per soal |
| kesalahan | Opsional. Konsep yang masih lemah, format `"konsep: catatan singkat"`. Dicatat ke `konsep_lemah` modul itu, juga bila ujian tidak lulus |
| teratasi | Opsional. Nama konsep lemah lama yang kini sudah dikuasai; dihapus dari `konsep_lemah` |
| keputusan | Status baru yang diusulkan; tulis `tetap` bila ujian tidak lulus |

`tools/progress.py` menghitung sendiri hasil akhirnya. Bila `keputusan` tidak sama dengan hasil perhitungan, entri ditolak.

## 8a. Konsep lemah

`konsep_lemah` di `state.yaml` adalah daftar konsep per modul yang pernah salah di ujian (dari kolom `kesalahan`). Daftar ini tidak memengaruhi status dan tidak menurunkan apa pun; gunanya mengarahkan retrieval review ke bagian yang paling perlu diulang. Konsep keluar dari daftar lewat kolom `teratasi` setelah Seno menjawabnya dengan benar di ujian berikutnya. Ringkasannya: `python tools/progress.py statistik`.

## 9. Siapa yang boleh mengubah state?

- **Mentor AI** hanya **mengusulkan** Evidence Entry. Mentor tidak pernah mengubah `state.yaml` dan tidak boleh mengklaim progres dari ingatannya sendiri.
- **tools/progress.py** memeriksa aturan di atas lalu menulis `state.yaml`.
- **Seno** menyetujui dan melakukan commit.
- Jika ingatan mentor bertentangan dengan `state.yaml`, yang berlaku adalah `state.yaml`.

## 10. Yang dilarang

- Menaikkan status karena topik "pernah dibahas".
- Melompati modul atau World yang masih terkunci.
- Menghapus atau menurunkan status yang sudah tervalidasi.
- Mengubah format dashboard di luar spesifikasi yang disetujui.
