# 4. Peso, celular e acessibilidade

Site cinematográfico tem fama de ser lindo no notebook do designer e travar no celular do cliente. Estas regras evitam isso.

## Peso

| Item | Meta |
| --- | --- |
| Quadros por cena | 90 a 150 no computador; 60 a 90 no celular |
| Peso por quadro (WebP) | Até 60 KB no computador; até 30 KB no celular |
| Peso total da primeira cena | Até 5 MB no computador; até 2 MB no celular |
| Primeiro quadro visível | Antes de 2,5 segundos |

Use `<link rel="preload" as="image">` no primeiro quadro e escolha o conjunto (computador ou celular) pela largura da tela antes de começar a carregar.

## Celular

1. Conjunto de quadros menor (`--largura 800`).
2. Seções presas (`pin`) mais curtas: rolar 300% da tela no polegar cansa; 150% a 200% basta.
3. Teste com a barra do navegador aparecendo e sumindo: use `100svh`, não `100vh`.
4. Nada que dependa de passar o mouse por cima.

## Menos movimento

Quem ativou "reduzir movimento" no sistema (`prefers-reduced-motion: reduce`) recebe:
1. Rolagem normal, sem Lenis.
2. Sem `pin` e sem sequência: cada cena mostra **um quadro parado** (o mais bonito da cena).
3. Textos aparecem já visíveis, sem deslizar.

```js
const menosMovimento = matchMedia('(prefers-reduced-motion: reduce)').matches;
```

## Leitura e contraste

1. **Todo texto é HTML real**, nunca parte do vídeo.
2. **Contraste de pelo menos 4,5:1** entre o texto e o que está atrás dele ([WCAG 2.2, critério 1.4.3](https://www.w3.org/TR/WCAG22/#contrast-minimum)). Texto em cima de vídeo varia a cada quadro: ponha o texto numa área sem produto ou use uma faixa de fundo.
3. O canvas tem `role="img"` e um `aria-label` descrevendo a cena.
4. Botões e links alcançáveis pelo teclado, com foco visível.
5. **Pelo menos 3 temas** (ex.: escuro, claro e alto contraste), com o contraste medido nos três. Quadros com transparência deixam o fundo mudar com o tema.

## Antes de entregar

- [ ] Primeiro quadro aparece sem tela branca
- [ ] Rolagem rápida não mostra canvas vazio
- [ ] Celular de 390 px rola sem travar
- [ ] "Reduzir movimento" mostra quadros parados
- [ ] Contraste de 4,5:1 nos três temas
- [ ] Console sem erros
