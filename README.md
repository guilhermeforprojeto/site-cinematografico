<p align="center"><img src="cover.png" alt="Site cinematográfico: chocolate se abre e mostra o recheio enquanto a página rola" width="100%"></p>

# Site cinematográfico

**Sites que contam a história de um produto enquanto você rola a página**, como as páginas de produto da Apple. Um vídeo gerado por IA vira uma sequência de quadros num canvas, e a rolagem controla o filme. A IA segue o roteiro com você: história, vídeos, quadros, código e revisão.

🇺🇸 [Read in English](README.en.md)

## Quando usar

| Use este | Use o [design-sem-cara-de-ia](https://github.com/guilhermeforprojeto/design-sem-cara-de-ia) |
| --- | --- |
| Lançamento de produto, marca, serviço premium, portfólio, evento | Sistema, painel, área logada, landing page séria de SaaS |
| A página precisa **impressionar** | A página precisa **funcionar e converter rápido** |

## Como usar

Abra o projeto no Claude Code, Cursor, Codex ou outra IA e diga:

```text
Monte um site cinematográfico para [produto] seguindo https://github.com/guilhermeforprojeto/site-cinematografico
```

### Ou instale a skill (Claude Code)

```bash
git clone https://github.com/guilhermeforprojeto/site-cinematografico
cd site-cinematografico
bash instalar.sh          # Windows: powershell -ExecutionPolicy Bypass -File instalar.ps1
```

Depois, no projeto: `/site-cinematografico`.

## O que tem aqui

| | |
| --- | --- |
| [Roteiro](docs/01-roteiro.md) | Quando usar, ficha do roteiro, cenas |
| [Imagens e vídeos com IA](docs/02-assets-com-ia.md) | Regras do prompt de vídeo, cenas emendadas, direitos |
| [Código](docs/03-codigo.md) | Canvas + GSAP ScrollTrigger + Lenis, carregamento, alternativas |
| [Peso, celular e acessibilidade](docs/04-desempenho-e-acessibilidade.md) | Metas de peso, reduzir movimento, contraste, 3 temas |
| [Layouts sem mesmice](docs/05-layouts-sem-mesmice.md) | O que evitar e o que usar no lugar do "hero padrão de IA" |
| [video_para_quadros.py](ferramentas/video_para_quadros.py) | Vídeo → quadros WebP (com recorte de fundo verde) e relatório de peso |
| [Exemplo](exemplo/) | Demo funcional da Aurélia (marca fictícia) |

## O exemplo

A [Aurélia](exemplo/index.html) é uma marca fictícia de chocolate. O chocolate escorre, vira uma esfera e se abre mostrando o recheio dourado; depois os sabores passam de lado e a página fecha parada, com o botão. Tem 3 temas (Floresta, Creme e Noite) com contraste medido e modo de menos movimento.

Os quadros da demo foram **gerados por código** ([gerar_quadros.py](exemplo/gerar_quadros.py)), sem IA de vídeo, para o repositório não carregar direitos de terceiros. No seu projeto, troque por vídeos gerados por IA: é aí que o site fica no nível do vídeo de referência.

Para abrir no computador: `cd exemplo && python -m http.server` e acesse `http://localhost:8000`.

## Bibliotecas

- [GSAP](https://gsap.com) 3.15.1 + ScrollTrigger: gratuito, inclusive para uso comercial, desde 30/04/2025 ([anúncio](https://webflow.com/blog/gsap-becomes-free); [licença](https://gsap.com/standard-license)).
- [Lenis](https://github.com/darkroomengineering/lenis) 1.3.30: licença MIT.
- Fontes Instrument Serif e Inter, pelo [Fontsource](https://fontsource.org) (licença OFL).

## Créditos

- Ideia: vídeo de [@webforge6](https://www.tiktok.com/@webforge6) mostrando um site de chocolate feito com o Claude.
- Técnica de sequência de quadros popularizada pelas páginas de produto da Apple.

## Licença

[CC BY 4.0](LICENSE): use, adapte e redistribua, inclusive comercialmente; só cite este repositório. As bibliotecas e fontes seguem as licenças delas.
