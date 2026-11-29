# Plano de testes de desenvolvimento (Template 20, Etapa 3)

> Rascunho a ser revisado pelo grupo: a escolha dos casos de teste é decisão de projeto do teste
> (política de IA da disciplina, seção 1.8). Os hashes dos commits de TDD são preenchidos com os
> comandos da seção "Ciclos de TDD".

Comandos (Python 3.12; instalar com `pip install -r requirements-dev.txt`):

```bash
python -m unittest discover -s tests -v          # todos os testes
ruff check .                                      # análise estática
coverage run -m unittest discover -s tests        # cobertura de comandos e de ramos (branch = true)
coverage report                                   # resumo no terminal
coverage html                                     # relatório navegável em htmlcov/index.html
```

O pipeline (`.github/workflows/ci.yml`) roda ruff, os testes com cobertura e publica `coverage.xml` e
`htmlcov/` como artefato `cobertura` em cada push na `main` e em cada pull request.

## Testes por nível da pirâmide

| Nível | O que é testado | Técnica e ferramenta | Dublês usados | Responsável |
|---|---|---|---|---|
| Unidade | Regras de negócio: ciclo do material (RN03, RN05), prazo e atraso (RN01, RN02), sobreposição de reservas (RN04), validações de dano, empréstimo e reserva | partições e valores-limite; `unittest` com `subTest` | relógio fixo (`relogio_fixo`) e calendário controlado, repositórios em memória (`tests/dubles.py`), transação nula, política de prazo substituta, `historico.registrar` trocado por função que falha | Rany (State, manutenção), Marco (Strategy, empréstimos), Weder (Repository, reservas) |
| Integração | Serviços reais + histórico + persistência SQLite em memória; atomicidade (falha na gravação desfaz o estado, C04 e C02); contrato do repositório de reservas contra fake e SQL | banco de teste `Banco(":memory:")`; teste de contrato | nenhum (recursos reais de teste) | os mesmos de cada módulo |
| Sistema | Fluxo principal de cada história pela interface, de ponta a ponta (tela, serviço, repositório, banco) | `create_app(":memory:").test_client()` | nenhum | os mesmos de cada módulo |
| Critérios de aceitação | Histórias H01 a H08 e H13 do incremento | Dado / Quando / Então nos nomes e comentários dos testes | conforme o nível | cada responsável |
| Arquitetura | Regras de dependência R1 a R5 | análise estática de imports em `tests/test_regras_dependencia.py` | nenhum | todos |

## Partições e valores-limite das principais regras

| Regra de negócio | Integrante | Commit do teste | Commit da implementação | Refatoração |
|---|---|---|---|---|
| RN03 e RN05, State do ciclo do material | Rany | `13c2afa` | `f451c2c` | `0212745` |
| RN01 e RN02, prazo e atraso (Strategy) | Marco | `dd491d4` | `7d196c6` | `0c29e3b` |
| RN04, sobreposição de reservas (Repository) | Weder | `c0ca2e4` | `c906e4e` | `bdbb698` |
| Empréstimo e devolução | responsável vazio, nulo ou só espaços; material disponível, emprestado, em manutenção, inexistente; devolução sem empréstimo | no dia do prazo ainda não é atrasado; no dia seguinte é | `tests/test_emprestimos.py`, `tests/test_emprestimos_integracao.py` |
| RN04, sobreposição de reservas | antes, encostando no início, dentro, cobrindo, encostando no fim, depois; outro material | véspera (livre), primeiro e último dia (ocupados), dia seguinte (livre); período de um dia; fim antes do início | `tests/test_reservas_regra.py`, `tests/test_reservas.py` |
| Dano (H07) | descrição vazia, nula, só espaços, válida; material disponível, emprestado, já em manutenção | descrição de 1, 200 (aceitas) e 201 caracteres (recusada) | `tests/test_manutencao.py` |
| Reparo (H08) | material em manutenção; material que não está em manutenção | só `em_manutencao` conclui o reparo | `tests/test_manutencao.py`, `tests/test_manutencao_integracao.py` |

## Ciclos de TDD (pelo menos um por integrante)

O commit do teste (vermelho) aparece antes do commit da implementação (verde) na branch. Para preencher
os hashes depois do merge:

```bash
git log --reverse --format="%h %an %s" --grep="vermelho\|verde\|refactor"
```
| Integrante | Commit do teste | Commit da implementação | Refatoração |
| RN03 e RN05, State do ciclo do material | Rany |  test(state) | feat(state) | refactor(state) |
| RN01 e RN02, prazo e atraso (Strategy) | Marco | test(strategy) | feat(strategy) | refactor(strategy) |
| RN04, sobreposição de reservas (Repository) | Weder |  test(repository) |  feat(repository) | refactor(reservas) |

Algum teste mudou o projeto? Como? (a preencher pelo grupo, um item por integrante; só vale o que de fato aconteceu)

- Rany (State): <o que o teste da matriz estado x evento revelou ou mudou no desenho>.
- Marco (Strategy): <o que o teste do atraso e do prazo revelou ou mudou na interface PoliticaDePrazo>.
- Weder (Repository): <o que o teste de contrato do repositório revelou ou mudou na porta>.

## Cobertura (relatório do pipeline, análise)

Última medição local (101 testes): 99% de comandos e ramos combinados no pacote `locomat`; todos os ramos
dos módulos novos (`materiais/ciclo`, `emprestimos`, `reservas`, `manutencao`, repositórios SQL) cobertos.

O que ficou de fora e por quê:

- `locomat/materiais/servico.py`, linhas 46 e 47 (`listar` e `cadastrar` com tipo ou conservação fora do enum):
  caminho do esqueleto da Etapa 2 sem teste; o formulário usa listas fechadas. Fica para o incremento 2.
- `locomat/web/rotas.py`, linhas 12 e 19 a 21 (rota `/` e filtro inválido na listagem): sem teste dedicado.
  Rota raiz e filtro inválido são triviais e não têm regra de negócio.

Cobertura mede o que foi executado, não o que foi verificado: a revisão dos testes verifica se cada
teste afirma o comportamento (e não só executa linhas).

## Conformidade com a arquitetura

`tests/test_regras_dependencia.py` (R1 a R5) passa com os módulos novos: nenhum domínio importa Flask,
SQLite, `web` ou `persistencia`; `web` e `persistencia` só usam a interface pública dos pacotes; as
dependências entre módulos seguem a tabela `PERMITIDAS` (`emprestimos`, `reservas` e `manutencao`
dependem só de `materiais` e `historico`). Desvios: nenhum. Decisão registrada na ficha do State:
a reserva por período não muda o estado do material nesta etapa.
