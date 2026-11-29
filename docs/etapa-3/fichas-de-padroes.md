# Fichas dos padrões de projeto (Template 16, Etapa 3)

> Rascunho a ser revisado pelo grupo: a escolha do padrão e a justificativa são decisões de projeto
> de cada responsável (política de IA da disciplina, seção 1.8).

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
