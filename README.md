# Lola Cabeleireira · landing (prévia)

Não edite `index.html` direto: ele é gerado.

- `python3 assets-src/build.py`: gera `index.html`, `favicon.svg`, `logo.svg`, `robots.txt` e `sitemap.xml`.
  - Em `build.py`: `SITE` (domínio real da Vercel), `OG_VER`, `PREVIEW` (noindex ligado na prévia).
  - O logo (perfil com as três mechas, "Lola" e "Cabeleireira") é redesenhado em vetor em `assets-src/logo.py`. As letras viram curvas a partir das fontes livres em `assets-src/fontes-logo/` (Comfortaa e Cormorant Garamond, licença OFL); o perfil e as mechas são desenhados à mão.
- `python3 assets-src/make_og.py`: gera `og-image.jpg` (imagem do link no WhatsApp).
- `WHATSAPP_NUMBER` fica no começo do `<script>` em `assets-src/index.src.html`. Vazio na prévia. Os posts do salão mostram o WhatsApp (011) 9.9798-7097, que vira `5511997987097`; confirmar com o salão antes de ligar.
- Ideia principal: "Ficha da cadeira". A cliente escolhe comprimento, tipo, química e o que o cabelo anda pedindo; o desenho do retrato muda na hora (função `fio()` no script) e a ficha sai pronta no WhatsApp.
- Sem fotos: as artes do Instagram usam modelos de banco de imagem ou imagens geradas, e o post do prêmio tem uma adolescente. A página usa o logo, a ilustração e ícones.
- Frases de humor e dicas copiadas dos posts do Instagram do salão (@lola_cabeleireira).
