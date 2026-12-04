# Evidências de teste

Execução de `python tests/validar.py` (11 de 11 testes passaram):

```
PASS - T1 36 registros no gabarito (3 perfis x 12 meses) 
PASS - T2 reconciliacao fecha em todos os meses/perfis (36/36)
PASS - T3 resultado liquido = ativo + cambio - tarifa 
PASS - T4 gabarito bate com movimentos (aportes, resgates, tarifas) 
PASS - T5 existe mes sem movimentos e ele reconcilia (19 meses)
PASS - T6 existem meses negativos (9 meses)
PASS - T7 ids unicos 
PASS - T8 aporte com ativo em queda aparece como aporte e nao como ganho (3 meses)
PASS - T9 linha ausente detectada -> frase vira 'nao foi possivel calcular' 
PASS - T10 linha duplicada detectada 
PASS - T11 sem duplicados no arquivo original 

RESULTADO: 11 / 11 testes passaram
```

## Limitação importante
O gabarito mensal deste repositório foi gerado pelo mesmo script que gerou os movimentos. Para o teste ser verdadeiramente independente, recalcule os 36 meses em uma planilha separada (fórmulas à mão) e compare com `gabarito_mensal.csv`. Registre aqui o resultado e um print.

## Testes manuais (anexar prints em docs/prints/)
- Cada "Ver origem" abre as linhas corretas e o extrato original.
- Mês com dado faltando mostra "não foi possível calcular".
- Leitura em tela pequena (celular) e tabela equivalente ao gráfico.
