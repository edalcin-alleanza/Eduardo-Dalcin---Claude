# Histórico de Conversas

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
