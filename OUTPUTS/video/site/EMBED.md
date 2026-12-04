# Vídeo da Secretária de IA no site

Suba os arquivos para a mesma pasta das imagens do site e troque a imagem do mockup por este bloco.

Página em português (`/solucoes/secretaria-ia/`):

```html
<video class="secretaria-video" autoplay muted loop playsinline preload="metadata"
       poster="secretaria-ia-pt-poster.jpg" aria-label="Demonstração ilustrativa da Secretária de IA no WhatsApp">
  <source src="secretaria-ia-pt.mp4" type="video/mp4">
</video>
```

Página em inglês (`/en/solutions/ai-secretary/`):

```html
<video class="secretaria-video" autoplay muted loop playsinline preload="metadata"
       poster="secretaria-ia-en-poster.jpg" aria-label="Illustrative demonstration of the AI Secretary on WhatsApp">
  <source src="secretaria-ia-en.mp4" type="video/mp4">
</video>
```

CSS sugerido:

```css
.secretaria-video{width:100%;max-width:360px;aspect-ratio:9/16;border-radius:28px;display:block;margin:0 auto;background:#1d1d1f}
```

- `muted` + `playsinline` são obrigatórios para o vídeo tocar sozinho no celular (iPhone).
- O vídeo tem som; no site ele começa mudo. Para deixar o visitante ligar o som, acrescente `controls`.
- Arquivos web: 720×1280, cerca de 1 MB cada. As versões em alta para Reels estão na pasta de cima.

---

# Vídeo do Tower no site

Mesmo código, trocando os arquivos:

- Português (`/solucoes/tower/`): `tower-pt.mp4` e capa `tower-pt-poster.jpg`, `aria-label="Conversa ilustrativa com o Tower"`
- Inglês (`/en/solutions/tower/`): `tower-en.mp4` e capa `tower-en-poster.jpg`, `aria-label="Illustrative conversation with Tower"`

Links para baixar:
- https://raw.githubusercontent.com/clubeq21-bit/post-creator/claude/focused-knuth-s25nl4/OUTPUTS/video/site/tower-pt.mp4
- https://raw.githubusercontent.com/clubeq21-bit/post-creator/claude/focused-knuth-s25nl4/OUTPUTS/video/site/tower-pt-poster.jpg
- https://raw.githubusercontent.com/clubeq21-bit/post-creator/claude/focused-knuth-s25nl4/OUTPUTS/video/site/tower-en.mp4
- https://raw.githubusercontent.com/clubeq21-bit/post-creator/claude/focused-knuth-s25nl4/OUTPUTS/video/site/tower-en-poster.jpg
