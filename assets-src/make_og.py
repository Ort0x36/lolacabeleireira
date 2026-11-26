"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Logo grande (redesenhado em vetor), o que é, onde fica e 2 selos verdadeiros (prêmio que o salão divulga e nota do Google).
JPEG abaixo de 300 KB."""
import pathlib, sys
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import logo  # noqa: E402

MARCA = logo.svg(cor="#fff", rotulo="")
MECHAS = logo.svg(cor="#fff", com_texto=False, rotulo="")
TACA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M8 3.5h8v4.5a4 4 0 0 1-8 0zM8 5H5a3 3 0 0 0 3.4 3M16 5h3a3 3 0 0 1-3.4 3M12 12v4.5M8.5 20.5h7M9.5 16.5h5v4h-5z"/></svg>'
ESTR = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.8l2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17.2l-5.7 3.1 1.2-6.4L2.8 9.5l6.4-.8z"/></svg>'
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Mulish:wght@600;800&family=Patrick+Hand&family=Tenor+Sans&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;display:grid;grid-template-columns:560px 1fr;font-family:Mulish,sans-serif;background:#F6F1EE;color:#2E201A}}
.esq{{background:#9C7B60;position:relative;display:grid;place-items:center;overflow:hidden}}
.esq .m{{width:500px;position:relative;z-index:1}}
.esq .v{{position:absolute;width:620px;right:-260px;bottom:-250px;opacity:.1}}
.dir{{padding:60px 56px 50px 56px;display:flex;flex-direction:column;justify-content:center}}
.k{{font:800 17px Mulish;letter-spacing:.2em;text-transform:uppercase;color:#874F33}}
h1{{font:400 58px/1.06 "Tenor Sans",serif;margin:18px 0 0;letter-spacing:-.01em}}
h1 em{{font-style:normal;color:#9C6042;display:block;margin-top:6px}}
.selos{{display:grid;gap:12px;margin-top:34px}}
.s{{display:flex;align-items:center;gap:16px;font:600 19px/1.3 Mulish;color:#6E594C}}
.s i{{flex:none;width:50px;height:50px;border-radius:50%;background:#4A3127;color:#E6C9A8;display:grid;place-items:center}}.s i svg{{width:26px;height:26px}}
.s b{{font-weight:800;display:block;font-size:22px;color:#2E201A}}
</style></head><body>
<div class="esq"><div class="v">{MECHAS}</div><div class="m">{MARCA}</div></div>
<div class="dir">
 <span class="k">Salão de beleza · Ribeirão Pires</span>
 <h1>Chuva? Apagão? Ataque alienígena?<em>A Lola atende.</em></h1>
 <div class="selos">
  <div class="s"><i>{TACA}</i><span><b>Melhor Salão de Beleza de Ribeirão Pires</b>Prêmio Melhores do Ano Oficial, dois anos seguidos</span></div>
  <div class="s"><i>{ESTR}</i><span><b>4,8 no Google</b>Rua Alfredo Andreolli, 33, Centro</span></div>
 </div>
</div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
