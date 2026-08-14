# Evolução de vendas por família de produtos — 2025 vs 2026

Status: **fechada** — reclassificação "VENDA" → "VENDA PRODUTO" confirmada por Eduardo em
2026-08-12. Números por família e por marca consolidados abaixo.

## Contexto

Retomada, em 2026-08-11, da análise feita na sessão "Evolução de famílias de produtos 2025-2026"
(2026-08-06, `session_01FrMRMXqaHbVfB5R3qhV4bp`, branch `claude/nekt-family-evolution-analysis-u53f6q`
— branch não existe mais no remoto, só sobrou o artifact publicado). O objetivo desta retomada foi
testar a skill `perfetto-parametros-de-venda`, recém-instalada, contra essa análise anterior.

Artifact original: "Evolução de Vendas por Família — Jan–Jul 2026 vs 2025"
(`https://claude.ai/code/artifact/59d0008e-6e85-4b18-993c-9cfd79508f44`).

## Metodologia da análise anterior (2026-08-06)

- Fonte: joins manuais (`vw_nota_fiscal_item` ⋈ `nota_fiscal` ⋈ `operacao` ⋈ `vw_cliente`) — não a
  `tabela_gerente`.
- Operação: `TIPO_OPERACAO='V'`, descrição **exatamente** "VENDA" (excluindo "venda-pedido", "venda
  produtos", devolução, troca, bonificação, compra, transferência), `ST_MOV_ESTOQUE='S'`,
  `ST_ATIVO='S'`, notas não canceladas.
- Cliente: só tipo "normal" (exclui filial/distribuidor).
- Família: `desc_produto_familia` (não é a `simp_familia` da `tabela_gerente`).
- Valor: `total_item`. Unidades: `qtde`.
- Validada contra referência Variatta (diferença <0,2%).
- Conclusão: **queda de faturamento de R$ 118,5mi (2025) para R$ 108,0mi (2026), -8,9%**,
  unidades de 7,05mi para 6,11mi.

## O que a skill pegou

Rodando o mesmo recorte (jan–jul, grupo completo, cliente tipo normal) na `tabela_gerente` com o
critério canônico da skill —

```sql
tipo_movto = 'S'
AND tipo_operacao IN ('V','B')
AND NOT UPPER(operacao) LIKE '%ATIVO IMOBILIZADO%'
AND NOT UPPER(operacao) LIKE '%EMBALAGEN%'
```

— o resultado **inverte a direção da tendência**: alta de +3,4% no faturamento, não queda.

| Método | Faturamento jan-jul 25→26 | Direção |
|---|---|---|
| Análise anterior (texto exato "VENDA") | R$ 118,5mi → R$ 108,0mi | queda -8,9% |
| Skill (`tipo_operacao IN ('V','B')`) | R$ 117,2mi → R$ 121,2mi | alta +3,4% |

### Causa raiz identificada

Bonificação e a escolha `valor_liq` vs `total_item` **não** explicam a diferença (ambas dão alta
em qualquer uma das duas colunas). O que explica é o campo `operacao` (texto): em 2026 a
**matriz** (`PERFETTO PATROCINIO MATRIZ (1)`) passou a lançar parte das vendas sob uma nova
descrição, `"VENDA PRODUTO"` (33.841 itens, R$ 10,1mi), que **não existe em 2025** — o que antes
saía inteiramente como `"VENDA "` agora se divide entre `"VENDA "` e `"VENDA PRODUTO"`.

Como a análise anterior comparava o texto exato "VENDA", essa fatia de R$ 10,1mi ficou de fora do
ano 2026, criando uma queda artificial. Somando as duas descrições na matriz:

| | 2025 | 2026 |
|---|---|---|
| VENDA (matriz) | R$ 16,50mi | R$ 7,59mi |
| VENDA PRODUTO (matriz) | — | R$ 10,13mi |
| **Total matriz** | **R$ 16,50mi** | **R$ 17,72mi** (+7,4%) |

Isso é uma variação do alerta que a skill já documenta sobre `flg_venda_sistema` (cada empresa do
Eficaz usa `operacao_id`/texto próprios para a mesma operação) — mas aqui é a **mesma empresa
mudando o texto de operação ao longo do tempo**, não uma diferença entre empresas.

**Confirmado por Eduardo em 2026-08-12:** "VENDA PRODUTO" também é venda. O filtro canônico da
skill (`tipo_operacao IN ('V','B')`, sem exigir texto exato) já capturava isso corretamente desde
o início — os números da seção seguinte não precisaram de ajuste.

## Números corrigidos (jan–jul, grupo completo, parâmetros da skill)

| | 2025 | 2026 | Var. |
|---|---|---|---|
| Unidades | 6.980.303 | 6.762.591 | -3,1% |
| Faturamento | R$ 117.164.465,94 | R$ 121.195.272,74 | **+3,4%** |

> Empresa: grupo (13) · Operação: saída, `tipo_operacao IN ('V','B')`, excl. ativo
> imobilizado/embalagens · Cliente: tipo normal · Família: `simp_familia`, excl. não usar /
> embalagem / imobilizado / matéria-prima / serviços · Período: jan–jul 2025 vs jan–jul 2026 por
> `dt_emissao` · Valor: `valor_liq` · Extração: 11/08/2026

## Família de produto: `simp_familia` vs `familia` (corrigido 12/08/2026)

Ao pedir o faturamento de 2025 por família, a skill (na sua versão original) indicava
`simp_familia`. O resultado tinha só 50-61 famílias, com nomes que pareciam categorias de linha
("LPC VARIATTA", "IMPULSO COPO") — Eduardo desconfiou que era o campo `linha` no lugar de família.

Apuração:

- `linha` tem só **4 valores** no total — é linha de produto, categoria bem mais alta.
- `simp_familia` (61 valores em 2025) é uma **categoria mais grosseira que família real** — funde
  várias famílias sob o mesmo rótulo. Ex.: `simp_familia = 'LPC VARIATTA'` junta as famílias
  POTE - VARIATTA, POTE 1,8 NOS DOIS - CREME MEL, POTE 1,8L CARREFOUR, DOUBLE 1,8 SAMS, POTE 1,8 -
  MAXI GOURMET e POTE 1,8L LOPES.
- `familia`, que a skill original mandava evitar por ter "41 mil valores distintos", só é ruidosa
  **sem filtro** (confirmado: 27.998 valores distintos na tabela toda, sem filtro nenhum — lixo de
  operações não-venda acumulado desde 2011). Filtrada pelos critérios de venda desta skill
  (operação, cliente, situação da nota), cai para **91 valores limpos** em 2025, e reproduz os
  nomes históricos de família (POTE - VARIATTA, POTE 2 LITROS, MULTIPACK FAZENDO FESTA...) —
  praticamente idêntica à granularidade usada no artifact original (`desc_produto_familia`, 91-92
  valores).
- O total geral não muda (R$ 221.408.304,86 em 2025, bate com a calibragem) — só a granularidade
  da quebra por família.

**Correção aplicada na skill:** "família" sozinho = `familia` filtrada pelos critérios de venda.
`simp_familia` passa a ser chamado de **"família agrupada"** — só deve ser usado quando pedido
explicitamente por esse nome.

## Relatório final por família — jan-jul 2025 vs jan-jul 2026

Regenerado com os parâmetros corrigidos (`familia`, `tipo_operacao IN ('V','B')` incluindo "VENDA
PRODUTO"), excluindo a pedido de Eduardo 5 famílias fora do escopo de mix de produto (Mousse La
Mus, Bolinho Ana Maria — 2 registros —, Leite de Coco, Coco Ralado Médio, Polidextrose):

| | 2025 | 2026 | Var. |
|---|---:|---:|---:|
| Unidades | 6.940.735 | 6.716.389 | -3,2% |
| Faturamento | R$ 115.854.899,60 | R$ 118.462.597,16 | **+2,3%** |
| Famílias no período | 77 | 88 | 15 novas, 4 descontinuadas |

## Quebra por marca — Perfetto vs Creme Mel

Adicionada coluna `marca` ao levantamento (96 combinações família × marca; só duas famílias
aparecem em mais de uma marca — MULTIPACK FAZENDO FESTA em Perfetto/Public/Enxuto, POTE - VARIATTA
em Perfetto/Enxuto — nenhuma mistura Perfetto com Creme Mel).

| Marca | 2025 | 2026 | Var. |
|---|---:|---:|---:|
| Perfetto | R$ 88,26 mi | R$ 88,19 mi | -0,1% |
| Creme Mel | R$ 24,99 mi | R$ 27,48 mi | **+9,9%** |

**Achado:** o crescimento do grupo (+2,3%) vem quase todo de Creme Mel — a marca Perfetto ficou
estável enquanto Creme Mel acelerou. Vale investigar se é expansão de distribuição, mudança de mix
do cliente, ou pressão de preço/promoção diferente entre as duas marcas.

Artifact publicado (tabela completa filtrável por marca + ranking gráfico top 20 famílias
Perfetto/Creme Mel): `https://claude.ai/code/artifact/67b61c2a-4e17-4162-bad7-e317cf9b669f`.

> Empresa: grupo (13) · Operação: saída, `tipo_operacao IN ('V','B')` (inclui "VENDA PRODUTO"),
> excl. ativo imobilizado/embalagens · Cliente: tipo normal · Família: `familia` filtrada, excl.
> Mousse La Mus / Bolinho Ana Maria (2 registros) / Leite de Coco / Coco Ralado Médio / Polidextrose
> · Marca: `marca` · Período: jan–jul 2025 vs jan–jul 2026 por `dt_emissao` · Valor: `valor_liq` ·
> Extração: 12/08/2026

## Curva de tendência — 6 famílias de maior variação

A pedido de Eduardo, traçada uma curva de tendência mensal para as 6 famílias com maior variação
absoluta de faturamento (jan-jul 2025 → jan-jul 2026): POTE - VARIATTA, POTE 2 LITROS, PICOLE
SUBLIMEL FESTA MULTIPACK - CREME MEL, POTE 1,5 CREME MEL, MULTIPACK MILKATTO, COPETTO 400 ML.

**Escolha de método:** sorvete é sazonal (alta jan-mar, baixa no meio do ano — já registrado na
skill). Uma regressão linear direta sobre os 19 meses brutos (jan/2025-jul/2026) é distorcida pela
fase do calendário: a janela abre em alta temporada e fecha em baixa, o que gera inclinação negativa
artificial. Comparado contra a regressão direta, isso invertia o sinal de POTE 2 LITROS (regressão
direta: -10,8%; L12M: **+9,7%**) e exagerava a queda de POTE - VARIATTA (regressão direta: -26,7%;
L12M: **-7,6%**). Optamos por **soma móvel dos últimos 12 meses (L12M)** em cada mês — cada ponto
soma exatamente um ano, então a curva não é afetada por qual mês abre ou fecha a janela.

| Família | L12M jan/2025 | L12M jul/2026 | Variação |
|---|---:|---:|---:|
| PICOLE SUBLIMEL FESTA MULTIPACK - CREME MEL | R$ 1,22 mi | R$ 4,84 mi | **+297,6%** |
| MULTIPACK MILKATTO | R$ 4,02 mi | R$ 6,42 mi | **+59,6%** |
| POTE 2 LITROS | R$ 24,55 mi | R$ 26,93 mi | +9,7% |
| POTE 1,5 CREME MEL | R$ 16,57 mi | R$ 17,72 mi | +7,0% |
| POTE - VARIATTA | R$ 64,81 mi | R$ 59,89 mi | -7,6% |
| COPETTO 400 ML | R$ 1,40 mi | R$ 0,57 mi | **-59,0%** |

Artifact publicado (curva de tendência + faturamento mensal de referência + tabela completa):
`https://claude.ai/code/artifact/c29d9168-8129-4753-9f40-d6ebe9ce4a7d`.

> Empresa: grupo (13) · Operação: saída, `tipo_operacao IN ('V','B')` · Cliente: tipo normal ·
> Família: `familia` filtrada · Métrica de tendência: soma móvel dos 12 meses anteriores a cada mês
> (`valor_liq`) · Janela de dados: fev/2024 a jul/2026 (para calcular L12M desde jan/2025) ·
> Extração: 12/08/2026

## Próximos passos

Nenhum item em aberto nesta análise no momento. Possível linha futura: investigar a causa do
crescimento de Creme Mel vs estagnação de Perfetto (seção acima).
