#!/usr/bin/env python3
"""Regenerates README.md from data/collection.json, data/wishlist.json, and data/offers-history.json."""

from collections import Counter
from datetime import datetime
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def load_json(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def esc(text: str) -> str:
    return (text or "").replace("|", "\\|").replace("\n", " ").strip()


def main():
    collection = load_json("collection.json")
    wishlist = load_json("wishlist.json")
    offers = load_json("offers-history.json")

    brands = Counter(item["brand"] for item in collection)
    sorted_brands = sorted(brands.items(), key=lambda kv: (-kv[1], kv[0]))

    watching = [w for w in wishlist if w.get("status") == "watching"]
    active_offers = [o for o in offers if o.get("status", "reported") == "reported"]

    lines = [
        "# 🎾 Coleção de Mini Raquetes de Tênis",
        "",
        f"Catálogo vivo e memória sincronizada da coleção — atualmente com **{len(collection)} mini raquetes** de **{len(brands)} marcas/linhas**.",
        "",
        "## Resumo por marca",
        "",
        "| Marca | Quantidade |",
        "| :--- | :---: |",
    ]
    for brand, count in sorted_brands:
        lines.append(f"| **{esc(brand)}** | {count} |")
    lines.append(f"| **Total** | **{len(collection)}** |")

    lines.extend([
        "",
        "## 🎯 Lista de desejos prioritária",
        "",
    ])
    if watching:
        lines.extend([
            "| Marca | Modelo | Referência | Notas |",
            "| :--- | :--- | :--- | :--- |",
        ])
        for w in watching:
            ref = f"`{w['ref_code']}`" if w.get("ref_code") else "—"
            urls = w.get("reference_urls") or ([w["reference_url"]] if w.get("reference_url") else [])
            links = " · ".join(f"[Link {i+1}]({u})" for i, u in enumerate(urls))
            note = esc(w.get("notes", ""))
            if links:
                note = f"{note} ({links})" if note else links
            lines.append(f"| **{esc(w['brand'])}** | {esc(w['model'])} | {ref} | {note} |")
    else:
        lines.append("_Nenhum modelo na lista de desejos no momento._")

    lines.extend([
        "",
        f"## 🗂️ Coleção completa ({len(collection)} mini raquetes)",
        "",
        "| Foto | Marca | Modelo | Edição / Ano | Visual principal |",
        "| :---: | :--- | :--- | :--- | :--- |",
    ])
    for item in collection:
        photo = item.get("photo", "")
        if photo:
            img_cell = f'<img src="{photo}" alt="{esc(item["brand"])} {esc(item["model"])}" width="72" />'
        else:
            img_cell = "_Aguardando foto_"
        edition = esc(item.get("edition", "")) or esc(item.get("year", "")) or "—"
        color = esc(item.get("color", "")) or esc(item.get("notes", "")) or "—"
        lines.append(
            f"| {img_cell} | **{esc(item['brand'])}** | {esc(item['model'])} | {edition} | {color} |"
        )

    lines.extend([
        "",
        f"## 🔎 Últimas ofertas inéditas encontradas ({len(active_offers)})",
        "",
    ])
    if active_offers:
        lines.extend([
            "| Modelo | Preço | Loja | Região | Encontrada em |",
            "| :--- | :--- | :--- | :--- | :--- |",
        ])
        for o in active_offers:
            date_str = (o.get("first_seen_at") or "")[:10]
            lines.append(
                f"| [{esc(o['title'])}]({o['url']}) | {esc(o.get('price', ''))} | {esc(o.get('store', ''))} | {esc(o.get('region', ''))} | {date_str} |"
            )
    else:
        lines.append("_Nenhuma oferta registrada ainda._")

    lines.extend([
        "",
        "---",
        "",
        f"Veja as regras de busca e memória em [MEMORY.md](MEMORY.md). Atualizado em {datetime.now().strftime('%d/%m/%Y')}.",
        "",
    ])

    (ROOT / "README.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated README.md ({len(collection)} rackets, {len(watching)} wishlist, {len(active_offers)} offers)")


if __name__ == "__main__":
    main()
