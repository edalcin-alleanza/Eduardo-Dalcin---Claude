# Histórico de Conversas

## 2026-08-14

- Curva de tendência mensal para as 6 famílias com maior variação de faturamento (jan-jul 25→26),
  a partir da análise de família já fechada em 08-12. Testada regressão linear direta sobre os 19
  meses brutos e descartada: distorcida pela sazonalidade do sorvete (janela abre em alta
  temporada, fecha em baixa), invertendo o sinal de POTE 2 LITROS e exagerando a queda de POTE -
  VARIATTA. Usada soma móvel de 12 meses (L12M) em vez disso — imune à fase do calendário.
  Achados: PICOLE SUBLIMEL FESTA MULTIPACK-CREME MEL +297,6%, MULTIPACK MILKATTO +59,6%, POTE 2
  LITROS +9,7%, POTE 1,5 CREME MEL +7,0%, POTE - VARIATTA -7,6%, COPETTO 400 ML -59,0% (praticamente
  zerou). Artifact: `https://claude.ai/code/artifact/c29d9168-8129-4753-9f40-d6ebe9ce4a7d`. Detalhes
  em `clientes/perfetto/analises/evolucao-familias-produtos-2025-2026.md`.

## 2026-08-12

- Retomada da análise de família de produtos. Pedido de faturamento 2025 por família usando
  `simp_familia` (conforme a skill orientava) resultou em categorias grosseiras demais (parecidas
  com "linha"). Eduardo identificou o problema.
- Apuração: `simp_familia` é uma "família agrupada" (61 valores em 2025, funde várias famílias reais
  sob o mesmo rótulo), não família. O campo correto é `familia`, filtrado pelos critérios de venda
  da skill (91 valores limpos em 2025, ~28 mil sem filtro). Total geral não muda (R$ 221,4mi),
  só a granularidade.
- Skill `perfetto-parametros-de-venda` corrigida: "família" (sozinho) = `familia` filtrada;
  `simp_familia` reservado para quando o pedido for por "família agrupada", termo definido pelo
  Eduardo para uso futuro. Detalhes em
  `clientes/perfetto/analises/evolucao-familias-produtos-2025-2026.md`.
- Eduardo confirmou que "VENDA PRODUTO" é venda (fecha o item pendente de 08-11) — o filtro
  canônico da skill já capturava isso corretamente.
- Relatório final por família (jan-jul 2025 vs 2026), excluindo 5 itens fora de escopo a pedido do
  Eduardo (Mousse La Mus, Bolinho Ana Maria ×2, Leite de Coco, Coco Ralado Médio, Polidextrose):
  faturamento R$ 115,9mi → R$ 118,5mi (+2,3%).
- Adicionada coluna `marca` ao levantamento e publicado artifact com ranking gráfico + tabela
  filtrável (Perfetto vs Creme Mel): `https://claude.ai/code/artifact/67b61c2a-4e17-4162-bad7-e317cf9b669f`.
  Achado: Creme Mel cresce +9,9% (R$ 25,0mi → R$ 27,5mi) enquanto Perfetto fica estável (-0,1%,
  R$ 88,3mi → R$ 88,2mi) — o crescimento do grupo vem quase todo de Creme Mel.
- Segue em aberto: confirmação no ERP da reclassificação de operação "VENDA" → "VENDA PRODUTO" na
  matriz em 2026 (ver entrada de 2026-08-11).

## 2026-08-11

- Instalação da skill `perfetto-parametros-de-venda` (`~/.claude/skills/perfetto-parametros-de-venda/SKILL.md`),
  que documenta os parâmetros a declarar em qualquer análise de venda sobre a `tabela_gerente`
  (empresa, operação, tipo de cliente, situação da nota, valor, período).
- Teste da skill retomando a análise "Evolução de famílias de produtos 2025-2026"
  (sessão `session_01FrMRMXqaHbVfB5R3qhV4bp`, 2026-08-06). A skill identificou que o critério de
  operação usado antes (texto exato "VENDA") excluía uma reclassificação de operação na matriz em
  2026 (`"VENDA PRODUTO"`, R$ 10,1mi), invertendo a conclusão de queda (-8,9%) para alta (+3,4%)
  no faturamento jan-jul 25→26. Detalhes em `clientes/perfetto/analises/evolucao-familias-produtos-2025-2026.md`.
  **Em aberto:** Eduardo vai confirmar a causa raiz no sistema (ERP) antes de fechar a análise.

## 2026-08-06

- Confirmação da conexão com o GitHub (usuário autenticado: `edalcin-alleanza`, repositório `edalcin-alleanza/eduardo-dalcin---claude`).
- Criação da pasta `projetos/` para organizar os projetos.
- Criação deste arquivo de histórico, que será atualizado a cada conversa.
