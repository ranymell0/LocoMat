# Quadro de tarefas (Kanban) do LocoMat

Quadro de uso do grupo, no estado ao fim da Etapa 3. A imagem
[imagens/quadro-de-tarefas.png](imagens/quadro-de-tarefas.png) é a mesma do documento da etapa (seção 8.4).
Para usar: mover o cartão de coluna ao mudar de situação e registrar autor, revisor e número do PR ao concluir.

Regras do quadro: um cartão por história ou entrega; cada cartão tem um responsável; só vai para
**Concluído** com PR mesclado, revisão aprovada por outro integrante e pipeline verde.

## A fazer (Etapa 4 e incremento 2)

| Cartão | Responsável (autor) | Revisor | Estimativa | Quando |
|---|---|---|---|---|
| M01: prazo de devolução por tipo de material (`PrazoPorTipo`) | Marco | Weder | 3 h | Etapa 4, branch `mudanca/m01` |
| Medir o impacto da M01 e comparar com a previsão | Rany | Marco | 1 h | Etapa 4 (`git diff --stat` e horas reais) |
| M02: lista de empréstimos em atraso por responsável | Marco | Rany | 4 h | Incremento 2 |
| M03: limite de 3 reservas ativas por pessoa | Weder | Marco | 4 h | Incremento 2 |
| Reserva alterar o estado do material | Rany | Weder | 5 h | Incremento 2 |
| Módulo `acesso`: responsáveis autorizados | Weder | Rany | 6 h | Incremento 2 |
| Testes que faltam: `materiais/servico` e rotas | Rany | Weder | 2 h | Incremento 2 |

Critérios da distribuição: o autor de cada cartão nunca é o revisor; cada um revisa pelo menos dois cartões e
Weder, que revisou poucos PRs na Etapa 3, revisa três; o dono do padrão pega o que mexe nele (Rany: State e
estado da reserva; Marco: prazo e atraso; Weder: reservas e acesso).

| Integrante | Cartões como autor | Horas como autor | Cartões como revisor |
|---|---|---|---|
| Rany | 3 (medição, reserva e estado, testes) | 8 h | 2 (M02, acesso) |
| Marco | 2 (M01, M02) | 7 h | 2 (medição, M03) |
| Weder | 2 (M03, acesso) | 10 h | 3 (M01, reserva e estado, testes) |
## Em andamento

| Cartão | Responsável | Observação |
|---|---|---|
| Gravação do vídeo de demonstração (até 5 min) | Todos | Roteiro em `docs/etapa-3/roteiro-video.md` |

## Em revisão

| Cartão | Responsável | Observação |
|---|---|---|
| Roteiro do vídeo de demonstração | Todos | Revisão cruzada do grupo |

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
