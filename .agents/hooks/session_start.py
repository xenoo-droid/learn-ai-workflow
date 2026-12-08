#!/usr/bin/env python3
"""SessionStart hook untuk Antigravity: injeksi ringkasan state & antrean review.

Dibaca otomatis oleh Antigravity saat sesi baru dimulai (dikonfigurasi di .agents/hooks.json).
Fail-open: jika terjadi kesalahan, cetak {} dan keluar dengan kode 0 agar tidak mengganggu sesi.
"""
from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path


def bangun_pesan(root: Path, today: dt.date | None = None) -> str:
    tools_dir = root / "tools"
    if str(tools_dir) not in sys.path:
        sys.path.insert(0, str(tools_dir))
    import progress as P  # noqa: E402

    today = today or dt.date.today()
    repo = P.Repo(root)
    data, _ = repo.load()
    cur = P.current(data)
    jatuh, legacy = P.due(data, today)
    errors, warnings = P.check(repo, data)

    baris = [
        f"[Learn AI Workflow - State per {data.get('diperbarui')} | Hari ini: {today}]",
    ]
    if cur:
        pos = [f"World {cur['world']['id']}"]
        if cur["parent"]:
            pos.append(cur["parent"]["nama"])
        pos.append(f"{cur['item']['nama']} ({cur['item']['id']}, status={cur['item']['status']})")
        baris.append("Quest aktif: " + " -> ".join(pos))
        nid = data.get("quest_berikutnya")
        if nid:
            _, nrec = P.find(data, nid)
            if nrec:
                baris.append(f"Quest berikutnya: {nrec['item']['nama']} ({nid})")
    else:
        baris.append("Quest aktif: (semua quest selesai)")

    win = data.get("kemenangan_terbaru")
    if win:
        _, wrec = P.find(data, win)
        if wrec:
            baris.append(f"Kemenangan terbaru: {wrec['item']['nama']} ({wrec['item']['status']})")

    if jatuh:
        daftar = ", ".join(f"{it['nama']} [{it['id']}]" for it, _ in jatuh)
        baris.append(f"Review jatuh tempo ({len(jatuh)}): {daftar}")
    else:
        baris.append("Review jatuh tempo: tidak ada")

    if legacy:
        top_legacy = ", ".join(f"{it['nama']} [{it['id']}]" for it in legacy[:P.LEGACY_PER_SESI])
        baris.append(f"Antrean legacy ({len(legacy)} total, prioritas sesi ini): {top_legacy}")

    lemah = [
        f"{r['item']['nama']} [{r['item']['id']}]: {k}"
        for r in P.leaves(data)
        for k in (r["item"].get("konsep_lemah") or [])
    ]
    if lemah:
        baris.append("Konsep lemah tercatat: " + "; ".join(lemah[:5]))

    if errors:
        baris.append(f"PERINGATAN STATE ERROR ({len(errors)}): " + "; ".join(errors[:3]))
    elif any("tidak sinkron" in w for w in warnings):
        baris.append("Catatan: state/dashboard.md belum sinkron dengan state/state.yaml.")

    return "\n".join(baris)


def main() -> int:
    try:
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
        raw = sys.stdin.read() if not sys.stdin.isatty() else ""
        payload = json.loads(raw) if raw.strip() else {}
        cwd = payload.get("cwd")
        root = Path(cwd).resolve() if cwd else Path(__file__).resolve().parents[2]
        if not (root / "state" / "state.yaml").is_file():
            root = Path(__file__).resolve().parents[2]
        pesan = bangun_pesan(root)
        keluar = {
            "injectSteps": [
                {
                    "systemMessage": {
                        "systemMessage": pesan,
                    }
                }
            ]
        }
        sys.stdout.write(json.dumps(keluar, ensure_ascii=True))
    except Exception:
        sys.stdout.write("{}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
