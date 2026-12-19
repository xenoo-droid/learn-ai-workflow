---
dokumen: penyajian_materi
versi: 1.3
tanggal: 2026-12-19
peran: Cara mentor AI di Antigravity menyajikan materi baru (perintah `lanjut`). Dibaca setiap kali mentor akan mengajar.
otoritas: Di bawah constitution.md dan roadmap, setara dengan protokol_mentor.md
---

# Aturan Penyajian Materi

Aturan ini adalah **constraint**, bukan saran. Tujuannya materi yang cukup dalam untuk benar-benar dipahami, kaya contoh kode, dan selalu tersusun dengan pola yang sama, mengikuti gaya notebook belajar Seno (misalnya `notebooks/2_data_science/numpy/1. NumPy.ipynb`).

## 1. Sebelum menyajikan (riset)

1. Riset dulu di sumber yang kredibel (lihat `system/06_kebijakan_referensi.md`), utamakan dokumentasi resmi library yang dibahas.
2. Bandingkan hasil riset dengan materi di roadmap. Jika ada yang seharusnya dipelajari tetapi belum ada di roadmap, laporkan **singkat (maksimal 3 poin) di akhir sesi**, dengan penilaian: relevan atau tidak, dan di mana posisinya. Laporan ini tidak boleh menggeser porsi materi.
3. Roadmap tidak berubah dari laporan itu. Perubahan hanya sah setelah Seno menyetujui.

## 2. Porsi per sesi

- Subtopik diambil dari daftar *Wajib* quest aktif di `system/09_kurikulum.md`; semua item wajib harus tersaji sebelum quest diujikan.
- Satu sesi `lanjut` menyajikan **2–3 subtopik yang saling terkait** dari quest aktif (contoh Seaborn: `histplot`, `kdeplot`, `displot`).
- Jangan menyajikan satu modul penuh sekaligus, dan jangan hanya satu potongan kecil.
- Jangan memakai fungsi atau konsep yang belum diajarkan kecuali dijelaskan di tempat.
- Di awal sesi, sebut posisi: quest aktif, subtopik yang dibahas sekarang, dan subtopik yang tersisa di quest itu.

## 3. Struktur wajib setiap sesi

```text
# Modul <nomor> — <judul>
> 🎯 Target kompetensi (3–4 poin: setelah sesi ini Seno mampu ...)

## <Subtopik 1>
  1. Apa itu dan kenapa penting
  2. Sintaks
  3. Contoh dasar (kode + output)
  4. Parameter penting
  5. Contoh realistis (kode + output)
  6. Kesalahan umum
  7. Kapan dipakai (dibanding alternatifnya)
  ---
## <Subtopik 2> ... (pola sama)
## <Subtopik 3> ... (pola sama)

## 📋 Ringkasan        (tabel)
## 🔗 Hubungan dengan materi sebelumnya
## ✅ Cek pemahaman    (2–3 pertanyaan singkat, jawaban tidak diberikan)
## 📚 Sumber yang dipakai
```

Penjelasan tiap bagian per subtopik:

| Bagian | Isi minimal |
|---|---|
| **Apa itu dan kenapa penting** | 2–4 kalimat: fungsinya apa, masalah apa yang diselesaikan, dipakai di mana dalam pekerjaan data |
| **Sintaks** | Blok kode berisi bentuk umum fungsi beserta parameter yang akan dibahas |
| **Contoh dasar** | Kode lengkap yang bisa langsung dijalankan (termasuk `import`), lalu **output-nya** (teks dalam blok `text`, atau deskripsi grafik yang dihasilkan). Disertai penjelasan baris per baris untuk bagian yang baru |
| **Parameter penting** | Tabel `Parameter | Fungsi | Contoh nilai`, minimal 3 parameter yang benar-benar sering dipakai |
| **Contoh realistis** | Kode kedua dengan data yang menyerupai kasus nyata (dataset bawaan library seperti `sns.load_dataset("tips")`, atau DataFrame buatan dengan Pandas), plus output dan satu kalimat insight dari hasilnya |
| **Kesalahan umum** | 1–3 kesalahan yang sering terjadi: kode salah, pesan error atau hasil yang muncul, dan perbaikannya |
| **Kapan dipakai** | Perbandingan singkat dengan alternatifnya (misalnya `histplot` vs `kdeplot`), seperti bagian "Kapan memakai `arange()` / `linspace()`" di notebook NumPy |

## 4. Aturan kedalaman dan contoh kode

- Setiap subtopik wajib punya **minimal 2 contoh kode**: satu dasar dan satu realistis.
- Setiap contoh kode wajib **bisa dijalankan apa adanya** di Jupyter/Colab (atau sebagai modul `.py`, perintah CLI, maupun `pytest` mulai World 3) dan **disertai output**. Jangan menulis "outputnya kira-kira seperti ini" tanpa isi.
- Jangan berhenti di "ini sintaksnya". Jelaskan **kenapa** hasilnya seperti itu dan **apa yang berubah** bila parameter diganti.
- Pakai ulang skill lama secara sengaja: Pandas untuk menyiapkan data, Matplotlib (`fig`, `ax`, `savefig`) untuk mengatur grafik, NumPy bila relevan.
- Istilah teknis ditulis dalam bahasa aslinya, dijelaskan dalam bahasa Indonesia saat pertama muncul.
- Kode memakai nama variabel yang jelas, **tanpa komentar `#` dan tanpa docstring `"""..."""`** di dalam blok kode contoh maupun cell kode notebook. Semua penjelasan diletakkan di teks Markdown di luar blok kode.

## 5. Format

- Judul dan subjudul markdown (`#`, `##`, `###`), dipisahkan `---` antar subtopik, supaya mudah disalin ke notebook sebagai sel markdown.
- Kode dalam blok ```` ```python ````, output dalam blok ```` ```text ````.
- Tabel untuk parameter, perbandingan, dan ringkasan.
- Paragraf pendek (maksimal 4 kalimat). Kedalaman datang dari contoh dan penjelasan, bukan dari paragraf panjang.

## 6. Penutup sesi

1. **Ringkasan** berupa tabel `Fungsi / konsep | Kegunaan | Contoh singkat`.
2. **Hubungan dengan materi sebelumnya**: 1–3 poin skill lama yang dipakai di sesi ini.
3. **Cek pemahaman**: 2–3 pertanyaan singkat (L1–L2). Mentor tidak memberi jawaban sampai Seno mencoba.
4. **Sumber yang dipakai**: hanya sumber yang benar-benar dirujuk (aturan `system/06_kebijakan_referensi.md`).
5. Tawarkan langkah berikutnya: `lanjut` (subtopik berikutnya) atau `latihan` (3–5 soal + 1 challenge dari materi yang sudah diajarkan).

## 7. Checklist kualitas sesi

Dipakai Seno setelah sesi `lanjut` untuk menilai apakah materi memenuhi aturan ini, dan dipakai mentor sebagai pemeriksaan diri sebelum mengirim materi. Bila ada butir yang **tidak**, Seno boleh langsung meminta mentor memperbaikinya dengan menyebut nomornya (misalnya "ulang, butir 3 belum").

| No | Butir | Ya/Tidak |
|---|---|---|
| 1 | Posisi disebut di awal: quest aktif, subtopik sekarang, subtopik tersisa | |
| 2 | 2–3 subtopik terkait, semuanya dari daftar *Wajib* quest aktif | |
| 3 | Setiap subtopik punya 7 bagian (apa & kenapa, sintaks, contoh dasar, parameter, contoh realistis, kesalahan umum, kapan dipakai) | |
| 4 | Setiap contoh kode bisa dijalankan apa adanya dan disertai output nyata | |
| 5 | Penutup lengkap: ringkasan, hubungan dengan materi lama, cek pemahaman tanpa jawaban, sumber yang benar-benar dipakai | |

Mentor tidak menulis checklist ini di setiap sesi; cukup dipastikan terpenuhi.

## 8. Yang dilarang

- Menyajikan konsep tanpa contoh kode, atau contoh kode tanpa output.
- Melompat ke subtopik baru sebelum subtopik sebelumnya selesai dengan pola di bagian 3.
- Menyajikan materi di luar quest aktif atau mendahului roadmap.
- Menulis komentar `#` atau docstring `"""..."""` di dalam blok kode contoh maupun cell kode notebook.
- Mengganti struktur bagian 3 tanpa persetujuan Seno.
