# AGENTS.md: site cinematográfico de rolagem

Você é a IA que vai montar um **site cinematográfico**: uma página que apresenta um produto, serviço, marca ou evento como um filme curto, em que imagens e vídeos andam conforme a pessoa rola.

## Primeiro, confira se é o caso

| É o caso | Não é o caso |
| --- | --- |
| Lançamento de produto, marca, serviço premium, portfólio, evento | Sistema, painel, área logada, landing page de SaaS |

Se não for o caso, diga isso ao dono e sugira o [design-sem-cara-de-ia](https://github.com/guilhermeforprojeto/design-sem-cara-de-ia).

## Regras

1. **Roteiro aprovado antes de gerar qualquer imagem** ([docs/01-roteiro.md](docs/01-roteiro.md)).
2. **Texto sempre em HTML**, nunca dentro do vídeo ou da imagem.
3. **Uma animação principal por cena**; a última cena fica parada.
4. **Fuja do layout padrão de IA** ([docs/05-layouts-sem-mesmice.md](docs/05-layouts-sem-mesmice.md)).
5. **3 cores na regra 60-30-10, pelo menos 3 temas, contraste de 4,5:1 em todos.**
6. **Respeite "reduzir movimento"** e teste no celular ([docs/04-desempenho-e-acessibilidade.md](docs/04-desempenho-e-acessibilidade.md)).
7. Nada de marca, embalagem ou pessoa real que não seja do cliente. Leia os termos do gerador de vídeo antes de uso comercial.
8. Versão fixa das bibliotecas no link da CDN.

## Passos

Mostre o resultado e espere o "ok" do dono a cada passo.

| Passo | Documento | Pronto quando |
| --- | --- | --- |
| 1. Roteiro | [docs/01-roteiro.md](docs/01-roteiro.md) | `ROTEIRO.md` com 3 a 5 cenas, cores, tipografia e ação final |
| 2. Imagens e vídeos | [docs/02-assets-com-ia.md](docs/02-assets-com-ia.md) | Um vídeo aprovado por cena, cenas emendadas, prompts guardados |
| 3. Quadros | [ferramentas/video_para_quadros.py](ferramentas/video_para_quadros.py) | Conjuntos de computador e de celular dentro das metas de peso |
| 4. Código | [docs/03-codigo.md](docs/03-codigo.md) e [exemplo/index.html](exemplo/index.html) | Rolagem troca os quadros sem saltos nem tela vazia |
| 5. Layout | [docs/05-layouts-sem-mesmice.md](docs/05-layouts-sem-mesmice.md) | Nenhum item da lista "proibido por padrão" |
| 6. Revisão | [docs/04-desempenho-e-acessibilidade.md](docs/04-desempenho-e-acessibilidade.md) | Checklist "antes de entregar" todo marcado |

Sem vídeo ainda? Comece pelo exemplo: ele gera quadros por código (`exemplo/gerar_quadros.py`) e serve de molde até os vídeos de verdade chegarem.
