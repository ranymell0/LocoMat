# Registro de mudanças (Template 19)

> Toda alteração em história, regra de negócio, cenário ou decisão depois da Etapa 1 entra aqui, mesmo
> as rejeitadas ou adiadas. M02 e M03 vieram da revisão do incremento 1 com o cliente (a ata da sessão
> é a origem).

| ID | Data | Itens afetados (H, RN, C, ADR) | Origem | Mudança | Impacto estimado | Decisão e justificativa |
|---|---|---|---|---|---|---|
| M01 | 2026-11-27 | RN01, RN02, C03, H03, H04 | Catálogo da seção 8 do roteiro ("regra de negócio alterada"), escolhida pelo grupo; confirmação do professor pendente | O prazo de devolução deixa de ser único (7 dias) e passa a depender do **tipo do material** (por exemplo, esportivo e instrumento de bateria com prazos diferentes). | Baixo: módulo `emprestimos` e uma linha na raiz de composição (ver `analise-de-impacto.md`) | **Escolhida para a Etapa 4**, a confirmar pelo professor logo após a entrega da Etapa 3. Põe à prova o segredo do módulo `emprestimos` e o cenário C03. |
| M02 | 2026-11-29 | H03, H04, RN02 | Sessão de revisão de 29/11/2026: pedido do cliente (Lucas Ferreira, diretor de materiais) | Lista de empréstimos em atraso por responsável, com os dias de atraso, para a diretoria cobrar a devolução. | Baixo a médio: consulta nova no módulo `emprestimos` e uma tela em `web`; RN01 e RN02 não mudam. | Adiada para o incremento 2: a tela de empréstimos já mostra o atraso por item, então a lista por responsável não bloqueia o uso agora. |
| M03 | 2026-11-29 | H05, RN04, C02 | Sessão de revisão de 29/11/2026: pedido do cliente (Lucas Ferreira, diretor de materiais) | Limitar a 3 reservas ativas por responsável ao mesmo tempo, para que uma pessoa não bloqueie o material. | Médio: regra nova em `reservas/regras.py`, consulta nova na porta `RepositorioReservas` (fake e SQL) e testes novos. | Adiada para o incremento 2: o cliente pediu o limite de 3, mas quer ver a regra funcionando com o prazo por tipo antes de fechar o valor. |


Origem: quem pediu e em que contexto. Decisão: aceita, adiada ou rejeitada; a mudança escolhida para a
Etapa 4 é marcada como tal.

Por que M01 serve: altera comportamento (não só a aparência), cabe em poucos dias de trabalho, é testável
e se liga à RN01 e ao cenário de modificabilidade C03.
