# 💾 Panduan Save Progres

Panduan singkat menyimpan progres belajar setelah lulus ujian atau retrieval review di **Google Antigravity**. Semua pemeriksaan rubrik, pembaruan state, commit, dan push dikerjakan oleh `tools/simpan.py`.

---

## ⚡ Ringkasan (3 langkah di Antigravity)

```text
1. Ketik "save"           → mentor merangkum sesi & menulis draft entri.yaml
2. Ketik "prepare commit" → mentor menjalankan simulasi (--dry) & cek notebook
3. Setujui & "commit progres" → mentor menjalankan simpan.py --berkas entri.yaml
```

Selesai. Progres lokal (`state/state.yaml`, `state/dashboard.md`, `state/evidence/`) dan GitHub langsung sinkron dalam satu commit.

---

## 📋 Sebelum menyimpan

| Cek | Keterangan |
|---|---|
| ✅ Ujian sudah selesai | Skor gabungan minimal **80%** untuk naik status |
| ✅ File bukti tersimpan di folder repo | Misalnya `notebooks/2_data_science/seaborn/latihan.ipynb` (atau file `.py` + test `pytest` mulai World 3). **Tidak perlu** di-commit atau di-push dulu |
| ✅ Notebook bisa dijalankan ulang | Di Jupyter: *Kernel → Restart & Run All* tanpa error. File data (CSV dan sebagainya) disimpan **di samping notebook** |

---

## 🪜 Langkah lengkap

### Langkah 1: Minta mentor menyusun draft (`save`)

Setelah ujian atau retrieval review, ketik `save`. Mentor akan membuat file sementara `entri.yaml` di akar repo (file `/entri*.yaml` diabaikan git) seperti contoh berikut:

```yaml
id: 2026-11-02-seaborn-categorical
modul: seaborn_categorical
tanggal: 2026-11-02
jenis: validasi
skor_persen: 86
mode_ai: assisted
level_soal: "2 soal L1, 2 soal L2, challenge L2"
bukti:
  - notebooks/2_data_science/seaborn/latihan_categorical.ipynb
cakupan: [stripplot, swarmplot, boxplot, violinplot, boxenplot, pointplot, barplot, countplot, catplot]
ujian:
  soal:
    - {level: L1, pertanyaan: "Beda stripplot dan swarmplot?", skor: 100}
    - {level: L1, pertanyaan: "Kapan countplot dipakai, bukan barplot?", skor: 100}
    - {level: L2, pertanyaan: "Pilih box/violin/boxen untuk data tips per hari", skor: 75}
    - {level: L2, pertanyaan: "Arti errorbar='sd' vs ('ci', 95)", skor: 69}
  challenge: {level: L2, deskripsi: "catplot durasi per kelas dan shift", skor: 86}
kesalahan:
  - "barplot errorbar: tertukar arti sd dan ci"
pemahaman: >
  Keputusan 1: ... alasannya ...
  Keputusan 2: ... alasannya ...
keputusan: validated
```

Periksa sebentar:

- `bukti:` menunjuk file yang benar-benar ada di folder repo (huruf besar-kecil dan spasi harus sama).
- `mode_ai:` sesuai kenyataan: `independent` (sendiri), `assisted` (dibantu hint/debug), atau `review` (AI hanya mengkritik hasil akhir).
- `keputusan:` berisi `tetap` bila skor di bawah 80.
- `cakupan:` memuat semua item *Wajib* quest itu. Daftarnya bisa dilihat dengan `python tools\progress.py cakupan seaborn_categorical`.
- `ujian:` berisi soal yang benar-benar dikerjakan. `skor_persen` = 50% rata-rata soal + 50% challenge (atau rata-rata soal untuk retrieval); script menghitung ulang.

### Langkah 2: Simulasi (`prepare commit`)

Mentor menjalankan simulasi tanpa mengubah file progres apa pun:

```powershell
python tools\simpan.py --berkas entri.yaml --dry
```

Mentor melaporkan hasil pemeriksaan rubrik, cakupan, hitungan ulang skor, hasil `tools/cek_notebook.py`, dan pesan commit yang diusulkan.

### Langkah 3: Setujui dan simpan (`commit progres`)

Setelah hasil simulasi **SIAP** dan kamu memberi persetujuan, mentor menjalankan:

```powershell
python tools\simpan.py --berkas entri.yaml
```

Contoh keluaran:

```text
1/6 Entri: 2026-11-02-seaborn-categorical  modul=seaborn_categorical  jenis=validasi  skor=86
2/6 git pull selesai (state lokal terbaru)
3/6 Lolos pemeriksaan rubrik:
    • Categorical Plots: aktif → validated; review H+7 pada 2026-11-09
    • Quest aktif berikutnya: Relational Plots
    • konsep lemah dicatat: barplot errorbar: tertukar arti sd dan ci
    ✅ notebook notebooks/2_data_science/seaborn/latihan_categorical.ipynb: lolos
4/6 state.yaml, dashboard.md, dan state/evidence/ diperbarui
5/6 State konsisten (2 peringatan)
6/6 Commit: progres: seaborn_categorical validasi (86%)
    Push berhasil

✅ Progres tersimpan.
State lokal dan GitHub sudah sinkron.
```

Setelah selesai, file sementara `entri.yaml` dihapus.

> Ingin menjalankan sendiri lewat clipboard? Salin blok YAML lalu klik dua kali `Simpan Progres.bat` (atau jalankan `python tools\simpan.py`).

---

## 🧭 Jenis entri

| Jenis | Kapan | Syarat utama | Hasil bila lulus |
|---|---|---|---|
| `validasi` | Selesai quest aktif, atau membuktikan modul legacy | Skor ≥ 80%, dua keputusan dijelaskan di `pemahaman`, bukti ada; untuk quest aktif juga `cakupan` lengkap dan rekaman `ujian` | **Validated**, quest berikutnya terbuka |
| `retrieval` | Review kapan saja pada modul yang sudah selesai (lihat `cek progres`) | Mode wajib `independent`, 2–3 soal di `ujian`, skor ≥ 80% | **Retained** |
| `mastery` | Skill dipakai mandiri di ≥ 2 konteks berbeda | Status sudah Retained, mode `independent`, isi `konteks:` minimal dua | **Mastered** |

Skor di bawah 80% tetap bisa disimpan dengan `keputusan: tetap`. Status tidak turun, dan kamu boleh mengulang kapan saja dengan `id` baru.

---

## ⚙️ Opsi lewat terminal

| Perintah | Kegunaan |
|---|---|
| `python tools\simpan.py --berkas entri.yaml --dry` | Hanya memeriksa dan simulasi, tidak ada yang berubah |
| `python tools\simpan.py --berkas entri.yaml` | Terapkan, commit, dan push dari berkas YAML |
| `python tools\simpan.py` | Sama seperti `Simpan Progres.bat` (baca dari clipboard) |
| `python tools\simpan.py --tanpa-push` | Saat tanpa internet: simpan dan commit di komputer saja |
| `python tools\simpan.py --tanpa-cek-notebook` | Lewati cek notebook lokal (GitHub tetap mengeceknya setelah push) |
| `python tools\progress.py statistik` | Lihat tren skor, percobaan per modul, dan konsep lemah |

---

## 🛠️ Kalau muncul masalah

Script **tidak mengubah apa pun** bila entri ditolak. Baca pesannya, perbaiki, lalu jalankan lagi.

| Pesan | Artinya | Solusi |
|---|---|---|
| `Clipboard kosong` | Entri belum tersalin | Salin ulang blok YAML, atau pakai `--berkas entri.yaml` |
| `bukan YAML yang valid` / `tidak dikenali sebagai Evidence Entry` | Blok tersalin sebagian atau rusak | Perbaiki sintaks YAML di `entri.yaml` |
| `bukti tidak ditemukan di repo` | Path di `bukti:` salah atau file belum disimpan | Cek nama file dan foldernya, samakan dengan `bukti:` |
| `keputusan usulan ... hasil perhitungan ...` | `keputusan:` tidak cocok dengan skor | Skor ≥ 80 → `validated`/`retained`/`mastered`; di bawah 80 → `tetap` |
| `ujian validasi belum mencakup semua item Wajib` | Ada item kurikulum yang belum diuji | Uji item yang disebut, atau tunda validasi |
| `skor_persen ... tidak sama dengan hitungan dari ujian` | Skor ringkas tidak cocok dengan skor per soal | Hitung ulang: 50% rata-rata soal + 50% challenge |
| `jumlah soal ...` / `challenge wajib diisi` | Bentuk ujian tidak sesuai rubrik | Materi 3–5 soal + challenge; review 3 soal + challenge L3; retrieval 2–3 soal |
| `Notebook bukti tidak bisa dijalankan ulang` | Notebook error saat dijalankan dari awal, biasanya file data tidak ada | Salin file data ke samping notebook, *Restart & Run All*, lalu simpan lagi |
| `id ... sudah pernah dipakai` | Entri yang sama pernah disimpan | Ganti `id`, misalnya tambah `-2` di belakang |
| `tanggal ... berada di masa depan` | Tanggal entri salah | Pakai tanggal hari ini atau sebelumnya |
| `validasi hanya untuk quest aktif/learned atau modul legacy` | Mencoba memvalidasi modul yang belum terbuka | Kerjakan quest aktif dulu (lihat `cek progres`) |
| `jeda baru ... hari, minimal 7 hari` | Aturan lama (sudah dihapus) | Perbarui `tools/progress.py` jika masih muncul |
| `retrieval wajib mode independent` | Retrieval dikerjakan dengan bantuan AI | Ulangi review tanpa catatan dan tanpa AI |
| `git pull ... gagal` | Tidak ada internet atau masalah GitHub | Pakai `python tools\simpan.py --berkas entri.yaml --tanpa-push`, lalu saat online: `git pull --rebase` dan `git push` |
| `Progres SUDAH diterapkan ... belum tersimpan ke GitHub` | Push gagal setelah commit | Saat online jalankan `git push` dari folder repo |

---

## 🚫 Jangan lakukan

- Mengedit `state/state.yaml` atau `state/dashboard.md` secara manual. Workflow GitHub akan menandainya merah.
- Menaikkan status tanpa ujian, atau karena topik "pernah dibahas".
- Menulis `mode_ai` yang tidak sesuai kenyataan.

---

Rujukan lengkap: `system/07_alur_kerja_command.md` (alur dan command), `system/03_rubrik_validasi.md` (syarat naik status), `tools/README.md` (detail perintah).
