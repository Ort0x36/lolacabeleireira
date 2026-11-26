"""Logo da Lola Cabeleireira redesenhado em vetor a partir do logo do Instagram
(perfil de mulher em traço, três mechas de cabelo ao vento, "Lola" manuscrito e "Cabeleireira").

As letras viram curvas (path) a partir de fontes livres em fontes-logo/ (OFL):
  - Comfortaa 300 para "abeleireira" e Comfortaa 700 para o "C" grande;
  - Cormorant Garamond itálico 500 para "ola".
O "L" de Lola, o perfil e as mechas são desenhados à mão (curvas Catmull-Rom).
Coordenadas medidas no logo original (post 12-hd.jpg, 1 unidade = 1 px do recorte).
"""
import pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONTES = pathlib.Path(__file__).resolve().parent / "fontes-logo"
_cache = {}


def _fonte(nome):
    if nome not in _cache:
        _cache[nome] = TTFont(str(FONTES / nome))
    return _cache[nome]


def texto(fonte, s, x, base, tam, esp=0.0, sx=1.0, inc=0.0):
    """Texto em curvas (sx comprime na horizontal). Devolve (d, x_final)."""
    f = _fonte(fonte); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    k = tam / upm; pen = SVGPathPen(gs); cx = x
    for ch in s:
        g = cmap[ord(ch)]
        gs[g].draw(TransformPen(pen, (k * sx, 0, -k * inc, -k, cx, base)))
        cx += gs[g].width * k * sx + esp
    return pen.getCommands(), cx


def largura(fonte, s, tam, esp=0.0):
    return texto(fonte, s, 0, 0, tam, esp)[1]


def _f(v):
    return ("%.2f" % v).rstrip("0").rstrip(".")


def curva(pts, fechada=False):
    """Catmull-Rom -> Bézier cúbica."""
    n = len(pts)
    P = (lambda i: pts[i % n]) if fechada else (lambda i: pts[max(0, min(n - 1, i))])
    d = "M%s %s" % (_f(pts[0][0]), _f(pts[0][1]))
    for i in range(n if fechada else n - 1):
        p0, p1, p2, p3 = P(i - 1), P(i), P(i + 1), P(i + 2)
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += "C%s %s %s %s %s %s" % tuple(map(_f, (*c1, *c2, *p2)))
    return d + ("Z" if fechada else "")


def mecha(cima, baixo):
    """Mecha afinada: borda de cima (da cabeça para a ponta) e borda de baixo (da ponta para a cabeça)."""
    return curva(cima + baixo, fechada=True)


# mechas de cabelo (formas cheias)
MECHA1 = mecha([(54, 36.5), (51.8, 30), (54, 24.5), (60, 20), (68, 17.6), (80, 17), (95, 19.4), (110, 24.6), (124, 30.6), (134, 33.4), (142, 32.6), (150.5, 29.2)],
               [(143, 35.2), (134, 36.8), (124, 35.4), (111, 30.8), (97, 25.8), (84, 23.4), (72, 23.6), (64.6, 26.4), (61.2, 30.4), (60.6, 35), (57.4, 38.4)])
MECHA2 = mecha([(78.6, 42.4), (80.4, 38.4), (85, 35.6), (91, 35), (97.6, 36.8), (104, 40.4), (111, 45.4), (120, 49.8), (130, 52), (141, 50.6), (154.4, 46.6)],
               [(143, 53.8), (131, 56.6), (119, 55), (109, 50.6), (101, 45.6), (94.6, 42.4), (88.6, 41.4), (83.4, 43), (80.4, 45)])
MECHA3 = mecha([(106.6, 70.4), (108.6, 67.8), (114, 67.6), (121, 70), (127.6, 74.2), (134, 78.4), (140, 80.4), (147, 80.6), (152.4, 82.4), (159.6, 87.6)],
               [(152, 86.6), (146, 85.4), (139.4, 85.6), (132.6, 83.6), (126, 79.4), (119.6, 75.4), (113.6, 73.4), (108.6, 73.4)])
# traços finos (stroke)
TESTA_NARIZ = [(47.4, 39.6), (42.6, 46), (38.9, 53.5), (37.2, 61), (37.6, 66.4)]
L_TOPO = [(48.6, 59.4), (50.6, 57.6), (51.4, 60.4), (50, 64.6)]
L_HASTE = [(48.6, 59.4), (41.6, 67.4), (34, 76.4), (27.2, 83.4), (21.6, 88.4)]
L_BARRA = [(13.8, 74.2), (20.6, 77.6), (28, 79.6), (35.4, 80), (42.4, 78.8)]
QUEIXO = [(21.6, 88.4), (26.2, 91.6), (31.2, 94.6)]
PESCOCO = [(33.8, 102.4), (36.4, 106.4), (39.8, 113.4), (42.4, 122.6), (46.6, 129.2), (55, 129.6), (64, 127), (73, 122.2), (80.4, 117.8), (81.6, 121.4)]
# alto da cabeça: traço que afina da testa até a ponta
CABECA = mecha([(37.8, 34.6), (37.4, 27.6), (41.4, 19.6), (49.4, 13.8), (60, 11), (72, 10.4), (82.6, 11)],
               [(72, 12.4), (61, 13.2), (52, 16.6), (45.6, 22), (42.6, 28.6), (42.4, 34.2), (40.4, 36.6)])


def svg(cor="currentColor", com_texto=True, classe="", rotulo="Lola Cabeleireira"):
    cheio = [CABECA, MECHA1, MECHA2, MECHA3]; grosso = []
    linhas = [(TESTA_NARIZ, 3.1), (L_TOPO, 2.8), (L_HASTE, 3.3), (L_BARRA, 3.1), (QUEIXO, 3.1), (PESCOCO, 3.4)]
    if com_texto:
        cheio.append(texto("cormorant-700i.woff2", "ola", 41.6, 85.4, 21.4, 1.0, 1.08, 0.13)[0])
        c, xc = texto("comfortaa-700.woff2", "C", 82, 123.2, 41.5, 0, 1.06)
        grosso.append(c)
        x0 = xc + 0.4; alvo = 229.6 - x0; n = len("abeleireira") - 1
        nat = largura("comfortaa-500.woff2", "abeleireira", 25.1)
        sx = max(0.9, min(1.0, alvo / nat)); esp = (alvo - nat * sx) / n
        cheio.append(texto("comfortaa-500.woff2", "abeleireira", x0, 118.5, 25.1, esp, sx)[0])
        vb = "10 6 224 130"
    else:
        vb = "8 6 156 130"
    tr = "".join('<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"/>' % (curva(p), cor, w) for p, w in linhas)
    ch = '<path d="%s" fill="%s"/>' % (" ".join(cheio), cor)
    if grosso:
        ch += '<path d="%s" fill="%s" stroke="%s" stroke-width="1.4" stroke-linejoin="round"/>' % (" ".join(grosso), cor, cor)
    attrs = ' class="%s"' % classe if classe else ""
    acc = ' role="img" aria-label="%s"' % rotulo if rotulo else ' aria-hidden="true"'
    return '<svg viewBox="%s"%s%s>%s%s</svg>' % (vb, attrs, acc, ch, tr)


def favicon():
    """Ícone quadrado: o perfil com as mechas, branco sobre o caramelo do logo."""
    corpo = svg("#fff", com_texto=False, rotulo="")
    interno = corpo[corpo.index(">") + 1:-6]
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="22" fill="#9C7B60"/>'
            '<g transform="translate(6 10) scale(.56)">%s</g></svg>' % interno)


if __name__ == "__main__":
    out = pathlib.Path(__file__).resolve().parent / "logo-teste.html"
    out.write_text('<body style="margin:0;background:#9C6042;color:#fff"><div style="width:1100px">%s</div>'
                   '<div style="width:200px;display:inline-block">%s</div></body>' % (svg(), favicon()), encoding="utf-8")
    print(out)
