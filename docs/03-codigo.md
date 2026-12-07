# 3. O código

Três peças: **canvas** que desenha o quadro, **GSAP ScrollTrigger** que liga a rolagem ao número do quadro, e **Lenis** que deixa a rolagem macia. A demo completa está em [exemplo/index.html](../exemplo/index.html).

## Bibliotecas

| Biblioteca | Para quê | Licença |
| --- | --- | --- |
| [GSAP](https://gsap.com) + ScrollTrigger | Ligar rolagem a animação, prender seções (`pin`) | Gratuita, inclusive plugins e uso comercial, desde 30/04/2025 ([anúncio](https://webflow.com/blog/gsap-becomes-free)). A [licença padrão](https://gsap.com/standard-license) proíbe usar o GSAP em ferramentas visuais sem código que concorram com a Webflow |
| [Lenis](https://github.com/darkroomengineering/lenis) | Rolagem suave | MIT |

Versões usadas na demo: GSAP 3.15.1 e Lenis 1.3.30, com versão fixa no link da CDN.

```html
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.1/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.1/dist/ScrollTrigger.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/lenis@1.3.30/dist/lenis.min.js"></script>
```

## Sequência de quadros no canvas

```js
const canvas = document.querySelector('#cena');
const ctx = canvas.getContext('2d');
const total = 120;
const quadros = [];
const estado = { quadro: 0 };

function src(i) { return `quadros/${String(i + 1).padStart(3, '0')}.webp`; }

function desenhar() {
  const img = quadros[Math.round(estado.quadro)];
  if (!img || !img.complete) return;           // ainda carregando: mantém o anterior
  const dpr = Math.min(window.devicePixelRatio || 1, 2);
  const w = canvas.clientWidth, h = canvas.clientHeight;
  if (canvas.width !== w * dpr) { canvas.width = w * dpr; canvas.height = h * dpr; }
  const escala = Math.min(canvas.width / img.width, canvas.height / img.height); // "contain"
  const iw = img.width * escala, ih = img.height * escala;
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  ctx.drawImage(img, (canvas.width - iw) / 2, (canvas.height - ih) / 2, iw, ih);
}

gsap.to(estado, {
  quadro: total - 1,
  ease: 'none',
  snap: 'quadro',
  scrollTrigger: { trigger: '#palco', start: 'top top', end: '+=300%', scrub: 0.5, pin: true },
  onUpdate: desenhar,
});
```

Pontos que a IA costuma errar:
1. **`ease: 'none'`** na sequência. Com outra curva, o vídeo acelera e freia sozinho.
2. **`scrub` com número** (0,3 a 1) dá inércia; `scrub: true` fica duro.
3. **Limite o `devicePixelRatio` a 2.** Em tela 3x o canvas fica enorme e trava.
4. **Redimensione o canvas no `resize`** e redesenhe o quadro atual.
5. **Texto fora do canvas.** Títulos são HTML por cima, animados com ScrollTrigger próprio.

## Carregamento

1. Carregue o **primeiro quadro** antes de tudo e desenhe: a página nunca abre em branco.
2. Depois carregue os outros **em ordem de distância** do quadro atual (1, 10, 20… e depois preenche os buracos), para a rolagem rápida já ter quadros espalhados.
3. Quadro que ainda não chegou: desenhe o mais próximo que já carregou.

## Lenis com ScrollTrigger

```js
const lenis = new Lenis({ autoRaf: false });
lenis.on('scroll', ScrollTrigger.update);
gsap.ticker.add((t) => lenis.raf(t * 1000));
gsap.ticker.lagSmoothing(0);
```

Não use Lenis quando a pessoa pediu menos movimento ([04-desempenho-e-acessibilidade.md](04-desempenho-e-acessibilidade.md)).

## Alternativas

| Técnica | Quando usar |
| --- | --- |
| Sequência de imagens (esta) | Vídeo realista gerado por IA; controle quadro a quadro |
| `<video>` com `currentTime` pela rolagem | Protótipo rápido. Em muitos navegadores pula quadros: precisa de vídeo com todos os quadros-chave (`-g 1` no ffmpeg) e fica pesado |
| Three.js (3D em tempo real) | Produto que gira em qualquer ângulo, cor configurável. Exige modelo 3D |
| CSS `animation-timeline: scroll()` | Efeitos simples (texto, barra de progresso) sem biblioteca. Confira o suporte dos navegadores em [caniuse](https://caniuse.com/?search=animation-timeline) antes de depender dele |
