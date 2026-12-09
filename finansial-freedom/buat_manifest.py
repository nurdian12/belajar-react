#!/usr/bin/env python3
"""Buat manifest_<set>.json (caption per video) dari konten_<set>.txt.  usage: python3 buat_manifest.py atm"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); name = sys.argv[1]
CTA = "Hitung punyamu juga, lalu tulis hasilnya di komentar. Simpan supaya nggak lupa."
items = []
for l in open(os.path.join(HERE, f"konten_{name}.txt"), encoding="utf8"):
    l = l.rstrip("\n")
    if not l.strip() or l.startswith("## "): continue
    hook, isi, kunci = l.split("|")
    items.append(dict(n=len(items) + 1, kategori="UANG", hook=hook, caption=f"{hook}\n\n{isi}\n\n{CTA}\n\n#finansialfreedom #literasikeuangan #keuangan #nabung #inflasi"))
json.dump(items, open(os.path.join(HERE, f"manifest_{name}.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(len(items), "caption")
