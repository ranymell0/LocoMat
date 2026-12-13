# LEIAME — LocoMat v1.0

Controle de empréstimo, reserva e manutenção de materiais da Atlética Loucomotiva (UFOP/ICEA).
Projeto CSI410 — Engenharia de Software II, 2026/2.

Grupo: Rany Souza, Marco Antonio, Weder Souza.

## Acesso e instalação

| Item | Valor |
|---|---|
| Repositório | https://github.com/ranymell0/LocoMat |
| Release v1.0 | https://github.com/ranymell0/LocoMat/releases/tag/v1.0 |
| Documentação de arquitetura | https://github.com/ranymell0/LocoMat-Docs |

### Um único comando (recomendado)

Requisitos: Docker Desktop.

```bash
docker compose up --build
```

Abre em http://127.0.0.1:5000. O banco SQLite fica no volume `locomat-dados`.

### Alternativa sem Docker

Requisitos: Python 3.12.

```bash
python -m venv .venv
# Windows (PowerShell): .venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
flask --app locomat run
```

Ou, com o script da release: `./rodar.sh` (Linux/macOS) / `.\rodar.ps1` (Windows).

## Testes e pipeline

```bash
pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
```

Pipeline (GitHub Actions): build, ruff, testes com cobertura de comandos e ramos a cada push/PR.
URL: https://github.com/ranymell0/LocoMat/actions

## Histórias implementadas

| ID | Descrição |
|---|---|
| H01 / H02 | Cadastrar e listar materiais |
| H03 / H04 | Empréstimo e devolução com prazo e atraso |
| H05 / H06 | Reserva por período sem sobreposição e cancelamento |
| H07 / H08 | Registrar dano e concluir reparo |
| M01 | Prazo de devolução por tipo de material (`PrazoPorTipo`) |
| M02 | Lista de empréstimos em atraso por responsável |
| M03 | Limite de 3 reservas ativas por pessoa |
| RN06 | Responsáveis autorizados (módulo `acesso`) |

## Mudança M01

O prazo deixa de ser 7 dias para todos: **esportivo = 7 dias**, **instrumento de bateria = 1 dia**.
Implementada na branch `mudanca/m01`, medida contra a tag `incremento-1`.

## Percurso rápido (dados fictícios)

1. Em **Acesso**, confira que Ana, Beto e Caio estão autorizados (ou cadastre um nome).
2. Em **Materiais**, cadastre `BOLA-001` (esportivo) e `SURDO-01` (instrumento de bateria).
3. Em **Empréstimos**, empreste a bola para Ana — prazo de 7 dias — e o surdo para Beto — prazo de 1 dia.
4. Em **Reservas**, reserve outro material para Caio; o estado passa a **reservado**.
5. Em **Manutenção**, registre um dano e conclua o reparo.
6. Em **Atrasos**, veja a cobrança agrupada por responsável (quando houver atraso).

## Limitações conhecidas

- Autorização por nome (sem senha nem papéis).
- Reserva marca o material como reservado imediatamente (pode bloquear empréstimo em dias livres do período).
- Multa por atraso não é cobrada (só dias de atraso).
- Implantação em nuvem é opcional; o artefato da release é o próprio repositório + Docker.

## Contato

- ranymell0 (Rany) — GitHub
- Conaza (Marco) — GitHub
- Wedersouza (Weder) — GitHub
