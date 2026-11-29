# Análise de impacto da mudança, previsão (Template 22, Etapa 3)

> Registrada **antes de qualquer código da mudança**. Só a coluna "Previsto" é preenchida agora; as
> demais colunas são da Etapa 4. Rascunho a ser revisado pelo grupo (política de IA: análise de impacto
> é decisão do grupo).

| Campo | Conteúdo |
|---|---|
| Pedido de mudança | **M01** ([registro de mudanças](registro-de-mudancas.md)): o prazo de devolução do empréstimo passa a depender do tipo do material, em vez de ser 7 dias para todos. |
| Origem | Catálogo (seção 8), escolhida pelo grupo: "regra de negócio alterada" |
| Tipo de manutenção | Adição ou modificação de funcionalidade |
| Cenário de modificabilidade relacionado | C03: a mudança da regra de prazo e atraso fica restrita a um módulo, sem alterar os demais, dentro da medida definida no documento de arquitetura (no máximo 1 módulo e 1 arquivo de código de produção alterados, em até 2 horas) |
| Segredo que deveria conter a mudança | Módulo `emprestimos`: esconde como o prazo padrão de devolução e o atraso são calculados (RN01, RN02), por trás da Strategy `PoliticaDePrazo` |

## Previsão

| Elemento | Previsto | Realizado | Explicação da diferença |
|---|---|---|---|
| Módulos afetados | 1: `emprestimos`. Mais a raiz de composição (`locomat/__init__.py`), que escolhe a política. `materiais`, `reservas`, `manutencao`, `historico`, `persistencia` e `web` não mudam. | (Etapa 4) | |
| Arquivos alterados | 3 a 4: `locomat/emprestimos/politicas.py` (nova política `PrazoPorTipo`), `locomat/emprestimos/__init__.py` (exportar), `locomat/__init__.py` (trocar `PrazoPadrao()` por `PrazoPorTipo(...)`), `tests/test_politicas_prazo.py` (casos novos) | (Etapa 4) | |
| Linhas alteradas (aproximado) | 40 (cerca de 20 de código e 20 de teste) | (Etapa 4) | |
| Testes existentes que quebram | 0: `PrazoPadrao` continua existindo e o serviço de empréstimo só conhece a interface `PoliticaDePrazo`. | (Etapa 4) | |
| Testes novos | 6: prazo por tipo (um representante por tipo), tipo sem prazo configurado usa o padrão, limites do atraso com o novo prazo, empréstimo ponta a ponta com instrumento | (Etapa 4) | |
| Registros de decisão afetados | Nenhum existente muda. Um registro curto novo para a tabela de prazos por tipo. | (Etapa 4) | |
| Esforço (horas) | 3 (acima das 2 horas do cenário C03) | (Etapa 4) | |

## Premissas da previsão

- O contrato `PoliticaDePrazo.prazo_devolucao(retirada, material)` já recebe o material (não só a data),
  então uma política por tipo não exige mudar a assinatura nem o `EmprestimoService`.
- O prazo de cada empréstimo é gravado no momento da retirada; empréstimos em aberto mantêm o prazo antigo.
- A tela já mostra o prazo gravado e o atraso calculado pela política; não muda.

## Como o impacto será medido (Etapa 4)

Pull requests da mudança em branches `mudanca/...`; `git diff --stat incremento-1..mudanca/m01` para
arquivos e linhas; `python -m unittest discover -s tests` para testes quebrados; horas reais do quadro
de tarefas. Perguntas a responder: a mudança ficou contida? Por quê? O que faríamos diferente na Etapa 2?
