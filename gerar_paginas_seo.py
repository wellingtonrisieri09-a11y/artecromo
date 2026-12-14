#!/usr/bin/env python3
"""Generate crawlable theme pages and an image sitemap from lista_imagens.json."""
from __future__ import annotations

import html
import json
import re
from pathlib import Path
from urllib.parse import quote
from xml.etree.ElementTree import Element, SubElement, register_namespace, tostring

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "lista_imagens.json"
SITE = "https://artecromoestampas.com.br"
PHONE = "5511988856367"

CATEGORIES = [
    {
        "cat": "Natureza", "slug": "gravuras-natureza-para-quadros",
        "title": "Gravuras de Natureza para Quadros | Arte Cromo",
        "h1": "Gravuras de natureza para quadros decorativos",
        "description": "Encontre estampas de flores, paisagens e árvores para quadros decorativos. Atacado e varejo, com envio para todo o Brasil.",
        "intro": "Explore gravuras de natureza para compor a decoração de diferentes ambientes. O catálogo reúne estampas de flores, paisagens e árvores em vários estilos. Consulte as imagens, anote os códigos e fale com a Arte Cromo para pedidos no atacado ou varejo, com envio para todo o Brasil.",
        "label": "natureza",
    },
    {
        "cat": "Animais", "slug": "gravuras-de-animais-para-quadros",
        "title": "Gravuras de Animais para Quadros | Arte Cromo",
        "h1": "Gravuras de animais para quadros decorativos",
        "description": "Veja estampas de leões, cavalos e outros animais para quadros decorativos. Peça no atacado ou varejo, com envio nacional.",
        "intro": "Nesta seleção há estampas de leões, cavalos e outros animais para quadros decorativos. Use o catálogo para comparar as artes e localizar cada modelo pelo código. A Arte Cromo atende pedidos no atacado e no varejo e envia para todo o Brasil.",
        "label": "animais",
    },
    {
        "cat": "Religioso", "slug": "estampas-religiosas-para-quadros",
        "title": "Estampas Religiosas para Quadros | Arte Cromo",
        "h1": "Estampas religiosas para quadros decorativos",
        "description": "Gravuras religiosas com temas de Jesus, Maria e vitrais para quadros. Catálogo Arte Cromo com atendimento para todo o Brasil.",
        "intro": "Encontre estampas religiosas para quadros, incluindo artes de Jesus, Maria e vitrais presentes no catálogo. As imagens ajudam a conferir os detalhes e os códigos antes do pedido. Atendemos atacado e varejo pelo WhatsApp e enviamos para todo o Brasil.",
        "label": "religioso",
    },
    {
        "cat": "Abstrato", "slug": "estampas-abstratas-para-quadros",
        "title": "Estampas Abstratas para Quadros | Arte Cromo",
        "h1": "Estampas abstratas para quadros decorativos",
        "description": "Explore gravuras abstratas para quadros decorativos. Atacado e varejo, com atendimento e envio para todo o Brasil.",
        "intro": "A categoria abstrata reúne composições visuais para quem procura uma gravura de destaque ou quer combinar cores e formas na decoração. Veja as opções no catálogo, escolha pelos códigos e consulte condições de atacado ou varejo. O atendimento é feito pelo WhatsApp, com envio para todo o Brasil.",
        "label": "abstratas",
    },
    {
        "cat": "Veículos", "slug": "estampas-de-carros-e-motos-para-quadros",
        "title": "Estampas de Carros e Motos para Quadros | Arte Cromo",
        "h1": "Estampas de carros e motos para quadros",
        "description": "Gravuras de carros, motos e outros veículos para quadros decorativos. Consulte o catálogo e peça de qualquer lugar do Brasil.",
        "intro": "Confira gravuras de carros, motos e outros veículos para quadros decorativos. A categoria traz opções para diferentes gostos e ambientes; consulte as imagens e anote o código da arte desejada. A Arte Cromo atende atacado e varejo pelo WhatsApp e envia para todo o Brasil.",
        "label": "veículos",
    },
    {
        "cat": "Frases", "slug": "frases-decorativas-para-quadros",
        "title": "Frases Decorativas para Quadros | Arte Cromo",
        "h1": "Frases e estampas tipográficas para quadros",
        "description": "Encontre frases decorativas e artes tipográficas para quadros. Atacado e varejo com atendimento e envio para todo o Brasil.",
        "intro": "Veja frases decorativas e artes tipográficas para personalizar a parede de casa, do escritório ou do comércio. Compare os modelos no catálogo, anote os códigos e entre em contato para montar seu pedido. A Arte Cromo atende atacado e varejo em todo o Brasil.",
        "label": "frases",
    },
    {
        "cat": "Alimentos", "slug": "estampas-de-alimentos-para-quadros",
        "title": "Estampas de Alimentos para Quadros | Arte Cromo",
        "h1": "Estampas de alimentos para quadros decorativos",
        "description": "Artes de temas gastronômicos para quadros e espaços de alimentação. Consulte as estampas e peça com envio para todo o Brasil.",
        "intro": "A categoria de alimentos reúne artes de tema gastronômico para cozinhas, cantos do café e outros espaços de alimentação. Consulte as imagens e códigos no catálogo para escolher as estampas que combinam com seu projeto. Há atendimento no atacado e varejo e envio para todo o Brasil.",
        "label": "alimentos",
    },
    {
        "cat": "Datas Comemorativas", "slug": "estampas-para-datas-comemorativas",
        "title": "Estampas para Datas Comemorativas | Arte Cromo",
        "h1": "Estampas para datas comemorativas",
        "description": "Gravuras para quadros com temas de Dia das Mães e Natal. Veja os modelos e consulte pedidos no atacado ou varejo.",
        "intro": "Encontre estampas para datas comemorativas, com opções de Dia das Mães e Natal no catálogo atual. Confira os modelos disponíveis, identifique as artes pelos códigos e consulte a equipe para montar um pedido. A Arte Cromo atende clientes de todo o Brasil.",
        "label": "datas comemorativas",
    },
    {
        "cat": "Mulheres", "slug": "estampas-femininas-para-quadros",
        "title": "Estampas Femininas para Quadros | Arte Cromo",
        "h1": "Estampas femininas para quadros decorativos",
        "description": "Conheça as gravuras da categoria Mulheres para compor quadros decorativos. Atacado e varejo com envio nacional.",
        "intro": "Explore a seleção Mulheres do catálogo Arte Cromo e encontre gravuras para diferentes propostas de decoração. Veja cada imagem, anote os códigos das favoritas e fale com a equipe para consultar seu pedido no atacado ou varejo. Enviamos para todo o Brasil.",
        "label": "mulheres",
    },
    {
        "cat": "Old Money", "slug": "estampas-old-money-para-quadros",
        "title": "Estampas Old Money para Quadros | Arte Cromo",
        "h1": "Estampas Old Money para quadros decorativos",
        "description": "Veja as estampas Old Money do catálogo Arte Cromo e escolha artes para quadros. Atendimento e envio para todo o Brasil.",
        "intro": "A categoria Old Money traz uma seleção de estampas alinhadas a essa estética decorativa. Consulte as imagens e os códigos para escolher modelos que conversem com seu ambiente ou sua linha de quadros. Atendemos no atacado e varejo, com envio para todo o Brasil.",
        "label": "Old Money",
    },
    {
        "cat": "Lançamentos", "slug": "novas-estampas-para-quadros",
        "title": "Novas Estampas para Quadros | Arte Cromo",
        "h1": "Novas estampas para quadros",
        "description": "Confira as novidades adicionadas ao catálogo de gravuras para quadros. Consulte códigos, pedidos e envio para todo o Brasil.",
        "intro": "Veja as estampas que chegaram recentemente ao catálogo Arte Cromo. A seleção muda quando novas artes são incluídas; confira os modelos e códigos disponíveis nesta página e consulte a equipe para fazer seu pedido.",
        "label": "lançamentos",
    },
    {
        "cat": "Outros", "slug": "gravuras-para-quadros-diversos-temas",
        "title": "Gravuras para Quadros em Diversos Temas | Arte Cromo",
        "h1": "Gravuras para quadros em diversos temas",
        "description": "Explore estampas variadas para quadros decorativos em diferentes temas. Atacado e varejo, com atendimento para todo o Brasil.",
        "intro": "Nesta categoria estão reunidas estampas variadas que complementam os demais temas do catálogo. Explore as imagens, anote os códigos e consulte a equipe sobre disponibilidade para seu pedido. A Arte Cromo atende atacado e varejo e envia para todo o Brasil.",
        "label": "diversos temas",
    },
]


def slug_cat(value: str) -> str:
    value = value.lower().replace("›", " ")
    value = value.replace("ã", "a").replace("á", "a").replace("â", "a")
    value = value.replace("é", "e").replace("ê", "e").replace("í", "i")
    value = value.replace("ó", "o").replace("ô", "o").replace("õ", "o")
    value = value.replace("ú", "u").replace("ç", "c")
    return re.sub(r"[^a-z0-9]+", "-", value).strip("-")


def esc(value: str) -> str:
    return html.escape(str(value), quote=True)


def image_url(path: str) -> str:
    return "/" + quote(str(path).replace("\\", "/").lstrip("/"), safe="/")


def category_items(products: list[dict], category: str) -> list[dict]:
    return [p for p in products if str(p.get("cat", "")).split(" › ", 1)[0] == category]


def product_alt(product: dict, category: str, index: int) -> str:
    category_part = str(product.get("cat", category)).replace(" › ", " ").strip()
    name = str(product.get("nome", "")).strip()
    if name and not re.fullmatch(r"[\d\s_.-]+", name):
        return f"{name} — estampa de {category_part} para quadro decorativo"
    return f"Estampa de {category_part} para quadro decorativo, código {index:04d}"


def render_page(current: dict, products: list[dict], all_links: list[dict]) -> str:
    items = category_items(products, current["cat"])
    samples = items
    canonical = f'{SITE}/{current["slug"]}.html'
    slug = slug_cat(current["cat"])
    cards = []
    for item in samples:
        code = f'{products.index(item) + 1:04d}'
        img = image_url(item.get("img_web") or item.get("thumb") or item.get("img") or "")
        alt = esc(product_alt(item, current["cat"], int(code)))
        cards.append(
            f'<article class="art-card"><img src="{esc(img)}" alt="{alt}" loading="lazy" width="240" height="240">'
            f'<p>{alt}</p><small>Código {code}</small></article>'
        )
    category_nav = "".join(
        f'<a href="/{esc(link["slug"])}.html"{(" aria-current=\"page\"" if link["slug"] == current["slug"] else "")}>{esc(link["label"])}</a>'
        for link in all_links
    )
    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "CollectionPage",
                "@id": canonical + "#page",
                "url": canonical,
                "name": current["title"],
                "description": current["description"],
                "inLanguage": "pt-BR",
                "isPartOf": {"@id": SITE + "/#website"},
                "about": current["h1"],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
                    {"@type": "ListItem", "position": 2, "name": current["label"], "item": canonical},
                ],
            },
        ],
    }
    schema_json = json.dumps(schema, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(current["title"])}</title>
<meta name="description" content="{esc(current["description"])}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{esc(canonical)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Arte Cromo Estampas">
<meta property="og:title" content="{esc(current["title"])}">
<meta property="og:description" content="{esc(current["description"])}">
<meta property="og:url" content="{esc(canonical)}">
<meta property="og:image" content="{SITE}/og-image.jpg">
<meta property="og:locale" content="pt_BR">
<script type="application/ld+json">{schema_json}</script>
<style>
:root{{--fundo:#f7f5f0;--papel:#fffdf9;--texto:#302f2c;--muted:#706d65;--verde:#607b68;--linha:#e7e2d9;--sombra:0 10px 28px rgba(55,48,37,.07}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--fundo);color:var(--texto);font:16px/1.65 system-ui,-apple-system,Segoe UI,sans-serif}}
a{{color:inherit}}.notice{{padding:9px 5vw;background:#edf1ea;color:#45624d;text-align:right;font-size:13px;font-weight:650}}.notice a{{text-decoration:none}}
header{{display:flex;align-items:center;justify-content:space-between;gap:24px;padding:14px 5vw;background:var(--papel);border-bottom:1px solid var(--linha)}}
 .brand img{{height:74px;width:auto;display:block}}.header-cta,.button{{display:inline-flex;align-items:center;justify-content:center;border-radius:999px;background:var(--verde);color:#fff;text-decoration:none;padding:11px 18px;font-weight:700}}.button.secondary{{background:transparent;color:var(--verde);border:1px solid var(--linha)}}
main{{max-width:1160px;margin:0 auto;padding:20px 22px 58px}}.crumbs{{font-size:13px;color:var(--muted);margin:4px 0 22px}}.crumbs a{{text-decoration:none}}
.hero{{background:var(--papel);border:1px solid var(--linha);border-radius:24px;padding:clamp(24px,5vw,58px);box-shadow:var(--sombra)}}.eyebrow{{color:var(--verde);font-size:12px;letter-spacing:.12em;text-transform:uppercase;font-weight:800}}
h1{{font-size:clamp(32px,5vw,54px);line-height:1.08;max-width:850px;margin:10px 0 16px;letter-spacing:-.035em}}.intro{{font-size:18px;color:var(--muted);max-width:850px;margin:0}}
.trust{{display:flex;flex-wrap:wrap;gap:10px 20px;margin-top:24px;color:#526555;font-weight:650;font-size:14px}}.actions{{display:flex;gap:12px;flex-wrap:wrap;margin-top:26px}}
h2{{font-size:26px;line-height:1.2;margin:44px 0 12px;letter-spacing:-.02em}}.section-intro{{color:var(--muted);margin:0 0 20px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(185px,1fr));gap:16px}}.art-card{{background:var(--papel);border:1px solid var(--linha);border-radius:16px;padding:10px;box-shadow:var(--sombra)}}
.art-card img{{display:block;width:100%;aspect-ratio:1;object-fit:cover;border-radius:10px;background:#efede8}}.art-card p{{font-size:14px;line-height:1.35;margin:10px 2px 3px;font-weight:650}}.art-card small{{color:var(--muted);margin:0 2px}}
.theme-links{{display:flex;flex-wrap:wrap;gap:9px;margin-top:20px}}.theme-links a{{border:1px solid var(--linha);background:var(--papel);border-radius:999px;padding:7px 13px;text-decoration:none;font-size:14px}}
footer{{padding:25px 5vw;background:#edf1ea;color:#516451;text-align:center;font-size:14px}}footer a{{font-weight:700}}
@media(max-width:620px){{.notice{{text-align:center}}header{{padding:10px 16px;gap:10px}}.brand img{{height:58px}}.header-cta{{font-size:12px;padding:9px 12px}}main{{padding:15px 14px 42px}}.intro{{font-size:16px}}.grid{{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}}.art-card{{padding:7px}}}}
</style>
</head>
<body>
<div class="notice">🚚 Enviamos para todo o Brasil · <a href="https://wa.me/{PHONE}">WhatsApp (11) 98885-6367</a></div>
<header><a class="brand" href="/" aria-label="Arte Cromo — início"><img src="/logo.png" alt="Arte Cromo Estampas"></a><a class="header-cta" href="https://wa.me/{PHONE}">Falar com a Arte Cromo</a></header>
<main>
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Início</a> › {esc(current["label"])}</nav>
  <section class="hero">
    <span class="eyebrow">Gravuras para quadros decorativos · {len(items)} estampas nesta categoria</span>
    <h1>{esc(current["h1"])}</h1>
    <p class="intro">{esc(current["intro"])}</p>
    <div class="trust"><span>🖼️ Mais de 1.100 estampas no catálogo</span><span>🏷️ Atacado e varejo</span><span>🚚 Envio para todo o Brasil</span></div>
    <div class="actions"><a class="button" href="/#cat={slug}">Ver todas as estampas de {esc(current["label"])}</a><a class="button secondary" href="https://wa.me/{PHONE}">Pedir atendimento pelo WhatsApp</a></div>
  </section>
  <h2>Veja algumas estampas de {esc(current["label"])}</h2>
  <p class="section-intro">Use os códigos exibidos para identificar as artes. O catálogo principal reúne as opções completas e permite montar seu pedido.</p>
  <section class="grid" aria-label="Exemplos de estampas de {esc(current["label"])}">{''.join(cards)}</section>
  <div class="actions"><a class="button" href="/#cat={slug}">Abrir catálogo completo de {esc(current["label"])}</a></div>
  <h2>Outros temas de gravuras para quadros</h2>
  <p class="section-intro">Além de {esc(current["label"])}, explore outras categorias do catálogo Arte Cromo.</p>
  <nav class="theme-links" aria-label="Outras categorias">{category_nav}</nav>
</main>
<footer>Arte Cromo Estampas · Atendimento pelo <a href="https://wa.me/{PHONE}">WhatsApp (11) 98885-6367</a> · Envio para todo o Brasil</footer>
</body>
</html>
'''


def render_sitemap(products: list[dict]) -> str:
    ns = "http://www.sitemaps.org/schemas/sitemap/0.9"
    img_ns = "http://www.google.com/schemas/sitemap-image/1.1"
    register_namespace("", ns)
    register_namespace("image", img_ns)
    root = Element(f"{{{ns}}}urlset")
    pages = [{"slug": "", "cat": None}] + [
        {"slug": f'{c["slug"]}.html', "cat": c["cat"]} for c in CATEGORIES
    ]
    for page in pages:
        url = SubElement(root, f"{{{ns}}}url")
        SubElement(url, f"{{{ns}}}loc").text = SITE + ("/" + page["slug"] if page["slug"] else "/")
        if page["cat"]:
            for item in category_items(products, page["cat"]):
                path = item.get("img_web") or item.get("thumb") or item.get("img")
                if not path:
                    continue
                image = SubElement(url, f"{{{img_ns}}}image")
                SubElement(image, f"{{{img_ns}}}loc").text = SITE + image_url(path)
                SubElement(image, f"{{{img_ns}}}title").text = product_alt(item, page["cat"], products.index(item) + 1)
    xml = tostring(root, encoding="unicode", xml_declaration=False)
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + xml + "\n"


def main() -> None:
    products = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    links = []
    for category in CATEGORIES:
        count = len(category_items(products, category["cat"]))
        if not count:
            continue
        category["label"] = category["label"]
        links.append({"slug": category["slug"], "label": category["label"]})
    generated = 0
    for category in CATEGORIES:
        if not category_items(products, category["cat"]):
            continue
        (ROOT / f'{category["slug"]}.html').write_bytes(
            render_page(category, products, links).encode("utf-8")
        )
        generated += 1
    (ROOT / "sitemap.xml").write_bytes(render_sitemap(products).encode("utf-8"))
    print(f"Generated {generated} category pages and sitemap for {len(products)} catalog images.")


if __name__ == "__main__":
    main()
