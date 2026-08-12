# Evolução de vendas por família de produtos — 2025 vs 2026

Status: **em aberto** — Eduardo vai checar os números direto no sistema (ERP) para confirmar
a hipótese de reclassificação de operação antes de fechar a conclusão.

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
mudando o texto de operação ao longo do tempo**, não uma diferença entre empresas. Candidato a
virar uma nova ressalva na skill, uma vez confirmado.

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

## Próximos passos

1. **Eduardo vai confirmar no sistema (ERP)** se `"VENDA PRODUTO"` é de fato uma reclassificação da
   mesma operação de venda da matriz (e não uma operação genuinamente nova/diferente) — item ainda
   em aberto.
2. Regenerar a tabela completa por `familia` (jan-jul 2025 vs jan-jul 2026) com os parâmetros
   corrigidos, uma vez validada a causa raiz do item 1.
