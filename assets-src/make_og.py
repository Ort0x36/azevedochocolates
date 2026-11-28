"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Regras: nome/logo grande e legível, frase que diz o que é, uma foto real ou o logo grande,
1 ou 2 selos verdadeiros (nota do Google, bairro). JPEG abaixo de 300 KB."""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600&family=Hanken+Grotesk:wght@600;700&family=Playfair+Display:ital,wght@0,700;1,500&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;background:#F6F1E9;font-family:"Hanken Grotesk",sans-serif;position:relative}}
.esq{{position:absolute;left:64px;top:40px;width:610px}}
.logo{{width:250px}}
h1{{font:700 52px/1.06 "Playfair Display",serif;color:#5C3717;margin:20px 0 14px}} h1 em{{font-style:italic;font-weight:500;color:#7A5232}}
p{{font-size:24px;color:#6B5644;line-height:1.35;max-width:540px}}
.selos{{display:flex;gap:12px;margin-top:22px}} .selos span{{background:#5C3717;color:#fff;border-radius:999px;padding:10px 20px;font-weight:700;font-size:20px}} .selos span.c{{background:#fff;color:#5C3717;border:2px solid #B8A280}}
.arco-m{{position:absolute;right:58px;top:46px;width:400px;height:560px;border-radius:999px 999px 26px 26px;background:#B8A280}}
.arco{{position:absolute;right:76px;top:32px;width:400px;height:560px;border-radius:999px 999px 26px 26px;overflow:hidden;box-shadow:0 26px 50px -24px rgba(58,34,16,.6)}}
.arco img{{width:100%;height:100%;object-fit:cover}}
.babado{{position:absolute;left:0;right:0;bottom:0;height:22px;background:radial-gradient(circle at 15px 22px,#5C3717 14px,transparent 15px) 0 0/30px 22px}}
</style></head><body><div class="esq"><div class="logo"><svg viewBox="0 0 400 276" role="img" aria-label="Azevedo Chocolates, Brazil Sweets"><defs><path id="az-arco" d="M122 214 Q200 258 278 214"/></defs><path d="M42 54 H118 Q200 8 282 54 H358 Q382 54 382 78 V196 Q382 220 358 220 H296 Q200 306 104 220 H42 Q18 220 18 196 V78 Q18 54 42 54 Z" fill="#F4F0E8" stroke="#5C3717" stroke-width="11"/><path d="M54 68 H122 Q200 28 278 68 H346 Q368 68 368 90 V188 Q368 206 350 206 H292 Q200 290 108 206 H50 Q32 206 32 188 V90 Q32 68 54 68 Z" fill="none" stroke="#5C3717" stroke-width="2.4"/><path d="M120 88 H66 a11 11 0 1 0 8 14 a5 5 0 1 0 -6 -6 M280 88 H334 a11 11 0 1 1 -8 14 a5 5 0 1 1 6 -6" fill="none" stroke="#5C3717" stroke-width="3.2" stroke-linecap="round"/><g fill="none" stroke="#C7A779" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M196 128 C200 104 206 84 214 60"/><path d="M214 60 C206 50 208 38 216 30 C224 40 222 52 214 60 Z"/><path d="M206 80 C220 76 230 66 232 54 C220 56 210 66 206 80 Z"/><path d="M203 92 C192 86 186 74 188 62 C198 68 204 80 203 92 Z"/><path d="M200 108 C212 106 222 98 226 88 C214 88 204 96 200 108 Z"/><path d="M198 118 C188 114 182 106 180 96 C190 98 197 106 198 118 Z"/></g><text x="200" y="160" text-anchor="middle" font-family="Cinzel, 'Cormorant SC', Georgia, serif" font-weight="600" font-size="54" fill="#5C3717" textLength="262" lengthAdjust="spacingAndGlyphs">AZEVEDO</text><text x="200" y="189" text-anchor="middle" font-family="Cinzel, Georgia, serif" font-weight="600" font-size="21" fill="#C2A06E" letter-spacing="3" textLength="196" lengthAdjust="spacingAndGlyphs">CHOCOLATES</text><path d="M188 202 H212" stroke="#C2A06E" stroke-width="2"/><g fill="#B8A280"><path d="M108 200 l4 -6 4 6 -4 6 z"/><path d="M284 200 l4 -6 4 6 -4 6 z"/></g><text font-family="Cinzel, Georgia, serif" font-weight="600" font-size="15" fill="#5C3717" letter-spacing="3"><textPath href="#az-arco" startOffset="50%" text-anchor="middle">BRAZIL SWEETS</textPath></text></svg></div><h1>Brazilian cakes &amp; <em>brigadeiros</em>, handmade in Dublin 8</h1><p>Build your cake from the menu and send the order on WhatsApp.</p><div class="selos"><span>&#9733; 5.0 on Google</span><span class="c">The Liberties, Thomas St</span></div></div><div class="arco-m"></div><div class="arco"><img src="{IMG}/bolo-morangos.jpg"></div><div class="babado"></div></body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
