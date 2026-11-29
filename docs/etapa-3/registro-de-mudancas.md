# Registro de mudanças (Template 19)

> Rascunho a ser revisado pelo grupo. Toda alteração em história, regra de negócio, cenário ou decisão
> depois da Etapa 1 entra aqui, mesmo as rejeitadas ou adiadas. Completar com os pedidos feitos pelo
> cliente na revisão do incremento 1 (a ata da sessão é a origem).

| ID | Data | Itens afetados (H, RN, C, ADR) | Origem | Mudança | Impacto estimado | Decisão e justificativa |
|---|---|---|---|---|---|---|
| M01 | 2026-11-27 | RN01, RN02, C03, H03, H04 | Catálogo da seção 8 do roteiro ("regra de negócio alterada"), escolhida pelo grupo; confirmação do professor pendente | O prazo de devolução deixa de ser único (7 dias) e passa a depender do **tipo do material** (por exemplo, esportivo e instrumento de bateria com prazos diferentes). | Baixo: módulo `emprestimos` e uma linha na raiz de composição (ver `analise-de-impacto.md`) | **Escolhida para a Etapa 4**, a confirmar pelo professor logo após a entrega da Etapa 3. Põe à prova o segredo do módulo `emprestimos` e o cenário C03. |
| M02 | | | | | | |
| M03 | | | | | | |

Origem: quem pediu e em que contexto. Decisão: aceita, adiada ou rejeitada; a mudança escolhida para a
Etapa 4 é marcada como tal.

Por que M01 serve: altera comportamento (não só a aparência), cabe em poucos dias de trabalho, é testável
e se liga à RN01 e ao cenário de modificabilidade C03.
