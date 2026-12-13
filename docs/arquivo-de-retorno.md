# Arquivo de retorno

O banco envia à empresa um arquivo de retorno com os pagamentos recebidos. Cada linha é um registro de 150 posições:

| Registro | Conteúdo |
|---|---|
| A | Cabeçalho, com os dados do convênio e do banco |
| G | Um pagamento identificado por código de barras |
| Z | Fechamento, com a quantidade de registros e o valor total |

O módulo `febraban_barcode.retorno` monta esses registros. Ele não lê arquivos recebidos do banco.

!!! warning "Segue a versão 5 do layout"
    O registro A grava a versão `05` por padrão, e as formas de arrecadação criadas depois são recusadas, como cartão e PIX (`8`, `9`, `h`, `i` e `l`). O layout atual usa `07` nesse campo.

## Exemplo

```python
from febraban_barcode.constants import (
    ARRECADACAO_INTERNET_COM_FATURA,
    PAGAMENTO_DINHEIRO,
)
from febraban_barcode.retorno import registro_A, registro_G, registro_Z

linhas = [
    registro_A(
        codigo_convenio='123',
        nome_empresa='EMPRESA EXEMPLO',
        codigo_banco='001',
        nome_banco='BANCO EXEMPLO',
        data_geracao='20240102',
        nsa='1',
    ),
    registro_G(
        codigo_banco='001',
        agencia='1234',
        conta='12345',
        conta_digito='6',
        data_pagamento='20240101',
        data_credito='20240102',
        codigo_de_barras_44='84670000000109910422023123100000000000054321',
        valor_recebido=10.99,
        valor_tarifa=0.29,
        nsr=1,
        forma_arrecadacao=ARRECADACAO_INTERNET_COM_FATURA,
        forma_pagamento=PAGAMENTO_DINHEIRO,
    ),
    registro_Z(total_registros=3, valor_total_registros=10.99),
]
print([len(linha) for linha in linhas])
# [150, 150, 150]

with open('retorno.txt', 'w') as arquivo:
    arquivo.write('\n'.join(linhas))
```

O total de registros inclui o cabeçalho e o fechamento. As datas usam o formato `AAAAMMDD`, e os valores precisam ser `float`.

## Funções

::: febraban_barcode.retorno
