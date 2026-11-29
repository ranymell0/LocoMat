# Fichas dos padrões de projeto (Template 16, Etapa 3)

## Ficha 1: State (responsável: Rany)

| Campo | Conteúdo |
|---|---|
| Padrão e categoria | Comportamental: **State** |
| Responsável | Rany Souza |
| Problema neste sistema | O ciclo do material (RN03: disponível, reservado, emprestado, em manutenção) e a regra RN05 (material em manutenção só volta a disponível quando o reparo termina) decidem quais operações valem em cada estado. Empréstimo, devolução, dano e reparo são operações de módulos diferentes (`emprestimos`, `manutencao`) que precisam da mesma regra. |
| Por que este padrão | Cada estado vira um objeto que sabe quais eventos aceita e para onde leva. Novo estado ou nova transição é uma classe ou um método a mais em `locomat/materiais/ciclo.py`, sem alterar quem chama. A regra fica escondida no módulo `materiais`, que é o segredo dele. |
| Alternativa sem o padrão | Uma tabela `dict[estado, set[estado]]` com `if` espalhados nos serviços (era o código do esqueleto da Etapa 2). Cada módulo que muda o estado repetiria a consulta à tabela e escolheria a mensagem de erro; a regra RN05 acabaria duplicada. |
| Custo do padrão | Quatro classes pequenas e um método por evento em cada estado (indireção); quem lê precisa conhecer o padrão. Eventos novos exigem tocar a classe base. |
| Como será testado | `tests/test_estados.py`: matriz estado x evento completa (9 transições permitidas conferidas e as 11 demais recusadas); `tests/test_material_ciclo.py`: serviço com fakes (movimento no histórico, recusa sem movimento); `tests/test_ciclo_integracao.py`: persistência e atomicidade com SQLite em memória. |

### Participantes

| Papel no padrão | Classe ou módulo do sistema | Observação |
|---|---|---|
| Estado (interface) | `EstadoDoMaterial` | recusa todo evento por padrão (`TransicaoInvalida`) |
| Estados concretos | `_Disponivel`, `_Reservado`, `_Emprestado`, `_EmManutencao` | instâncias únicas, sem estado interno |
| Contexto | `Material` (campo `estado`) e `MaterialService._aplicar` | o serviço traduz o enum do banco em objeto com `estado_de(...)` |
| Fábrica do estado | `estado_de(EstadoMaterial)` | único ponto que liga o valor persistido ao objeto |

Situação na Etapa 3: implementado como previsto. Desvio: a reserva (`reservar`) existe no ciclo, mas o
módulo `reservas` não muda o estado do material nesta etapa (a reserva é por período; marcar o material
como `reservado` agora bloquearia empréstimos em dias livres). Fica para o incremento 2.

## Ficha 2: Strategy (responsável: Marco)

| Campo | Conteúdo |
|---|---|
| Padrão e categoria | Comportamental: **Strategy** |
| Responsável | Marco Antonio |
| Problema neste sistema | O prazo de devolução (RN01) e o cálculo do atraso (RN02) são regras que o cliente disse que podem mudar, e a mudança M01 escolhida para a Etapa 4 muda o prazo conforme o tipo do material. O cenário C03 (modificabilidade) exige que a troca da regra fique restrita a um módulo. |
| Por que este padrão | A política de prazo e atraso fica atrás de uma interface (`PoliticaDePrazo`). O `EmprestimoService` só conhece a interface; a política concreta é escolhida na raiz de composição (`locomat/__init__.py`). Trocar a regra é escrever outra classe com a mesma interface e trocar uma linha. |
| Alternativa sem o padrão | `if material.tipo == ...: dias = ...` dentro do serviço de empréstimo. Cada variante da regra (as já citadas) acrescentaria ramos ao serviço, que passaria a ser alterado e retestado a cada mudança de prazo, e o teste do serviço dependeria dos valores da regra. |
| Custo do padrão | Uma interface e uma classe a mais para uma regra que hoje é uma soma de 7 dias; o leitor precisa seguir a injeção até a raiz de composição. |
| Como será testado | `tests/test_politicas_prazo.py` (unidade: prazo de 7 dias para os dois tipos, virada de mês e de ano, limite de 1 dia, atraso na véspera, no dia e no dia seguinte do prazo); `tests/test_emprestimos.py` (o serviço usa a política injetada, com um dublê que devolve outro prazo); integração e sistema em `tests/test_emprestimos_integracao.py` e `tests/test_web_emprestimos.py`. |

### Participantes

| Papel no padrão | Classe ou módulo do sistema | Observação |
|---|---|---|
| Estratégia (interface) | `PoliticaDePrazo` (`Protocol`) | `prazo_devolucao(retirada, material)` e `dias_de_atraso(prazo, hoje)`; recebe o material para permitir política por tipo |
| Estratégia concreta | `PrazoPadrao` | 7 dias (constante `PRAZO_PADRAO_EM_DIAS`); atraso em dias corridos depois do prazo |
| Contexto | `EmprestimoService` | grava o prazo na retirada e consulta o atraso pela política |
| Seleção da estratégia | `locomat/__init__.py` | raiz de composição |

Situação na Etapa 3: implementada a interface `PoliticaDePrazo` e a política `PrazoPadrao` (7 dias para
todos os tipos). Desvio em relação à Etapa 2: o documento previa prazos por tipo (7 dias no esportivo e
1 dia na bateria); a política por tipo é a mudança M01, prevista para a Etapa 4. Os valores de RN01
(7 dias) e de RN02 (dias corridos, sem multa) são os assumidos para o incremento 1 e devem ser
conferidos com o cliente.
