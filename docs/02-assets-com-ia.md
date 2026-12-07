# 2. Imagens e vídeos com IA

O que faz o site impressionar não é o código: é o vídeo. O código só toca o vídeo na velocidade da rolagem.

## Como gerar

1. **Imagem-chave primeiro.** Gere a imagem principal de cada cena (Midjourney, Flux, Imagen, GPT Image ou similar) e aprove com o dono antes de gerar vídeo.
2. **Depois, o vídeo a partir da imagem.** Use um gerador de vídeo que aceite imagem inicial e, se possível, imagem final (Veo, Kling, Runway, Luma, Hailuo ou similar).
3. **Emende as cenas.** Use o último quadro do vídeo da cena 1 como imagem inicial da cena 2. Assim a rolagem parece um plano só.

## Regras para o prompt de vídeo

| Regra | Por quê |
| --- | --- |
| **Câmera travada** ("static camera, locked-off shot") | Câmera tremendo vira enjoo quando a pessoa rola devagar |
| **Fundo liso de uma cor** (ou verde para recortar) | Permite recortar o produto e trocar o fundo pelo tema do site |
| **5 a 8 segundos** | Vira 120 a 200 quadros; mais que isso pesa demais |
| **Movimento lento e contínuo** | A pessoa controla a velocidade; movimento rápido dá saltos |
| **Sem texto nem logo no vídeo** | Texto vai no HTML: é lido por leitor de tela, traduzível e nítido |
| **Produto inteiro dentro do quadro** | O canvas corta as bordas em telas diferentes |

Exemplo de prompt:

```text
Macro shot of liquid dark chocolate slowly pouring and pooling on a flat surface,
static camera, locked-off shot, plain deep green background, soft top-left key light,
glossy highlights, slow continuous motion, no text, no logo, 6 seconds.
```

## Do vídeo aos quadros

```bash
python ferramentas/video_para_quadros.py cena1.mp4 site/quadros/cena1 --quadros 150 --largura 1600
python ferramentas/video_para_quadros.py cena1.mp4 site/quadros/cena1-celular --quadros 90 --largura 800
```

O script usa o ffmpeg, gera WebP numerados (`001.webp`, `002.webp`…) e mostra o peso total. Para fundo verde, use `--recortar-verde` e os quadros saem com transparência.

## Direitos

- Leia os termos do gerador que você usar: alguns planos não permitem uso comercial.
- Não use marca, embalagem ou pessoa real que não seja do cliente.
- Guarde os prompts usados no `ROTEIRO.md`, para refazer uma cena depois.
