# Quadro de tarefas (Kanban) do LocoMat

Quadro de uso do grupo. Regras: um cartão por história ou entrega; cada cartão tem um responsável;
só vai para **Concluído** com PR mesclado, revisão aprovada por outro integrante e pipeline verde.

## A fazer (após a release)

| Cartão | Responsável | Observação |
|---|---|---|
| Vídeo final (pitch ≤ 5 min) | Todos | Template 25 |
| Sessão de aceitação + termo | Todos | Templates 6 e 23 |
| Relatório final SBC | Todos | 6–8 páginas |
| Avaliação individual | Cada um | Relatório + vídeo |

## Concluído (Etapa 4 / incremento 2)

| Cartão | Responsável (autor) | Revisor | Branch |
|---|---|---|---|
| M01: prazo por tipo (`PrazoPorTipo`) | Marco | Weder | `mudanca/m01` |
| Medir impacto da M01 | Rany | Marco | `etapa-4/impacto-m01` |
| Reserva alterar o estado do material | Rany | Weder | `incremento-2/reserva-estado` |
| M03: limite de 3 reservas ativas | Weder | Marco | `incremento-2/m03-limite-reservas` |
| M02: atrasos por responsável | Marco | Rany | `incremento-2/m02-atrasos` |
| Módulo `acesso` (RN06) | Weder | Rany | `incremento-2/acesso` |
| Testes faltantes (materiais/web) | Rany | Weder | `incremento-2/testes` |
| Fechamento: LEIAME, métricas, README, v1.0 | Weder | Marco | `etapa-4/fechamento` |

## Concluído (Etapa 3)

| Cartão | Responsável (autor) | PR | Revisor (aprovou) |
|---|---|---|---|
| CI com cobertura e linter; guia git da Etapa 3 | Weder | #7 | Rany |
| State do ciclo do material (RN03, RN05) | Rany | #8 | Marco |
| H07 e H08: dano e reparo (manutenção) | Marco | #9 | Rany |
| H03 e H04: empréstimo e devolução (Strategy); M01 registrada | Rany | #10 | Marco |
| H05 e H06: reservas sem sobreposição (Repository) | Marco | #11 | Rany |
| Plano de testes, TDD e README do incremento 1 | Rany | #12 | Marco |
| Tag `incremento-1` e documento da Etapa 3 | Todos | | |
