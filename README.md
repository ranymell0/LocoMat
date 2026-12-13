# LocoMat

Controle de empréstimo, reserva e manutenção de materiais da Atlética Loucomotiva (UFOP/ICEA).
Projeto da disciplina CSI410, Engenharia de Software II, 2026/2. Grupo: Rany Souza, Marco Antonio e Weder Souza.

Documentação do projeto (plano e documento de arquitetura): [LocoMat-Docs](https://github.com/ranymell0/LocoMat-Docs)

**Release v1.0** (Etapa 4): incremento 1 + mudança M01 (prazo por tipo) + incremento 2
(atrasos por responsável, limite de reservas, estado na reserva, módulo acesso).
Instruções para avaliadores: [LEIAME.md](LEIAME.md).

## Como executar

Um comando: `docker compose up --build` — ou `.\rodar.ps1` / `./rodar.sh`.

Requisitos sem Docker: Python 3.12.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
flask --app locomat run          # abre em http://127.0.0.1:5000
```

## Como testar

```bash
pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
```

## Estrutura

| Pasta | Segredo |
|---|---|
| `locomat/web` | framework web e telas |
| `locomat/materiais` | ciclo do material (State) |
| `locomat/historico` | movimentos |
| `locomat/persistencia` | SQLite e tabelas |
| `locomat/emprestimos` | prazo e atraso (Strategy); M01 `PrazoPorTipo` |
| `locomat/reservas` | sobreposição e limite (Repository) |
| `locomat/manutencao` | dano e reparo |
| `locomat/acesso` | responsáveis autorizados (RN06) |

`locomat/__init__.py` é a raiz de composição.

## Tags

- `etapa-2` — esqueleto
- `incremento-1` — Etapa 3
- `v1.0` — release da Etapa 4
