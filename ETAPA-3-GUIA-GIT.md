# Etapa 3: guia de commits, pull requests e tag (LocoMat)

Este guia leva o incremento 1 da Etapa 3 para o GitHub em 6 pull requests e 29 commits (0 a 28), com 3 integrantes, cada um com a própria conta e no próprio computador. O código está na pasta `codigo-etapa-3/` (explicada na seção 3). Em cada commit você copia os arquivos daquele commit, roda o teste, faz o `git add` dos arquivos exatos e o `git commit`. Não há patches.

Regras do grupo (roteiro, seções 2 e 5): `main` só recebe pull request revisado por outro integrante, com o pipeline verde; cada PR tem autor e revisor diferentes; o commit do teste (vermelho) vem antes do commit da implementação (verde). Não mude autor nem data dos commits.

## 1. Ordem dos PRs e dos commits (para não haver conflito)

Os PRs mexem nos mesmos arquivos de composição (`locomat/__init__.py`, `locomat/web/__init__.py`, `locomat/web/templates/base.html`, `locomat/persistencia/__init__.py`, `locomat/persistencia/banco.py`, `tests/dubles.py`, `docs/etapa-3/fichas-de-padroes.md`). Por isso: os PRs são abertos e mesclados um de cada vez, na ordem PR1 a PR6, e cada branch nasce da `main` já atualizada com o merge do PR anterior. Cada pessoa pode escrever e testar o seu código antes, mas só faz `git push` e abre o PR na sua vez.

### Ordem dos PRs

| Ordem | PR | Branch | Autor | Revisor e merge | Só começa depois de |
|---|---|---|---|---|---|
| 1 | PR1 | `etapa-3/ci-cobertura` | Weder | Rany | nada (merge antes de todos) |
| 2 | PR2 | `etapa-3/state-ciclo-material` | Rany | Marco | merge do PR1 |
| 3 | PR3 | `h07-h08-manutencao` | Rany | Weder | merge do PR2 (usa o State) |
| 4 | PR4 | `h03-h04-emprestimos` | Marco | Weder | merge do PR3 (arquivos de composição) |
| 5 | PR5 | `h05-h06-reservas` | Weder | Marco | merge do PR4 |
| 6 | PR6 | `etapa-3/fechamento` | Rany | Marco | merge do PR5 (cita os hashes de TDD dos PRs 2, 4 e 5) |
| 7 | tag `incremento-1` | (na `main`) | qualquer um | não precisa | merge do PR6 e CI da `main` verde |

Regra de espera: antes de criar a branch, `git switch main && git pull` e conferir com `git log --oneline -3` que o merge do PR anterior está lá.

```mermaid
flowchart LR
    PR1["PR1 CI e linter - Weder"] --> PR2["PR2 State - Rany"]
    PR2 --> PR3["PR3 Manutencao - Rany"]
    PR3 --> PR4["PR4 Emprestimos e Strategy - Marco"]
    PR4 --> PR5["PR5 Reservas e Repository - Weder"]
    PR5 --> PR6["PR6 Fechamento - Rany"]
    PR6 --> Tag["Tag incremento-1"]
```

### Linha do tempo (quem faz o que)

1. Weder abre o PR1.
2. Rany revisa e mescla o PR1.
3. Rany abre o PR2.
4. Marco revisa e mescla o PR2.
5. Rany abre o PR3.
6. Weder revisa e mescla o PR3.
7. Marco abre o PR4.
8. Weder revisa e mescla o PR4.
9. Weder abre o PR5.
10. Marco revisa e mescla o PR5.
11. Rany abre o PR6.
12. Marco revisa e mescla o PR6.
13. Qualquer um cria a tag `incremento-1`.

Enquanto o PR de outra pessoa está em revisão, cada um pode preparar localmente o seu código (sem `push`). Se alguém abrir antes da vez, depois do merge anterior precisa fazer `git fetch && git rebase origin/main` e `git push --force-with-lease`.

### Ordem dos 29 commits

Dentro de cada PR a ordem é obrigatória: teste vermelho, depois verde, depois refatoração; persistência, tela e ficha por último.

| Commit | PR | Quem faz | Mensagem | Arquivos no git add |
|---|---|---|---|---|
| 0 | PR1 | Weder | docs: guia git da Etapa 3 | 1 |
| 1 | PR1 | Weder | ci: cobertura (comandos e ramos), ruff e dependencias de desenvolvimento | 4 |
| 2 | PR1 | Weder | style: ordenar imports (ruff) | 1 |
| 3 | PR2 | Rany | test(state): estados do material e eventos do MaterialService (vermelho) | 4 |
| 4 | PR2 | Rany | feat(state): State do ciclo do material e eventos emprestar, devolver, manutencao e reparo (verde) | 5 |
| 5 | PR2 | Rany | refactor(state): remove a tabela de transicoes; pode_transitar pergunta ao estado | 1 |
| 6 | PR2 | Rany | docs(state): ficha do padrao State | 1 |
| 7 | PR3 | Rany | test(manutencao): registrar dano e concluir reparo (vermelho) | 2 |
| 8 | PR3 | Rany | feat(manutencao): servico de dano e reparo sobre a porta RepositorioReparos (verde) | 4 |
| 9 | PR3 | Rany | feat(manutencao): repositorio SQL de reparos e teste de integracao | 4 |
| 10 | PR3 | Rany | feat(manutencao): tela de dano e reparo (H07 e H08) e teste de sistema | 7 |
| 11 | PR4 | Marco | docs(mudanca): registro de mudancas M01 e analise de impacto prevista (antes de qualquer codigo da mudanca) | 2 |
| 12 | PR4 | Marco | test(strategy): prazo de devolucao e atraso por politica (vermelho) | 1 |
| 13 | PR4 | Marco | feat(strategy): PoliticaDePrazo e PrazoPadrao (verde) | 2 |
| 14 | PR4 | Marco | refactor(strategy): constante nomeada para o prazo padrao e atraso com max | 1 |
| 15 | PR4 | Marco | test(emprestimos): registrar emprestimo e devolucao com prazo e atraso (vermelho) | 2 |
| 16 | PR4 | Marco | feat(emprestimos): EmprestimoService com prazo e atraso pela politica (verde) | 4 |
| 17 | PR4 | Marco | feat(emprestimos): repositorio SQL de emprestimos e teste de integracao | 4 |
| 18 | PR4 | Marco | feat(emprestimos): tela de emprestimo e devolucao (H03 e H04) e teste de sistema | 6 |
| 19 | PR4 | Marco | docs(strategy): ficha do padrao Strategy | 1 |
| 20 | PR5 | Weder | test(repository): regra de sobreposicao e contrato do RepositorioReservas (vermelho) | 4 |
| 21 | PR5 | Weder | feat(repository): Reserva, regra sobrepoe, porta e repositorio SQL de reservas (verde) | 7 |
| 22 | PR5 | Weder | test(reservas): reservar sem sobreposicao e cancelar reserva (vermelho) | 1 |
| 23 | PR5 | Weder | feat(reservas): ReservaService sobre a porta RepositorioReservas (verde) | 2 |
| 24 | PR5 | Weder | refactor(reservas): extrai _buscar_conflito da regra de reservar | 1 |
| 25 | PR5 | Weder | test(reservas): integracao com SQLite, sobreposicao barrada e atomicidade | 1 |
| 26 | PR5 | Weder | feat(reservas): tela de reservas (H05 e H06) e teste de sistema | 6 |
| 27 | PR5 | Weder | docs(repository): ficha do padrao Repository | 1 |
| 28 | PR6 | Rany | docs: plano de testes da Etapa 3 e README do incremento 1 | 2 |

Logins do GitHub usados em `--reviewer`: Rany `ranymell0`, Weder `Wedersouza`, Marco `Conaza` (é o nome do autor nos commits anteriores; confirme o login real do Marco e troque nos comandos se for outro). Repositório: `https://github.com/ranymell0/LocoMat`.

## 2. Preparação (cada um, uma vez)

```bash
git config user.name  "SEU NOME NO GITHUB"
git config user.email "seu-email-do-github@exemplo.com"
gh auth login                      # escolha GitHub.com, HTTPS e autentique no navegador
gh auth status
git clone https://github.com/ranymell0/LocoMat.git     # se ainda não clonou
cd LocoMat
python -m venv .venv
source .venv/bin/activate          # Windows (PowerShell): .venv\Scripts\Activate.ps1
pip install -r requirements.txt    # depois do PR1 mesclado: pip install -r requirements-dev.txt
```

## 3. A pasta `codigo-etapa-3/` e como ler cada commit

Receba a pasta `codigo-etapa-3/` (por zip ou pendrive), coloque-a **dentro do clone** `LocoMat/` e peça ao git para ignorá-la, para ela nunca entrar em commit:

```bash
echo "codigo-etapa-3/" >> .git/info/exclude
mkdir -p docs/etapa-3              # PowerShell: New-Item -ItemType Directory -Force docs/etapa-3
```

Ela contém:

- A árvore final do código, com os mesmos caminhos do repositório (`locomat/...`, `tests/...`, `docs/etapa-3/...`, `.github/workflows/ci.yml`, `pyproject.toml`, `requirements-dev.txt`, `.gitignore`, `README.md`).
- `codigo-etapa-3/versoes-intermediarias/commit-NN/...`: versões de 12 arquivos que mudam em mais de um commit. Neles, cada commit usa a versão do próprio commit (não a final).

| Arquivo | Commits em que muda |
|---|---|
| `tests/dubles.py` | 3, 7, 15, 20 |
| `locomat/materiais/ciclo.py` | 4, 5, 10 |
| `locomat/persistencia/__init__.py` | 9, 17, 21 |
| `locomat/persistencia/banco.py` | 9, 17, 21 |
| `locomat/__init__.py` | 10, 18, 26 |
| `locomat/web/__init__.py` | 10, 18, 26 |
| `locomat/web/templates/base.html` | 10, 18, 26 |
| `docs/etapa-3/fichas-de-padroes.md` | 6, 19, 27 |
| `locomat/emprestimos/__init__.py` | 13, 16 |
| `locomat/reservas/__init__.py` | 21, 23 |
| `locomat/emprestimos/politicas.py` | 13, 14 |
| `locomat/reservas/servico.py` | 23, 24 |

Por que não `git add -p`: nesses arquivos, os commits seguintes reescrevem linhas dos anteriores (por exemplo, a lista de imports de `locomat/__init__.py`, ou a refatoração que troca uma implementação por outra). O `git add -p` só separa trechos que não se tocam, então não reproduz o histórico. Copiar a versão certa e fazer `git add` do arquivo inteiro é exato e simples.

Cada commit tem sempre o mesmo formato:

1. `cp` copia os arquivos do commit para o repositório. Os caminhos já dizem se a origem é a árvore final ou `versoes-intermediarias/commit-NN`.
2. O teste roda com o que está na pasta de trabalho, que neste momento é exatamente o conteúdo do commit (cada commit só copia os próprios arquivos). Commit vermelho: deve falhar. Commit verde: deve passar. Se não for assim, algo está errado: pare e confira.
3. `git add` com os arquivos exatos do commit, e `git status` não deve mostrar nenhum outro arquivo modificado.
4. `git commit -m "..."`.

No Windows (PowerShell) `cp origem destino` também funciona. Se a cópia criar fim de linha diferente e o `git` avisar "LF will be replaced by CRLF", pode ignorar o aviso.

## 4. Passo a passo por pull request

### PR1: CI com cobertura e linter (Weder cria, Rany revisa)

```bash
git switch main && git pull
git switch -c etapa-3/ci-cobertura
```

**Commit 0: guia git da Etapa 3**

```bash
git add ETAPA-3-GUIA-GIT.md
git commit -m "docs: guia git da Etapa 3"
```

**Commit 1: ci: cobertura (comandos e ramos), ruff e dependencias de desenvolvimento**

```bash
cp codigo-etapa-3/.github/workflows/ci.yml .github/workflows/ci.yml
cp codigo-etapa-3/.gitignore .gitignore
cp codigo-etapa-3/pyproject.toml pyproject.toml
cp codigo-etapa-3/requirements-dev.txt requirements-dev.txt
git add .github/workflows/ci.yml .gitignore pyproject.toml requirements-dev.txt
git commit -m "ci: cobertura (comandos e ramos), ruff e dependencias de desenvolvimento"
```

**Commit 2: style: ordenar imports (ruff)**

```bash
cp codigo-etapa-3/locomat/web/rotas.py locomat/web/rotas.py
ruff check .                                  # deve passar sem erros
git add locomat/web/rotas.py
git commit -m "style: ordenar imports (ruff)"
```

Publicar e abrir o PR (Weder):

```bash
git push -u origin etapa-3/ci-cobertura
gh pr create --base main --head etapa-3/ci-cobertura --title "CI: cobertura (comandos e ramos) e linter; guia da Etapa 3" --body "Adiciona ruff e coverage com branches ao pipeline, publica o relatorio como artefato e inclui o guia git da Etapa 3. Revisao com o checklist do Template 18." --reviewer ranymell0
gh pr checks etapa-3/ci-cobertura --watch     # espera o pipeline terminar; precisa ficar verde
```

Revisar e mesclar (Rany, na própria máquina e conta):

```bash
git fetch origin
gh pr checkout etapa-3/ci-cobertura            # opcional: rodar os testes localmente
gh pr diff etapa-3/ci-cobertura                # ler o diff com o checklist do Template 18
gh pr checks etapa-3/ci-cobertura
gh pr review etapa-3/ci-cobertura --approve --body "Revisado com o checklist do Template 18: arquitetura, projeto, testes e higiene."
gh pr merge etapa-3/ci-cobertura --merge --delete-branch
git switch main && git pull
```

Se encontrar problema, em vez de aprovar: `gh pr review etapa-3/ci-cobertura --request-changes --body "descreva o problema"`. O autor corrige em um novo commit na mesma branch e dá `git push`; esse pedido de alteração conta nas métricas do processo (Etapa 4).

Depois do merge do PR1, todos rodam `pip install -r requirements-dev.txt`.

Próximo: Rany abre o PR2, depois do `git pull` na `main`.

### PR2: State do ciclo do material (Rany cria, Marco revisa)

```bash
git switch main && git pull
git log --oneline -3                           # o merge do PR1 tem que aparecer
git switch -c etapa-3/state-ciclo-material
```

**Commit 3: test(state): estados do material e eventos do MaterialService (vermelho)**

```bash
cp codigo-etapa-3/versoes-intermediarias/commit-03/tests/dubles.py tests/dubles.py
cp codigo-etapa-3/tests/test_ciclo_integracao.py tests/test_ciclo_integracao.py
cp codigo-etapa-3/tests/test_estados.py tests/test_estados.py
cp codigo-etapa-3/tests/test_material_ciclo.py tests/test_material_ciclo.py
python -m unittest discover -s tests          # deve FALHAR: e o vermelho do TDD
git add tests/dubles.py tests/test_ciclo_integracao.py tests/test_estados.py tests/test_material_ciclo.py
git commit -m "test(state): estados do material e eventos do MaterialService (vermelho)"
```

**Commit 4: feat(state): State do ciclo do material e eventos emprestar, devolver, manutencao e reparo (verde)**

```bash
cp codigo-etapa-3/locomat/materiais/__init__.py locomat/materiais/__init__.py
cp codigo-etapa-3/versoes-intermediarias/commit-04/locomat/materiais/ciclo.py locomat/materiais/ciclo.py
cp codigo-etapa-3/locomat/materiais/portas.py locomat/materiais/portas.py
cp codigo-etapa-3/locomat/materiais/servico.py locomat/materiais/servico.py
cp codigo-etapa-3/locomat/persistencia/repositorio_materiais.py locomat/persistencia/repositorio_materiais.py
python -m unittest discover -s tests          # deve PASSAR: e o verde do TDD
git add locomat/materiais/__init__.py locomat/materiais/ciclo.py locomat/materiais/portas.py locomat/materiais/servico.py locomat/persistencia/repositorio_materiais.py
git commit -m "feat(state): State do ciclo do material e eventos emprestar, devolver, manutencao e reparo (verde)"
```

**Commit 5: refactor(state): remove a tabela de transicoes; pode_transitar pergunta ao estado**

```bash
cp codigo-etapa-3/versoes-intermediarias/commit-05/locomat/materiais/ciclo.py locomat/materiais/ciclo.py
python -m unittest discover -s tests          # continua passando depois da refatoracao
git add locomat/materiais/ciclo.py
git commit -m "refactor(state): remove a tabela de transicoes; pode_transitar pergunta ao estado"
```

**Commit 6: docs(state): ficha do padrao State**

```bash
cp codigo-etapa-3/versoes-intermediarias/commit-06/docs/etapa-3/fichas-de-padroes.md docs/etapa-3/fichas-de-padroes.md
git add docs/etapa-3/fichas-de-padroes.md
git commit -m "docs(state): ficha do padrao State"
```

Publicar e abrir o PR (Rany):

```bash
git push -u origin etapa-3/state-ciclo-material
gh pr create --base main --head etapa-3/state-ciclo-material --title "State: ciclo do material (RN03, RN05) e eventos do MaterialService" --body "Padrao State no ciclo do material. TDD: commit do teste (vermelho) antes da implementacao (verde) e refatoracao. Inclui a ficha do padrao. Revisao com o checklist do Template 18." --reviewer Conaza
gh pr checks etapa-3/state-ciclo-material --watch
```

Revisar e mesclar (Marco):

```bash
git fetch origin
gh pr checkout etapa-3/state-ciclo-material
gh pr diff etapa-3/state-ciclo-material
gh pr checks etapa-3/state-ciclo-material
gh pr review etapa-3/state-ciclo-material --approve --body "Revisado com o checklist do Template 18: arquitetura, projeto, testes e higiene."
gh pr merge etapa-3/state-ciclo-material --merge --delete-branch
git switch main && git pull
```

Próximo: Rany abre o PR3, depois do `git pull` na `main`.

### PR3: Manutenção, H07 e H08 (Rany cria, Weder revisa)

```bash
git switch main && git pull
git log --oneline -3                           # o merge do PR2 tem que aparecer
git switch -c h07-h08-manutencao
```

**Commit 7: test(manutencao): registrar dano e concluir reparo (vermelho)**

```bash
cp codigo-etapa-3/versoes-intermediarias/commit-07/tests/dubles.py tests/dubles.py
cp codigo-etapa-3/tests/test_manutencao.py tests/test_manutencao.py
python -m unittest discover -s tests          # deve FALHAR: e o vermelho do TDD
git add tests/dubles.py tests/test_manutencao.py
git commit -m "test(manutencao): registrar dano e concluir reparo (vermelho)"
```

**Commit 8: feat(manutencao): servico de dano e reparo sobre a porta RepositorioReparos (verde)**

```bash
cp codigo-etapa-3/locomat/manutencao/__init__.py locomat/manutencao/__init__.py
cp codigo-etapa-3/locomat/manutencao/modelo.py locomat/manutencao/modelo.py
cp codigo-etapa-3/locomat/manutencao/portas.py locomat/manutencao/portas.py
cp codigo-etapa-3/locomat/manutencao/servico.py locomat/manutencao/servico.py
python -m unittest discover -s tests          # deve PASSAR: e o verde do TDD
git add locomat/manutencao/__init__.py locomat/manutencao/modelo.py locomat/manutencao/portas.py locomat/manutencao/servico.py
git commit -m "feat(manutencao): servico de dano e reparo sobre a porta RepositorioReparos (verde)"
```

**Commit 9: feat(manutencao): repositorio SQL de reparos e teste de integracao**

```bash
cp codigo-etapa-3/versoes-intermediarias/commit-09/locomat/persistencia/__init__.py locomat/persistencia/__init__.py
cp codigo-etapa-3/versoes-intermediarias/commit-09/locomat/persistencia/banco.py locomat/persistencia/banco.py
cp codigo-etapa-3/locomat/persistencia/repositorio_reparos.py locomat/persistencia/repositorio_reparos.py
cp codigo-etapa-3/tests/test_manutencao_integracao.py tests/test_manutencao_integracao.py
python -m unittest discover -s tests          # deve passar
git add locomat/persistencia/__init__.py locomat/persistencia/banco.py locomat/persistencia/repositorio_reparos.py tests/test_manutencao_integracao.py
git commit -m "feat(manutencao): repositorio SQL de reparos e teste de integracao"
```

**Commit 10: feat(manutencao): tela de dano e reparo (H07 e H08) e teste de sistema**

```bash
cp codigo-etapa-3/versoes-intermediarias/commit-10/locomat/__init__.py locomat/__init__.py
cp codigo-etapa-3/versoes-intermediarias/commit-10/locomat/materiais/ciclo.py locomat/materiais/ciclo.py
cp codigo-etapa-3/versoes-intermediarias/commit-10/locomat/web/__init__.py locomat/web/__init__.py
cp codigo-etapa-3/locomat/web/rotas_manutencao.py locomat/web/rotas_manutencao.py
cp codigo-etapa-3/versoes-intermediarias/commit-10/locomat/web/templates/base.html locomat/web/templates/base.html
cp codigo-etapa-3/locomat/web/templates/manutencao.html locomat/web/templates/manutencao.html
cp codigo-etapa-3/tests/test_web_manutencao.py tests/test_web_manutencao.py
python -m unittest discover -s tests          # deve passar
git add locomat/__init__.py locomat/materiais/ciclo.py locomat/web/__init__.py locomat/web/rotas_manutencao.py locomat/web/templates/base.html locomat/web/templates/manutencao.html tests/test_web_manutencao.py
git commit -m "feat(manutencao): tela de dano e reparo (H07 e H08) e teste de sistema"
```

Publicar e abrir o PR (Rany):

```bash
git push -u origin h07-h08-manutencao
gh pr create --base main --head h07-h08-manutencao --title "H07 e H08: dano e reparo (modulo manutencao)" --body "Registrar dano envia o material para manutencao e concluir reparo o devolve ao estoque (RN05). Testes de unidade, integracao e sistema. Revisao com o checklist do Template 18." --reviewer Wedersouza
gh pr checks h07-h08-manutencao --watch
```

Revisar e mesclar (Weder):

```bash
git fetch origin
gh pr checkout h07-h08-manutencao
gh pr diff h07-h08-manutencao
gh pr checks h07-h08-manutencao
gh pr review h07-h08-manutencao --approve --body "Revisado com o checklist do Template 18: arquitetura, projeto, testes e higiene."
gh pr merge h07-h08-manutencao --merge --delete-branch
git switch main && git pull
```

Próximo: Marco abre o PR4, depois do `git pull` na `main`.

### PR4: Empréstimos, H03 e H04, com Strategy (Marco cria, Weder revisa)

```bash
git switch main && git pull
git log --oneline -3                           # o merge do PR3 tem que aparecer
git switch -c h03-h04-emprestimos
```

O commit 11 registra a mudança M01 e a análise de impacto prevista **antes de qualquer código da mudança**; não troque a ordem.

**Commit 11: docs(mudanca): registro de mudancas M01 e analise de impacto prevista (antes de qualquer codigo da mudanca)**

```bash
cp codigo-etapa-3/docs/etapa-3/analise-de-impacto.md docs/etapa-3/analise-de-impacto.md
cp codigo-etapa-3/docs/etapa-3/registro-de-mudancas.md docs/etapa-3/registro-de-mudancas.md
git add docs/etapa-3/analise-de-impacto.md docs/etapa-3/registro-de-mudancas.md
git commit -m "docs(mudanca): registro de mudancas M01 e analise de impacto prevista (antes de qualquer codigo da mudanca)"
```

**Commit 12: test(strategy): prazo de devolucao e atraso por politica (vermelho)**

```bash
cp codigo-etapa-3/tests/test_politicas_prazo.py tests/test_politicas_prazo.py
python -m unittest discover -s tests          # deve FALHAR: e o vermelho do TDD
git add tests/test_politicas_prazo.py
git commit -m "test(strategy): prazo de devolucao e atraso por politica (vermelho)"
```

**Commit 13: feat(strategy): PoliticaDePrazo e PrazoPadrao (verde)**

```bash
cp codigo-etapa-3/versoes-intermediarias/commit-13/locomat/emprestimos/__init__.py locomat/emprestimos/__init__.py
cp codigo-etapa-3/versoes-intermediarias/commit-13/locomat/emprestimos/politicas.py locomat/emprestimos/politicas.py
python -m unittest discover -s tests          # deve PASSAR: e o verde do TDD
git add locomat/emprestimos/__init__.py locomat/emprestimos/politicas.py
git commit -m "feat(strategy): PoliticaDePrazo e PrazoPadrao (verde)"
```

**Commit 14: refactor(strategy): constante nomeada para o prazo padrao e atraso com max**

```bash
cp codigo-etapa-3/versoes-intermediarias/commit-14/locomat/emprestimos/politicas.py locomat/emprestimos/politicas.py
python -m unittest discover -s tests          # continua passando depois da refatoracao
git add locomat/emprestimos/politicas.py
git commit -m "refactor(strategy): constante nomeada para o prazo padrao e atraso com max"
```

**Commit 15: test(emprestimos): registrar emprestimo e devolucao com prazo e atraso (vermelho)**

```bash
cp codigo-etapa-3/versoes-intermediarias/commit-15/tests/dubles.py tests/dubles.py
cp codigo-etapa-3/tests/test_emprestimos.py tests/test_emprestimos.py
python -m unittest discover -s tests          # deve FALHAR: e o vermelho do TDD
git add tests/dubles.py tests/test_emprestimos.py
git commit -m "test(emprestimos): registrar emprestimo e devolucao com prazo e atraso (vermelho)"
```

**Commit 16: feat(emprestimos): EmprestimoService com prazo e atraso pela politica (verde)**

```bash
cp codigo-etapa-3/versoes-intermediarias/commit-16/locomat/emprestimos/__init__.py locomat/emprestimos/__init__.py
cp codigo-etapa-3/locomat/emprestimos/modelo.py locomat/emprestimos/modelo.py
cp codigo-etapa-3/locomat/emprestimos/portas.py locomat/emprestimos/portas.py
cp codigo-etapa-3/locomat/emprestimos/servico.py locomat/emprestimos/servico.py
python -m unittest discover -s tests          # deve PASSAR: e o verde do TDD
git add locomat/emprestimos/__init__.py locomat/emprestimos/modelo.py locomat/emprestimos/portas.py locomat/emprestimos/servico.py
git commit -m "feat(emprestimos): EmprestimoService com prazo e atraso pela politica (verde)"
```

**Commit 17: feat(emprestimos): repositorio SQL de emprestimos e teste de integracao**

```bash
cp codigo-etapa-3/versoes-intermediarias/commit-17/locomat/persistencia/__init__.py locomat/persistencia/__init__.py
cp codigo-etapa-3/versoes-intermediarias/commit-17/locomat/persistencia/banco.py locomat/persistencia/banco.py
cp codigo-etapa-3/locomat/persistencia/repositorio_emprestimos.py locomat/persistencia/repositorio_emprestimos.py
cp codigo-etapa-3/tests/test_emprestimos_integracao.py tests/test_emprestimos_integracao.py
python -m unittest discover -s tests          # deve passar
git add locomat/persistencia/__init__.py locomat/persistencia/banco.py locomat/persistencia/repositorio_emprestimos.py tests/test_emprestimos_integracao.py
git commit -m "feat(emprestimos): repositorio SQL de emprestimos e teste de integracao"
```

**Commit 18: feat(emprestimos): tela de emprestimo e devolucao (H03 e H04) e teste de sistema**

```bash
cp codigo-etapa-3/versoes-intermediarias/commit-18/locomat/__init__.py locomat/__init__.py
cp codigo-etapa-3/versoes-intermediarias/commit-18/locomat/web/__init__.py locomat/web/__init__.py
cp codigo-etapa-3/locomat/web/rotas_emprestimos.py locomat/web/rotas_emprestimos.py
cp codigo-etapa-3/versoes-intermediarias/commit-18/locomat/web/templates/base.html locomat/web/templates/base.html
cp codigo-etapa-3/locomat/web/templates/emprestimos.html locomat/web/templates/emprestimos.html
cp codigo-etapa-3/tests/test_web_emprestimos.py tests/test_web_emprestimos.py
python -m unittest discover -s tests          # deve passar
git add locomat/__init__.py locomat/web/__init__.py locomat/web/rotas_emprestimos.py locomat/web/templates/base.html locomat/web/templates/emprestimos.html tests/test_web_emprestimos.py
git commit -m "feat(emprestimos): tela de emprestimo e devolucao (H03 e H04) e teste de sistema"
```

**Commit 19: docs(strategy): ficha do padrao Strategy**

```bash
cp codigo-etapa-3/versoes-intermediarias/commit-19/docs/etapa-3/fichas-de-padroes.md docs/etapa-3/fichas-de-padroes.md
git add docs/etapa-3/fichas-de-padroes.md
git commit -m "docs(strategy): ficha do padrao Strategy"
```

Publicar e abrir o PR (Marco):

```bash
git push -u origin h03-h04-emprestimos
gh pr create --base main --head h03-h04-emprestimos --title "H03 e H04: emprestimos com Strategy de prazo e atraso; mudanca M01 prevista" --body "Emprestimo e devolucao com politica de prazo (Strategy, RN01 e RN02). O primeiro commit registra a mudanca M01 e a analise de impacto prevista, antes de qualquer codigo da mudanca. Revisao com o checklist do Template 18." --reviewer Wedersouza
gh pr checks h03-h04-emprestimos --watch
```

Revisar e mesclar (Weder):

```bash
git fetch origin
gh pr checkout h03-h04-emprestimos
gh pr diff h03-h04-emprestimos
gh pr checks h03-h04-emprestimos
gh pr review h03-h04-emprestimos --approve --body "Revisado com o checklist do Template 18: arquitetura, projeto, testes e higiene."
gh pr merge h03-h04-emprestimos --merge --delete-branch
git switch main && git pull
```

Próximo: Weder abre o PR5, depois do `git pull` na `main`.

### PR5: Reservas, H05 e H06, com Repository (Weder cria, Marco revisa)

```bash
git switch main && git pull
git log --oneline -3                           # o merge do PR4 tem que aparecer
git switch -c h05-h06-reservas
```

**Commit 20: test(repository): regra de sobreposicao e contrato do RepositorioReservas (vermelho)**

```bash
cp codigo-etapa-3/tests/contrato_reservas.py tests/contrato_reservas.py
cp codigo-etapa-3/versoes-intermediarias/commit-20/tests/dubles.py tests/dubles.py
cp codigo-etapa-3/tests/test_repositorio_reservas.py tests/test_repositorio_reservas.py
cp codigo-etapa-3/tests/test_reservas_regra.py tests/test_reservas_regra.py
python -m unittest discover -s tests          # deve FALHAR: e o vermelho do TDD
git add tests/contrato_reservas.py tests/dubles.py tests/test_repositorio_reservas.py tests/test_reservas_regra.py
git commit -m "test(repository): regra de sobreposicao e contrato do RepositorioReservas (vermelho)"
```

**Commit 21: feat(repository): Reserva, regra sobrepoe, porta e repositorio SQL de reservas (verde)**

```bash
cp codigo-etapa-3/versoes-intermediarias/commit-21/locomat/persistencia/__init__.py locomat/persistencia/__init__.py
cp codigo-etapa-3/versoes-intermediarias/commit-21/locomat/persistencia/banco.py locomat/persistencia/banco.py
cp codigo-etapa-3/locomat/persistencia/repositorio_reservas.py locomat/persistencia/repositorio_reservas.py
cp codigo-etapa-3/versoes-intermediarias/commit-21/locomat/reservas/__init__.py locomat/reservas/__init__.py
cp codigo-etapa-3/locomat/reservas/modelo.py locomat/reservas/modelo.py
cp codigo-etapa-3/locomat/reservas/portas.py locomat/reservas/portas.py
cp codigo-etapa-3/locomat/reservas/regras.py locomat/reservas/regras.py
python -m unittest discover -s tests          # deve PASSAR: e o verde do TDD
git add locomat/persistencia/__init__.py locomat/persistencia/banco.py locomat/persistencia/repositorio_reservas.py locomat/reservas/__init__.py locomat/reservas/modelo.py locomat/reservas/portas.py locomat/reservas/regras.py
git commit -m "feat(repository): Reserva, regra sobrepoe, porta e repositorio SQL de reservas (verde)"
```

**Commit 22: test(reservas): reservar sem sobreposicao e cancelar reserva (vermelho)**

```bash
cp codigo-etapa-3/tests/test_reservas.py tests/test_reservas.py
python -m unittest discover -s tests          # deve FALHAR: e o vermelho do TDD
git add tests/test_reservas.py
git commit -m "test(reservas): reservar sem sobreposicao e cancelar reserva (vermelho)"
```

**Commit 23: feat(reservas): ReservaService sobre a porta RepositorioReservas (verde)**

```bash
cp codigo-etapa-3/versoes-intermediarias/commit-23/locomat/reservas/__init__.py locomat/reservas/__init__.py
cp codigo-etapa-3/versoes-intermediarias/commit-23/locomat/reservas/servico.py locomat/reservas/servico.py
python -m unittest discover -s tests          # deve PASSAR: e o verde do TDD
git add locomat/reservas/__init__.py locomat/reservas/servico.py
git commit -m "feat(reservas): ReservaService sobre a porta RepositorioReservas (verde)"
```

**Commit 24: refactor(reservas): extrai _buscar_conflito da regra de reservar**

```bash
cp codigo-etapa-3/versoes-intermediarias/commit-24/locomat/reservas/servico.py locomat/reservas/servico.py
python -m unittest discover -s tests          # continua passando depois da refatoracao
git add locomat/reservas/servico.py
git commit -m "refactor(reservas): extrai _buscar_conflito da regra de reservar"
```

**Commit 25: test(reservas): integracao com SQLite, sobreposicao barrada e atomicidade**

```bash
cp codigo-etapa-3/tests/test_reservas_integracao.py tests/test_reservas_integracao.py
python -m unittest discover -s tests          # deve passar
git add tests/test_reservas_integracao.py
git commit -m "test(reservas): integracao com SQLite, sobreposicao barrada e atomicidade"
```

**Commit 26: feat(reservas): tela de reservas (H05 e H06) e teste de sistema**

```bash
cp codigo-etapa-3/versoes-intermediarias/commit-26/locomat/__init__.py locomat/__init__.py
cp codigo-etapa-3/versoes-intermediarias/commit-26/locomat/web/__init__.py locomat/web/__init__.py
cp codigo-etapa-3/locomat/web/rotas_reservas.py locomat/web/rotas_reservas.py
cp codigo-etapa-3/versoes-intermediarias/commit-26/locomat/web/templates/base.html locomat/web/templates/base.html
cp codigo-etapa-3/locomat/web/templates/reservas.html locomat/web/templates/reservas.html
cp codigo-etapa-3/tests/test_web_reservas.py tests/test_web_reservas.py
python -m unittest discover -s tests          # deve passar
git add locomat/__init__.py locomat/web/__init__.py locomat/web/rotas_reservas.py locomat/web/templates/base.html locomat/web/templates/reservas.html tests/test_web_reservas.py
git commit -m "feat(reservas): tela de reservas (H05 e H06) e teste de sistema"
```

**Commit 27: docs(repository): ficha do padrao Repository**

```bash
cp codigo-etapa-3/versoes-intermediarias/commit-27/docs/etapa-3/fichas-de-padroes.md docs/etapa-3/fichas-de-padroes.md
git add docs/etapa-3/fichas-de-padroes.md
git commit -m "docs(repository): ficha do padrao Repository"
```

Publicar e abrir o PR (Weder):

```bash
git push -u origin h05-h06-reservas
gh pr create --base main --head h05-h06-reservas --title "H05 e H06: reservas sem sobreposicao com Repository" --body "Reservas por periodo sem sobreposicao (RN04, C02) atras da porta RepositorioReservas, com fake em memoria, SQL e contrato de testes comum. Revisao com o checklist do Template 18." --reviewer Conaza
gh pr checks h05-h06-reservas --watch
```

Revisar e mesclar (Marco):

```bash
git fetch origin
gh pr checkout h05-h06-reservas
gh pr diff h05-h06-reservas
gh pr checks h05-h06-reservas
gh pr review h05-h06-reservas --approve --body "Revisado com o checklist do Template 18: arquitetura, projeto, testes e higiene."
gh pr merge h05-h06-reservas --merge --delete-branch
git switch main && git pull
```

Próximo: Rany abre o PR6, depois do `git pull` na `main`.

### PR6: Fechamento, plano de testes e README (Rany cria, Marco revisa)

```bash
git switch main && git pull
git log --oneline -3                           # o merge do PR5 tem que aparecer
git switch -c etapa-3/fechamento
```

O commit 28 tem um passo manual no meio: o plano de testes traz `<hash>` e perguntas que o grupo preenche com dados reais do histórico.

**Commit 28: docs: plano de testes da Etapa 3 e README do incremento 1**

```bash
cp codigo-etapa-3/docs/etapa-3/plano-de-testes.md docs/etapa-3/plano-de-testes.md
cp codigo-etapa-3/README.md README.md
```

Antes do `git add`, abra `docs/etapa-3/plano-de-testes.md` e preencha: (1) cada `<hash>` com o hash curto de 7 caracteres do commit de TDD correspondente; (2) as três respostas de "Algum teste mudou o projeto?" (o que o grupo realmente percebeu, ou "não mudou"). Para listar os hashes na ordem dos commits:

```bash
git log --reverse --format="%h %an %s" --grep="(vermelho)" --grep="(verde)" --grep="refactor("
```

Ciclos de cada pessoa: Rany `test(state)`, `feat(state)`, `refactor(state)`; Marco `test(strategy)`, `feat(strategy)`, `refactor(strategy)`; Weder `test(repository)`, `feat(repository)`, `refactor(reservas)`.

```bash
python -m unittest discover -s tests          # deve passar
ruff check .
git add docs/etapa-3/plano-de-testes.md README.md
git commit -m "docs: plano de testes da Etapa 3 e README do incremento 1"
```

Publicar e abrir o PR (Rany):

```bash
git push -u origin etapa-3/fechamento
gh pr create --base main --head etapa-3/fechamento --title "Fechamento da Etapa 3: plano de testes e README" --body "Plano de testes (Template 20) com os commits de TDD e README do incremento 1. Revisao com o checklist do Template 18." --reviewer Conaza
gh pr checks etapa-3/fechamento --watch
```

Revisar e mesclar (Marco):

```bash
git fetch origin
gh pr checkout etapa-3/fechamento
gh pr diff etapa-3/fechamento
gh pr checks etapa-3/fechamento
gh pr review etapa-3/fechamento --approve --body "Revisado com o checklist do Template 18: arquitetura, projeto, testes e higiene."
gh pr merge etapa-3/fechamento --merge --delete-branch
git switch main && git pull
```

Próximo: tag `incremento-1` (seção 6).

## 5. Proteção da branch `main` (uma vez, pelo dono do repositório, depois do PR1)

Exige pull request com 1 aprovação e o check `build-e-testes` verde. Em repositório privado isso exige conta Pro (gratuita com GitHub Education); sem ela, a regra vale por combinação do grupo e é conferida no histórico (roteiro, seção 9).

```bash
gh api -X PUT repos/ranymell0/LocoMat/branches/main/protection -f 'required_status_checks[strict]=true' -f 'required_status_checks[contexts][]=build-e-testes' -F required_pull_request_reviews[required_approving_review_count]=1 -F enforce_admins=false -F restrictions=null
gh api repos/ranymell0/LocoMat/branches/main/protection --jq ".required_pull_request_reviews.required_approving_review_count"
```

## 6. Tag `incremento-1` (qualquer pessoa, depois do merge do PR6)

```bash
git switch main && git pull
gh run list --branch main --limit 3          # o último CI da main deve estar verde (completed, success)
python -m unittest discover -s tests         # confere localmente
git tag -a incremento-1 -m "Incremento 1 (Etapa 3): State, Strategy e Repository, testes e CI com cobertura"
git push origin incremento-1
git ls-remote --tags origin incremento-1
```

Se a tag precisar ser refeita: `git tag -d incremento-1 && git push origin :refs/tags/incremento-1` e repita. Tudo o que for feito depois (Etapa 4) é comparado com esta tag; a mudança M01 vai em branches `mudanca/...` (por exemplo `git diff --stat incremento-1..mudanca/m01`).

## 7. Evidências para o documento da Etapa 3 (seção "Gerência nesta etapa")

```bash
git shortlog -sn --no-merges incremento-1                      # commits por integrante
gh pr list --state merged --json number,title,author,reviews,mergedAt
gh run list --branch main --limit 20                           # histórico do pipeline
coverage run -m unittest discover -s tests && coverage report  # cobertura para o relatório
```

## 8. Problemas comuns

- **O teste do commit não se comporta como o guia diz** (vermelho que passa, verde que falha): confira com `git status` se só os arquivos daquele commit foram copiados e se a origem de cada `cp` é a certa (final ou `versoes-intermediarias/commit-NN`).
- **`git status` mostra arquivo sobrando antes do commit**: você copiou um arquivo que não é deste commit. Desfaça com `git restore CAMINHO` (arquivo já existente) ou apague-o (arquivo novo) e siga o `git add` do guia.
- **Esqueceu um arquivo no `git add`**: antes de dar push, `git add ARQUIVO && git commit --amend --no-edit`.
- **Pipeline falha no `ruff`**: rode `ruff check .` localmente; para ordem de imports `ruff check . --fix`; faça um novo commit na mesma branch.
- **Commits vermelhos**: os commits `test(...) (vermelho)` falham sozinhos de propósito. O pipeline roda no push da `main` e no PR, então vale o último commit de cada PR; o histórico guarda a prova do TDD.
- **Conflito ao abrir um PR**: a ordem de merge não foi respeitada; `git fetch && git rebase origin/main`, resolva e `git push --force-with-lease`.
- **Desfazer o último commit local ainda não publicado**: `git reset --soft HEAD~1`.

## 9. O que não está no repositório (o grupo ainda faz)

- Documento PDF da Etapa 3 (mudanças desde a Etapa 2, incremento 1, testes, CI, revisão com o cliente, pedido de mudança e previsão de impacto, gerência, declarações).
- Resposta às revisões da arquitetura (Template 17, Parte B) e ajustes nos ADRs.
- Ata da revisão do incremento com o cliente e registro dos pedidos em `docs/etapa-3/registro-de-mudancas.md` (M02 em diante); a mudança M01 vem do catálogo e o professor confirma depois da entrega.
- Vídeo de até 5 minutos (incremento em execução, um PR passando pelo pipeline e a previsão de impacto) e o TXT com o link do repositório e do vídeo.
- Conferir com o cliente os valores assumidos: prazo padrão de 7 dias (RN01) e atraso em dias corridos sem multa (RN02), e os IDs H03 a H08 contra o backlog do grupo.
- Revisar as fichas dos padrões, a análise de impacto e a escolha dos casos de teste: a política de IA da disciplina (seção 1.8) veda que essas decisões sejam delegadas a ferramentas de IA. Esses arquivos são rascunho para o grupo revisar, e o código e os testes aqui entregues foram escritos com apoio de IA, o que deve constar na declaração de uso de IA (Template 13) do documento.
