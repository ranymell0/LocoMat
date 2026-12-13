# Análise de impacto da mudança (Template 22)

> Coluna "Previsto" registrada na Etapa 3, antes de qualquer código da mudança.
> Colunas "Realizado" e "Explicação" preenchidas na Etapa 4 (rascunho do grupo — validar).

| Campo | Conteúdo |
|---|---|
| Pedido de mudança | **M01** ([registro de mudanças](registro-de-mudancas.md)): o prazo de devolução do empréstimo passa a depender do tipo do material, em vez de ser 7 dias para todos. |
| Origem | Catálogo (seção 8), escolhida pelo grupo: "regra de negócio alterada" |
| Tipo de manutenção | Adição ou modificação de funcionalidade |
| Cenário de modificabilidade relacionado | C03: a mudança da regra de prazo e atraso fica restrita a um módulo, sem alterar os demais, dentro da medida definida no documento de arquitetura (no máximo 1 módulo e 1 arquivo de código de produção alterados, em até 2 horas) |
| Segredo que deveria conter a mudança | Módulo `emprestimos`: esconde como o prazo padrão de devolução e o atraso são calculados (RN01, RN02), por trás da Strategy `PoliticaDePrazo` |

## Previsão × realizado

| Elemento | Previsto | Realizado | Explicação da diferença |
|---|---|---|---|
| Módulos afetados | 1: `emprestimos`. Mais a raiz de composição (`locomat/__init__.py`), que escolhe a política. `materiais`, `reservas`, `manutencao`, `historico`, `persistencia` e `web` não mudam. | 1: `emprestimos` + raiz de composição. Demais módulos intactos na branch `mudanca/m01`. | Acertamos: a mudança ficou no módulo previsto. |
| Arquivos alterados | 3 a 4: `locomat/emprestimos/politicas.py`, `locomat/emprestimos/__init__.py`, `locomat/__init__.py`, `tests/test_politicas_prazo.py` | 5: os 4 previstos + `docs/etapa-4/adr-prazo-por-tipo.md` + teste ponta a ponta em `tests/test_emprestimos.py` | Um arquivo a mais de documentação (ADR) e um teste de serviço; ainda dentro do módulo e da raiz. |
| Linhas alteradas (aproximado) | 40 (cerca de 20 de código e 20 de teste) | ~90 (politica ~40, testes ~40, composição/export/ADR ~10) | Um pouco acima da previsão: tabela, validação e casos de atraso com prazo curto. |
| Testes existentes que quebram | 0 | 0 | Acertamos: `PrazoPadrao` permanece; o serviço só conhece `PoliticaDePrazo`. |
| Testes novos | 6 | 6 em `test_politicas_prazo` (PrazoPorTipo) + 1 ponta a ponta com instrumento | Um teste a mais no serviço; a previsão de 6 na política se confirmou. |
| Registros de decisão afetados | Nenhum existente muda. Um registro curto novo para a tabela de prazos por tipo. | ADR novo em `docs/etapa-4/adr-prazo-por-tipo.md` | Conforme previsto. |
| Esforço (horas) | 3 (acima das 2 horas do cenário C03) | ~3 | Alinhado à previsão; acima do orçamento de 2 h do C03. |

## Como o impacto foi medido

Pull request da mudança na branch `mudanca/m01`; comandos:

```bash
git diff --stat incremento-1..mudanca/m01
python -m unittest discover -s tests
```

## A mudança ficou contida? Por quê?

**(Rascunho do grupo — validar sem delegar a IA.)** Sim: só `emprestimos` (nova Strategy) e a linha de composição que escolhe a política. O segredo do módulo e a interface `PoliticaDePrazo` aguentaram a M01. O que faríamos diferente na Etapa 2: já deixar a tabela de prazos por tipo esboçada no ADR da Strategy, para o orçamento de 2 h do C03 ficar realista.
