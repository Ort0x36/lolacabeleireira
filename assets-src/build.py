"""Gera ../index.html, favicon.svg, logo.svg, robots.txt e sitemap.xml a partir de index.src.html.
Uso: python3 assets-src/build.py   (rodar dentro de <projeto>/site)
O _ferramentas/publicar.py troca SITE sozinho pelo domínio real da Vercel."""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
sys.path.insert(0, str(HERE))
import logo  # noqa: E402

SITE = "https://lolacabeleireira.vercel.app/"
OG_VER = 1
PREVIEW = True   # noindex enquanto for prévia

# Logo redesenhado em vetor (SVG) a partir do logo real do salão (ver logo.py). Nunca recortar imagem do Instagram.
MARCA = logo.svg(classe="marca")
MECHAS = logo.svg(com_texto=False, classe="mechas", rotulo="")


def ic(corpo):
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % corpo


I = {
 "MARCA": MARCA,
 "MECHAS": MECHAS,
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "TEL": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
 "IG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.4" cy="6.6" r=".6" fill="currentColor"/></svg>',
 "ACESS": ic('<circle cx="12" cy="4.5" r="1.6"/><path d="M12 7v6h5l2 5M12 10h5M9.5 11.2A5 5 0 1 0 15 18.6"/>'),
 "TACA": ic('<path d="M8 3.5h8v4.5a4 4 0 0 1-8 0zM8 5H5a3 3 0 0 0 3.4 3M16 5h3a3 3 0 0 1-3.4 3M12 12v4.5M8.5 20.5h7M9.5 16.5h5v4h-5z"/>'),
 "ESTRELA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.8l2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17.2l-5.7 3.1 1.2-6.4L2.8 9.5l6.4-.8z"/></svg>',
 # ícones dos serviços (traço fino, como o logo)
 "I_CORTE": ic('<circle cx="6" cy="7" r="2.6"/><circle cx="6" cy="17" r="2.6"/><path d="M8.2 8.4 20 17M8.2 15.6 20 7"/>'),
 "I_ESCOVA": ic('<rect x="9" y="2.5" width="6" height="11" rx="3"/><path d="M12 13.5V21.5M7 5h2M7 8h2M7 11h2M15 5h2M15 8h2M15 11h2"/>'),
 "I_PROG": ic('<path d="M7 3v18M12 3v18M17 3v18"/>'),
 "I_HIDRA": ic('<path d="M12 3s6 6.6 6 11a6 6 0 0 1-12 0c0-4.4 6-11 6-11z"/><path d="M9.2 14.6a2.8 2.8 0 0 0 2.8 2.8"/>'),
 "I_LUZES": ic('<path d="M5 3c3 5-3 9 0 18M11 3c3 5-3 9 0 18M17 3c3 5-3 9 0 18"/><path d="M20.5 4.5l.6 1.4 1.4.6-1.4.6-.6 1.4-.6-1.4-1.4-.6 1.4-.6z"/>'),
 "I_COR": ic('<circle cx="12" cy="12" r="8.5"/><path d="M12 3.5v17"/><path d="M12 3.5a8.5 8.5 0 0 1 0 17z" fill="currentColor" stroke="none"/>'),
 "I_ESTET": ic('<path d="M12 3c2.5 2.8 2.5 6 0 9-2.5-3-2.5-6.2 0-9zM12 12c3.6-1.6 6.6-.8 8.5 1.8-3.4 1.6-6.4.8-8.5-1.8zM12 12c-3.6-1.6-6.6-.8-8.5 1.8 3.4 1.6 6.4.8 8.5-1.8zM12 12v9"/>'),
 "I_MAOS": ic('<path d="M8 21v-6.5L5.6 11a1.6 1.6 0 0 1 2.6-1.8L10 11.5V4.5a1.5 1.5 0 0 1 3 0V10M13 6.5a1.5 1.5 0 0 1 3 0V11M16 8.5a1.5 1.5 0 0 1 3 0V16a5 5 0 0 1-5 5h-3"/>'),
 "I_CRONO": ic('<rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/><circle cx="8" cy="15" r="1.3" fill="currentColor"/><circle cx="12" cy="15" r="1.3"/><circle cx="16" cy="15" r="1.3" fill="currentColor"/>'),
 "I_SELA": ic('<path d="M4 7c4-3 12-3 16 0M4 12c4-3 12-3 16 0M4 17c4-3 12-3 16 0"/>'),
 "I_VELA": ic('<path d="M12 3.5c1.6 1.8 1.6 3.6 0 5-1.6-1.4-1.6-3.2 0-5z"/><rect x="9" y="10.5" width="6" height="10.5" rx="1.2"/><path d="M12 8.5v2"/>'),
}
t = (HERE / "index.src.html").read_text(encoding="utf-8")
t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
for k, v in I.items():
    t = t.replace("{{%s}}" % k, v)
assert "{{" not in t, "marcador sem valor: " + t[t.index("{{"):t.index("{{") + 30]
(SITE_DIR / "index.html").write_text(t, encoding="utf-8")
(SITE_DIR / "favicon.svg").write_text(logo.favicon(), encoding="utf-8")
(SITE_DIR / "logo.svg").write_text(logo.svg(cor="#9C6042").replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1), encoding="utf-8")
(SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")
