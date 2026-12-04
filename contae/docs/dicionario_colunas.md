# Dicionário de colunas — movimentos.csv

| Coluna | Tipo | Descrição | Exemplo |
|---|---|---|---|
| id | inteiro | Identificador único da movimentação; usado para rastrear a origem de cada número exibido. | 12 |
| perfil | texto | Investidor fictício dono da carteira. | Ricardo |
| data | data | Mês de referência da movimentação (primeiro dia do mês, por convenção). | 2026-05-01 |
| tipo | texto | Tipo de registro: posicao_abertura, aporte, resgate, tarifa ou posicao_fechamento. | aporte |
| quantidade | decimal | Quantidade de cotas. Entradas são positivas; saídas e tarifas são negativas. | 19.607843 |
| preco_unitario | decimal | Preço da cota em USD na data de referência. | 10.30 |
| moeda | texto | Moeda do preço unitário. | USD |
| cambio_aplicado | decimal | Cotação BRL por USD aplicada na movimentação. | 5.15 |
| tarifa_brl | decimal | Tarifa cobrada em BRL; zero quando não houver tarifa. | 25.00 |
| valor_brl | decimal | Valor financeiro da movimentação convertido para BRL. | 1000.00 |

# Convenções de cálculo

- Aportes, resgates e tarifas ocorrem no último dia útil do mês, ao preço e câmbio de fechamento.
- A tarifa é paga com a venda de cotas; portanto, reduz a quantidade de cotas, não apenas o caixa.
- Efeito do ativo = quantidade de abertura × (preço de fechamento − preço de abertura) × câmbio de abertura.
- Efeito cambial = quantidade de abertura × preço de fechamento × (câmbio de fechamento − câmbio de abertura).
- Resultado líquido = efeito do ativo + efeito cambial − tarifa.
- Reconciliação: valor de fechamento = valor de abertura + aportes − resgates + resultado líquido.
- Janeiro usa a posição de abertura valorizada ao fechamento de janeiro; por convenção, não há efeito de ativo ou câmbio nesse mês.
