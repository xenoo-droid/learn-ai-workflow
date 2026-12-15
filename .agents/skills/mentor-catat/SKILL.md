---
name: mentor-catat
description: >-
  Saves the most recent lesson session as a raw note into the Obsidian vault
  Inbox. Use when the user types "catat" in learn-ai-workflow.
---

# Mentor Catat

Dipicu saat Seno mengetik `catat`. Menyimpan materi sesi `lanjut` terakhir sebagai satu catatan mentah di vault Obsidian milik Seno.

## Langkah

1. Baca file `.vault.local` di akar repo. Isinya satu baris: path vault. Jika file tidak ada atau path tidak ditemukan, berhenti dan tanyakan ke Seno.
2. Folder tujuan: `<vault>\Data Scientist Material\00 Inbox`. Tidak boleh menulis ke folder lain di vault.
3. Sumber isi: materi dari sesi `lanjut` terakhir di percakapan ini. Jika tidak ada materi sesi, tanyakan ke Seno.
4. Nama file: `<Topik sesi> (mentah).md`. Jika file dengan nama itu sudah ada, jangan menimpa. Berhenti dan tanyakan nama lain.
5. Properti (YAML frontmatter) di awal file:
   - `status: draft`
   - `sumber: mandiri`
   - `aliases: []`
   - `modul:` id modul dari `state/state.yaml`
   - `quest:` id quest aktif saat sesi
   - `tanggal:` tanggal sesi (`YYYY-MM-DD`)
6. Isi: materi sesi lengkap, tanpa mengubah substansi. Cek pemahaman dicatat tanpa jawaban. Blok kode tanpa komentar `#` dan tanpa docstring `"""..."""`.
7. Setelah menulis, laporkan path file yang dibuat.

## Larangan

- Jangan mengubah `state/state.yaml` atau `state/dashboard.md`.
- Jangan membaca, mengedit, atau menghapus file lain di vault.
- Jangan memecah catatan jadi konsep. Pemecahan mengikuti Guide vault dan dikerjakan Seno.
