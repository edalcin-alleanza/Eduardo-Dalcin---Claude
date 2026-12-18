# Histórico de Conversas

## 2026-08-06

- Confirmação da conexão com o GitHub (usuário autenticado: `edalcin-alleanza`, repositório `edalcin-alleanza/eduardo-dalcin---claude`).
- Criação da pasta `projetos/` para organizar os projetos.
- Criação deste arquivo de histórico, que será atualizado a cada conversa.

## 2026-12-18

- Criação da skill `bling-cadastro-produto` (`.claude/skills/bling-cadastro-produto/`): cadastro de peça nova no Bling com nome sugerido pela foto, preço sugerido pela curva preço × custo praticada (`sugerir_preco.py`), NCM 7113.20.00 por padrão, dimensões 7 × 17 × 21 cm, código sequencial e vínculo do fornecedor com o custo. Ajuste: foto não é cadastrada no Bling (só na Shoppub, por outra skill).
- Primeiro uso da skill: cadastro no Bling de 3 peças da linha Medalha Cravejada (fornecedor Zador), SKUs 16306307507 (colar, R$ 199,90), 16306307508 (bracelete, R$ 169,90) e 16306307509 (brinco, R$ 189,90). Códigos das peças no fornecedor ficaram pendentes.
- Fotos still (00) feitas a partir da foto em grupo (colar refeito com a corrente reta, estilo expositor) e fotos usando (01) salvas em `fotos/`.
- Entrada de estoque de 1 unidade de cada peça (507, 508, 509) no depósito "Estoque geral Joy", a custo zero (peças ganhas).
- Só o colar (507) chegou à Shoppub pela integração; bracelete (508) e brinco (509), criados em paralelo no Bling, não chegaram. Foram criados direto na Shoppub com o mesmo SKU (IDs 43200 e 43201). Skill do Bling ajustada: criar um produto por vez e conferir a chegada na Shoppub.
- Lançamento na Shoppub das 3 peças: preços (de/por/atacado = Bling), SEO title/meta description, categorias (tipo + LANÇAMENTOS) e fotos 00/01 gravados. Fotos do colar subiram com nome fora do padrão (`filejpegname…`); o formato certo do envio é `data:image/-<slug>-<nn>.jpg;base64,…` (gera `file-<slug>-<nn>.jpg`). Palavras-chave e descrições (`projetos/lancamentos/`) aguardando aprovação.
