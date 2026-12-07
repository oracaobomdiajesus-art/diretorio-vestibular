# Diretório Vestibular

Site leve para consultar as obras, os autores e a linha do tempo da literatura cobrada nos vestibulares. Cada item tem um botão "Abrir no Notion", onde o conteúdo completo é escrito.

- `src/data.js`: dados (períodos, autores, obras), copiados do Notion.
- `src/template.html`: layout do site.
- `public/index.html`: o site pronto, gerado com `python3 build.py`.

Publicação: Cloudflare Workers (static assets), configurado em `wrangler.jsonc`. Deploy: `npx wrangler deploy`, sem comando de build.
