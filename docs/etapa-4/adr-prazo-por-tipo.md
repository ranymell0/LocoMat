# ADR: tabela de prazos por tipo de material (M01)

- **Status:** aceita
- **Data:** 2026-12-12
- **Contexto:** A mudança M01 altera a RN01: o prazo de devolução deixa de ser único (7 dias)
  e passa a depender do tipo do material. O cenário C03 exige que a troca fique no módulo
  `emprestimos`, atrás da Strategy `PoliticaDePrazo`.
- **Decisão:** Introduzir a política `PrazoPorTipo`, com a tabela injetada na raiz de
  composição. Valores iniciais: esportivo = 7 dias; instrumento de bateria = 1 dia.
  Tipos sem entrada usam o prazo padrão (7). `PrazoPadrao` permanece para testes e comparação.
- **Consequências:** Empréstimos em aberto mantêm o prazo gravado na retirada. Trocar a
  tabela ou a política é uma linha em `locomat/__init__.py`. O serviço de empréstimo não muda.
