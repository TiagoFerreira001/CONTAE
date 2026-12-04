# CONTAÊ
### Seu patrimônio explicado, não apenas apresentado.

O **CONTAÊ** é um protótipo de solução fintech desenvolvido para o desafio **“Extrato que qualquer um entende”**, do Hacklab Glina.

A proposta é transformar informações complexas de investimentos em explicações claras, acessíveis e verificáveis, ajudando investidores a compreender a evolução do próprio patrimônio.

## Acesse o protótipo

[**CONTAÊ — Protótipo publicado no Canva**](https://projetoedusat.my.canva.site/contae)

## O problema

Extratos de investimentos podem apresentar informações difíceis de interpretar, especialmente quando envolvem diferentes ativos, moedas, aportes, resgates e tarifas.

O investidor pode visualizar o saldo final, mas nem sempre consegue entender o que provocou sua variação.

## Nossa proposta

O CONTAÊ busca organizar e explicar os dados financeiros, separando:

- Efeito do desempenho dos ativos;
- Efeito da variação cambial;
- Aportes realizados;
- Resgates efetuados;
- Tarifas e custos;
- Evolução do patrimônio ao longo do tempo.

A solução também prevê mecanismos de conferência dos valores e explicações relacionadas às movimentações que sustentam cada informação.

## Dados de demonstração

O repositório contém dados sintéticos utilizados para demonstrar e testar a lógica financeira da solução.

São três perfis fictícios, com histórico de 12 meses cada:

- **Marina:** investidora iniciante, com aportes regulares e carteira de entrada.
- **Ricardo:** investidor com posição internacional, exposição cambial e tarifas.
- **Helena:** investidora com resgates parciais e exposição a oscilações dos ativos, câmbio e tarifas.

Todos os dados são fictícios e destinados exclusivamente à demonstração.

## Estrutura do projeto

Os arquivos técnicos e demonstrativos estão organizados na pasta `contae/`:

```text
contae/
├── data/
│   ├── movimentos.csv
│   ├── gabarito_mensal.csv
│   └── frases_automaticas.csv
├── docs/
│   ├── dicionario_colunas.md
│   ├── matriz_acesso.md
│   └── testes.md
├── extratos/
│   ├── extrato_marina_2026.pdf
│   ├── extrato_ricardo_2026.pdf
│   └── extrato_helena_2026.pdf
├── tests/
│   └── validar.py
└── README.md
```

### Descrição dos arquivos

**data/**

- `movimentos.csv`: contém 91 movimentações, incluindo posições de abertura e fechamento, aportes, resgates e tarifas.
- `gabarito_mensal.csv`: contém 36 registros, correspondentes aos 12 meses dos três perfis.
- `frases_automaticas.csv`: reúne frases explicativas e os identificadores das linhas que sustentam essas explicações.

**docs/**

- `dicionario_colunas.md`: descreve as colunas e as convenções de cálculo.
- `matriz_acesso.md`: apresenta a matriz de acesso dos perfis investidor, assessor e gestor.
- `testes.md`: documenta os testes e procedimentos de validação.

**extratos/**

Contém os três extratos fictícios em PDF utilizados como materiais demonstrativos.

**tests/**

- `validar.py`: script Python para conferir a consistência dos dados e executar testes de validação.

## Regra de reconciliação financeira

Para cada mês e perfil, a regra utilizada é:

**Valor de abertura + aportes − resgates + resultado líquido = valor de fechamento**

O resultado líquido é decomposto em:

**Efeito do ativo + efeito cambial − tarifas = resultado líquido**

Essa separação permite distinguir o dinheiro efetivamente movimentado pelo investidor do resultado produzido pelos investimentos e pelos efeitos cambiais.

## Testes de validação

O projeto inclui um script Python para verificar a consistência dos dados demonstrativos.

São 11 verificações, incluindo:

1. Quantidade de registros no gabarito mensal.
2. Reconciliação dos saldos.
3. Composição do resultado líquido.
4. Correspondência entre gabarito e movimentações.
5. Existência de meses sem movimentações.
6. Identificação de meses com resultados negativos.
7. Unicidade dos identificadores.
8. Distinção entre aportes e ganhos de investimento.
9. Detecção de movimentações ausentes.
10. Detecção de movimentações duplicadas.
11. Verificação de ausência de duplicações no arquivo original.

### Resultado da validação

**11 de 11 testes aprovados na execução local.**

```text
RESULTADO: 11 / 11 testes passaram
```

### Como executar

É necessário ter Python 3 instalado.

A partir da raiz do repositório, execute:

```bash
cd contae
python3 tests/validar.py
```

O script apresenta o resultado individual de cada teste e um resumo final da quantidade de verificações aprovadas.

## Limitações do protótipo

- Os dados utilizados são fictícios e servem exclusivamente para demonstração.
- O protótipo publicado no Canva não realiza processamento real de arquivos PDF.
- Não há autenticação real nem controle de permissões de produção.
- Não há integração efetiva com instituições financeiras.
- A PTAX, quando exibida, é uma cotação oficial de referência, não uma cotação de mercado em tempo real.
- A assistente Lina explica os dados disponíveis, não recomenda investimentos e não deve inventar valores quando não houver informações suficientes.

## Objetivo

Demonstrar como informações financeiras complexas podem ser organizadas, conferidas e traduzidas em explicações mais compreensíveis, promovendo transparência e autonomia para o investidor.

---

**CONTAÊ — Seu patrimônio explicado, não apenas apresentado.**

*Projeto desenvolvido para o desafio Hacklab Glina — Extrato que qualquer um entende.*
