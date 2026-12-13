# Plano de testes de release (Template 20, Etapa 4)

Executados na versão candidata (`v1.0`), como **caixa-preta**, a partir da especificação,
por um integrante que **não** implementou a história. A suíte automatizada completa é a regressão.

## Casos de release (um por história / entrega)

| História | Caso (caixa-preta) | Executor sugerido (≠ autor) | Resultado |
|---|---|---|---|
| H01/H02 | Cadastrar material e filtrar na listagem | Weder | (preencher na sessão) |
| H03/H04 | Emprestar esportivo (prazo 7) e devolver | Weder | |
| H05/H06 | Reservar período e cancelar; ver estado reservado | Marco | |
| H07/H08 | Registrar dano e concluir reparo | Rany | |
| M01 | Emprestar instrumento e conferir prazo de 1 dia | Weder | |
| M02 | Com atraso simulado, ver agrupamento em /emprestimos/atrasos | Rany | |
| M03 | Quarta reserva ativa da mesma pessoa é recusada | Marco | |
| RN06 | Responsável não autorizado é recusado no empréstimo | Rany | |

## Regressão

```bash
python -m unittest discover -s tests -v
```

Critério: todos os testes passam na candidata.

## Cenário de qualidade (não modificabilidade)

**Desempenho / disponibilidade leve:** listar materiais com pelo menos 50 cadastros fictícios
e medir o tempo de resposta da página `/materiais` no navegador ou com o cliente de teste.

Critério sugerido (ajustável pelo grupo): resposta em menos de 2 segundos em máquina local.

```bash
# Exemplo de preparação (grupo adapta):
python -c "from locomat import create_app; app=create_app('perf.db');
c=app.test_client();
[c.post('/materiais', data={'codigo':f'X{i:03d}','nome':f'Item {i}','tipo':'esportivo','conservacao':'bom'}) for i in range(50)];
import time; t=time.perf_counter(); r=c.get('/materiais'); print(r.status_code, time.perf_counter()-t)"
```

## Observação (política de IA)

A **escolha** dos casos de teste é do grupo. O código de teste automatizado para casos já
escolhidos pode ter apoio de IA, com declaração no relatório.
