# Relatório de métricas de qualidade (Template 21)

Medições na tag `incremento-1` e na candidata à release `v1.0`.
**Interpretação e escolha da refatoração: rascunho do grupo — validar (política de IA).**

## Como coletar

```bash
# Cobertura (comandos e ramos)
coverage run -m unittest discover -s tests
coverage report -m

# Tamanho aproximado por módulo (linhas de .py)
# PowerShell:
Get-ChildItem -Recurse locomat -Filter *.py | Group-Object { $_.Directory.Name } |
  ForEach-Object { $n = ($_.Group | Get-Content | Measure-Object -Line).Lines; "$($_.Name): $n" }

# Complexidade ciclomática: use radon ou equivalente, se instalado
# pip install radon && radon cc locomat -a
```

## Quadro (preencher com os números medidos no ambiente do grupo)

| Métrica | incremento-1 | v1.0 (candidata) | Diferença / interpretação |
|---|---|---|---|
| Linhas por módulo (`emprestimos`) | (medir) | (medir) | M01 e M02 concentraram mudanças aqui |
| Linhas por módulo (`reservas`) | (medir) | (medir) | Estado + limite M03 |
| Linhas por módulo (`acesso`) | ~3 (stub) | (medir) | Módulo novo RN06 |
| Complexidade ciclomática (média / máx.) | (medir) | (medir) | (grupo interpreta) |
| Dependências entre módulos | ver Etapa 2 + `test_regras_dependencia` | `emprestimos`/`reservas` → `acesso` | Dependência nova permitida |
| Cobertura comandos / ramos | ~99% (Etapa 3) | (medir) | (grupo interpreta) |

## Refatoração motivada

**Antes:** `PrazoPadrao.dias_de_atraso` e a futura `PrazoPorTipo` duplicariam o cálculo `max(0, (hoje - prazo).days)`.

**Depois:** função `_atraso_em_dias` em `locomat/emprestimos/politicas.py`, usada pelas duas políticas.

Motivo: métrica de duplicação / revisão — um único lugar para a RN02.

## Exemplo de problema pegado em revisão

**(Grupo completa com um PR real do semestre.)** Ex.: pedido de alteração em PR da Etapa 3 sobre composição compartilhada ou mensagem de erro; contar nas métricas de processo.
