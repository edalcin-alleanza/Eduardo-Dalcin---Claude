---
name: bling-cadastro-produto
description: Cadastra peças novas (semijoias) da Joy to Joy no Bling a partir da foto, do fornecedor e do preço de custo informados pelo usuário. Sugere o nome pela foto no padrão da loja, sugere o preço de venda pela curva preço × custo praticada, e grava com NCM 7113.20.00, dimensões 7 × 17 × 21 cm, código sequencial e fornecedor vinculado. Use quando o usuário pedir para cadastrar, criar ou incluir produto novo no Bling.
---

# Cadastro de produto novo no Bling (Joy to Joy)

O usuário manda **foto(s)** da peça, o **fornecedor** e o **preço de custo** (e às vezes o código da peça no fornecedor). Você propõe nome e preço, mostra a ficha, e só grava depois da aprovação.

## Padrão fixo

| Campo | Valor |
|---|---|
| NCM (`tributacao.ncm`) | **`7113.20.00`** sempre, salvo se o usuário disser outro |
| Origem (`tributacao.origem`) | `0` (nacional) |
| Dimensões | altura **7**, largura **17**, profundidade **21**, `unidadeMedida: "1"` (cm) |
| Peso | `pesoLiquido: 0.1`, `pesoBruto: 0.12` (kg), como nas peças atuais |
| Tipo / formato / situação | `tipo: "P"`, `formato: "S"`, `situacao: "A"` |
| Unidade | `"UN"` · `condicao: "1"` (novo) · `tipoProducao: "T"` (terceiros) · `volumes: 1` · `itensPorCaixa: 1` |
| Marca | `"Joy To Joy"` |
| Código (SKU) | **sequencial**: maior código existente + 1 (ver passo 4) |
| Fornecedor | vinculado depois de criar o produto, com o custo informado (ver passo 6) |

## Categoria (pela 1ª palavra do nome)

| Peça | Categoria Bling (id) |
|---|---|
| Brinco, Trio de Brincos, Duo de Brincos | Brincos (3550621) |
| Colar, Choker, Gargantilha, Pingente | Colar (3550620) |
| Pulseira, Bracelete | Pulseirismo (3550622) |
| Anel | Anel (3550624) |
| Tiara | Tiara (3550625) |
| Presilha, piranha, acessório de cabelo | Acessórios de Cabelo (3550626) |
| Tornozeleira | Tornozeleira (3927041) |
| Conjunto | Conjuntos (4531857) — kits com composição não entram nesta skill |
| Outros (gloss, kit autocuidado…) | Acessórios gerais (3927039) |

Se os IDs mudarem, liste com a ferramenta de categorias de produto do Bling e atualize esta tabela.

## Nome sugerido (a partir da foto)

Formato: **`[Tipo] [Modelo/forma] [Linha/flor] [Cor/acabamento] [Pedra/detalhe] Banhado a Ouro 18k`** (até 120 caracteres; o Bling corta acima disso).

- Peça prateada: `Banhado a Ródio Branco`. Dois banhos: `Banhado a Ouro 18k e Ródio Branco`.
- Use o **vocabulário que já existe no catálogo**, para manter a busca e os vínculos coerentes:
  - Tipo/forma: Brinco, Trio de Brincos, Duo de Brincos, Colar, Choker, Pingente, Anel Ajustável / Anel Regulável, Bracelete, Pulseira; Aro Fino 3mm, Chapa, Chapa Sanfonada, Chapa Amassada, Orgânico, Esfera / Meia Esfera, Gota, Oval, Argola, Ear Cuff, Ponto de Luz, Corrente Veneziana, Maxi / Mini, Elos.
  - Linhas/flores: Orquídea Violacea, Mini Orquídea, Camélia, Hibisco, Beija Flor, Borboleta, Flor de Amêndoa, Sakura, Vitória Régia, Jasmim, Lírio.
  - Acabamento/cor: Esmaltado, Perolado, Cravejada, Fúcsia, Rosa Claro, Rosé, Pink, Champagne, Aqua, Turquesa, Cherry, Borgonha, Coral, Lavanda, Verde Menta, Azul Metálico, Vermelho Escarlate.
  - Pedras/detalhes: Pedra Aqua, Pedra Rosa, Pedra Turmalina, Pérola, Pérola em Gota, Zircônia, Cristal.
- **Não invente material**: pedra sem identificação vira "Pedra [cor]" (ex.: "Pedra Rosa"), não "Quartzo Rosa"/"Turmalina", a menos que o usuário ou o fornecedor diga.
- Se a peça for **outra cor de um modelo que já existe**, copie o nome do irmão trocando só a cor (procure com a busca por nome do Bling, ex.: `nome: "Brinco Mini Orquídea"`).
- Ofereça o nome principal e 1–2 alternativas. Confira que não existe produto com o mesmo nome (listagem com `nome` e `criterio: "5"`).

## Preço sugerido

Use o script (curva tirada dos produtos ativos do Bling, dez/2026):

```bash
python3 .claude/skills/bling-cadastro-produto/sugerir_preco.py <custo> [<custo> ...]
```

Referência rápida do que praticamos (preço sempre terminado em **9,90**):

| Custo | Preço típico | Markup |
|---|---|---|
| ~R$ 22–26 | R$ 99,90–109,90 | ≈4,2x |
| ~R$ 30 | R$ 109,90–119,90 | ≈3,9x |
| ~R$ 40 | R$ 139,90–149,90 | ≈3,5x |
| ~R$ 50 | R$ 149,90–169,90 | ≈3,2x |
| ~R$ 60 | R$ 169,90 | ≈2,9x |
| ~R$ 70 | R$ 179,90–199,90 | ≈2,7x |
| ~R$ 90 | R$ 199,90–249,90 | ≈2,4x |
| ~R$ 130+ | R$ 259,90–295,90 | ≈2,1x |

Ajustes antes de propor:
1. **Mesmo modelo em outra cor** → mesmo preço do irmão (prevalece sobre a curva).
2. **Peças parecidas** (mesmo tipo e linha) → mostre 2–3 delas com custo e preço como referência (listagem do Bling com `nome` e `fields: ["nome","preco","precoCusto"]`).
3. Linhas com preço próprio: Brinco Flor Orquídea Violacea 197,90 · Brinco Mini Orquídea Violacea com pedra 159,90 · Brinco Mini Orquídea 127,90/139,90 · Colar Aro Fino 3mm 169,90 · Anel Ajustável Gota 149,90 · Bracelete Aro Fino 159,90.
4. Se o sugerido cair logo acima de **R$ 159,90**, mencione que até 159,90 a peça entra na categoria **Presentes** da Shoppub — o usuário decide.

Mostre: custo, preço sugerido, markup resultante, faixa e as referências. **O usuário aprova o preço.**

## Passo a passo

1. **Dados** – confirme que tem: foto, fornecedor, custo. Se faltar algo, pergunte (o código da peça no fornecedor é opcional, mas peça se o usuário costuma informar — vem em notas/etiquetas tipo `BRZ14610001`).
2. **Foto** – serve só para sugerir o nome: **não cadastre foto no Bling** (as fotos ficam só na Shoppub, pela skill shoppub-lancamento). Olhe a imagem: tipo da peça, forma, cor, acabamento (esmaltado, perolado, cravejado), pedras, banho (dourado/prateado). Com várias peças, numere e associe cada foto a uma peça e confirme com o usuário.
3. **Proposta** – monte uma tabela por peça com: nome sugerido (+ alternativas), categoria, custo, preço sugerido (markup e referências), fornecedor, NCM, dimensões, código previsto. **Espere a aprovação** (o usuário pode trocar nome, preço ou NCM).
4. **Código** – liste os últimos produtos incluídos (`criterio: "1"`, `limite: 5`, `fields: ["codigo"]`) e use o maior código numérico + 1 (ex.: `16306307506` → `16306307507`). Em lote, siga a sequência. Antes de gravar, confirme que o código não existe (`codigos: [...]`, `criterio: "5"`).
5. **Criar produto** – ferramenta de criar produto do Bling, um por peça:
   ```json
   {
     "nome": "<nome aprovado>",
     "codigo": "<código>",
     "preco": 159.9,
     "tipo": "P", "situacao": "A", "formato": "S",
     "unidade": "UN", "condicao": "1", "tipoProducao": "T",
     "marca": "Joy To Joy",
     "pesoLiquido": 0.1, "pesoBruto": 0.12,
     "volumes": 1, "itensPorCaixa": 1,
     "dimensoes": { "altura": 7, "largura": 17, "profundidade": 21, "unidadeMedida": "1" },
     "categoria": { "id": 3550621 },
     "tributacao": { "ncm": "7113.20.00", "origem": 0 }
   }
   ```
   Nunca envie `id`. Guarde o `id` retornado. **Em lote, crie um produto de cada vez** (nunca em paralelo): em dez/2026, dois produtos criados no mesmo segundo não chegaram à Shoppub pela integração.
6. **Fornecedor** – busque o contato pelo nome que o usuário deu (listagem de contatos com `pesquisa: "<nome>"`). Se houver mais de um ou nenhum, mostre as opções e pergunte; não crie contato sem o usuário pedir. Fornecedor já usado: **ZADOR OFICIAL - LTDA** (id 18522088744). Depois vincule com a ferramenta de criar produto fornecedor:
   ```json
   {
     "produto": { "id": <id do produto> },
     "fornecedor": { "id": <id do contato> },
     "codigo": "<código da peça no fornecedor, se houver>",
     "precoCompra": <custo>,
     "precoCusto": <custo>,
     "padrao": true
   }
   ```
7. **Conferir** – releia o produto pelo ID e confira nome, código, preço, NCM, dimensões, categoria e fornecedor/custo. Se algo divergir, avise (não há ferramenta de edição completa; para ajustes pontuais use a de atualização parcial de produto).
8. **Shoppub** – confira se cada SKU chegou à Shoppub (`GET https://www.joytojoy.com.br/api/v1/produtos/?sku=<código>`). Se algum não chegar em alguns minutos, crie lá com o **mesmo SKU do Bling** e os mesmos dados que a integração grava (`POST /api/v1/produtos/` com `sku`, `nome`, `tipo: 0`, `ativo: false`, `atributo_grupo: 169`, `preco_custo`, `peso: 119`, `altura: 7`, `largura: 17`, `comprimento: 21`, `ncm`, `estoque`) e confira com um GET que existe **um só** produto com aquele SKU. Preços e o resto do lançamento ficam para a skill shoppub-lancamento.
9. **Resumo** – tabela por peça: ID, código (SKU), nome, preço, custo, markup, fornecedor, NCM. Lembre que:
   - o **estoque** entra pela compra/nota de entrada, não neste cadastro;
   - o próximo passo é o lançamento na loja (fotos, SEO, categorias, descrição) com a skill **shoppub-lancamento**, usando os SKUs criados.

## Regras

- Nada é gravado antes de o usuário aprovar nome e preço.
- Não envie imagens (`midia`) ao Bling: foto é só na Shoppub.
- NCM diferente só quando o usuário disser explicitamente (vale só para aquele cadastro).
- Variações (mesma peça em tamanhos) e conjuntos com composição: pergunte antes; esta skill cobre produto simples.
- Não exponha nomes internos de ferramentas ao usuário; fale em "cadastro no Bling", "vínculo do fornecedor" etc.
