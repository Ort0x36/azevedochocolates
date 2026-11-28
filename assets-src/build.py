"""Gera ../index.html, favicon.svg, robots.txt e sitemap.xml a partir de index.src.html.
Uso: python3 assets-src/build.py   (rodar dentro de <projeto>/site)
O _ferramentas/publicar.py troca SITE sozinho pelo domínio real da Vercel."""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
SITE = "https://azevedochocolates.vercel.app/"
OG_VER = 1
PREVIEW = True   # noindex enquanto for prévia

# Logo redesenhado em vetor (SVG) a partir do logo real da loja. Nunca recortar imagem do Instagram.
MARCA = '''<svg viewBox="0 0 400 276" role="img" aria-label="Azevedo Chocolates, Brazil Sweets"><defs><path id="az-arco" d="M122 214 Q200 258 278 214"/></defs><path d="M42 54 H118 Q200 8 282 54 H358 Q382 54 382 78 V196 Q382 220 358 220 H296 Q200 306 104 220 H42 Q18 220 18 196 V78 Q18 54 42 54 Z" fill="#F4F0E8" stroke="#5C3717" stroke-width="11"/><path d="M54 68 H122 Q200 28 278 68 H346 Q368 68 368 90 V188 Q368 206 350 206 H292 Q200 290 108 206 H50 Q32 206 32 188 V90 Q32 68 54 68 Z" fill="none" stroke="#5C3717" stroke-width="2.4"/><path d="M120 88 H66 a11 11 0 1 0 8 14 a5 5 0 1 0 -6 -6 M280 88 H334 a11 11 0 1 1 -8 14 a5 5 0 1 1 6 -6" fill="none" stroke="#5C3717" stroke-width="3.2" stroke-linecap="round"/><g fill="none" stroke="#C7A779" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M196 128 C200 104 206 84 214 60"/><path d="M214 60 C206 50 208 38 216 30 C224 40 222 52 214 60 Z"/><path d="M206 80 C220 76 230 66 232 54 C220 56 210 66 206 80 Z"/><path d="M203 92 C192 86 186 74 188 62 C198 68 204 80 203 92 Z"/><path d="M200 108 C212 106 222 98 226 88 C214 88 204 96 200 108 Z"/><path d="M198 118 C188 114 182 106 180 96 C190 98 197 106 198 118 Z"/></g><text x="200" y="160" text-anchor="middle" font-family="Cinzel, 'Cormorant SC', Georgia, serif" font-weight="600" font-size="54" fill="#5C3717" textLength="262" lengthAdjust="spacingAndGlyphs">AZEVEDO</text><text x="200" y="189" text-anchor="middle" font-family="Cinzel, Georgia, serif" font-weight="600" font-size="21" fill="#C2A06E" letter-spacing="3" textLength="196" lengthAdjust="spacingAndGlyphs">CHOCOLATES</text><path d="M188 202 H212" stroke="#C2A06E" stroke-width="2"/><g fill="#B8A280"><path d="M108 200 l4 -6 4 6 -4 6 z"/><path d="M284 200 l4 -6 4 6 -4 6 z"/></g><text font-family="Cinzel, Georgia, serif" font-weight="600" font-size="15" fill="#5C3717" letter-spacing="3"><textPath href="#az-arco" startOffset="50%" text-anchor="middle">BRAZIL SWEETS</textPath></text></svg>'''
FAV = '<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M14 22 H34 Q50 8 66 22 H86 Q94 22 94 30 V72 Q94 80 86 80 H68 Q50 94 32 80 H14 Q6 80 6 72 V30 Q6 22 14 22 Z" fill="#F4F0E8" stroke="#5C3717" stroke-width="6"/><path d="M33 68 L50 30 L67 68 M39 56 H61" fill="none" stroke="#5C3717" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/></svg>'

I = {
 "SIMBOLOS": (HERE / "simbolos.svgfrag").read_text(encoding="utf-8"),
 "MARCA": MARCA,
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "TEL": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
 "IG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/></svg>',
}
t = (HERE / "index.src.html").read_text(encoding="utf-8")
t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
for k, v in I.items():
    t = t.replace("{{%s}}" % k, v)
assert "{{" not in t, "marcador sem valor: " + t[t.index("{{"):t.index("{{") + 30]
(SITE_DIR / "index.html").write_text(t, encoding="utf-8")
(SITE_DIR / "logo.svg").write_text(MARCA.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1), encoding="utf-8")
(SITE_DIR / "favicon.svg").write_text(FAV.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(' aria-hidden="true"', ''), encoding="utf-8")
(SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")
