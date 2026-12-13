# Febraban Barcode

[![Documentation Status](https://readthedocs.org/projects/febraban-barcode/badge/?version=stable&style=flat-square)](https://febraban-barcode.readthedocs.io/pt_BR/stable/?badge=stable)
![Codecov](https://img.shields.io/codecov/c/github/WilliamSampaio/febraban-barcode?style=flat-square&logo=codecov&labelColor=white)
![PyPI - Version](https://img.shields.io/pypi/v/febraban-barcode?logo=semver&style=flat-square)
![PyPI - Python Version](https://img.shields.io/pypi/pyversions/febraban-barcode?logo=python&logoColor=yellow&labelColor=blue&color=yellow&style=flat-square)
![PyPI - Downloads](https://img.shields.io/pypi/dm/febraban-barcode?logo=pypi&logoColor=gold&style=flat-square)
![GitHub License](https://img.shields.io/github/license/WilliamSampaio/febraban-barcode?logo=github&style=flat-square)

Biblioteca Python para gerar e ler códigos de barras de arrecadação no padrão Febraban: numeração, linha digitável com dígitos verificadores e imagem em PNG ou SVG.

A arrecadação de tributos/taxas estaduais e municipais e contas de concessionárias de serviços públicos com código de barras segue as especificações técnicas definidas pela Febraban - Federação Brasileira de Bancos. A versão atual do layout é a 8, em vigor desde 01/06/2026.

O código de barras segue a versão 7. A versão 8 mantém a mesma estrutura e esclarece que o CNPJ alfanumérico não pode ser usado para identificar a empresa.

[Layouts da Febraban](https://portal.febraban.org.br/pagina/3425/33/pt-br/layout-febraban): procure por "Layout Padrão de Arrecadação/Recebimento com Utilização do Código de Barras".

Com este pacote é possível:

* Gerar a numeração do código de barras
* Gerar a linha digitável com os dígitos verificadores de cada bloco
* Calcular os dígitos verificadores módulo 10
* Calcular os dígitos verificadores módulo 11
* Gerar imagem do código de barras em PNG
* Gerar imagem do código de barras em SVG
* Gerar imagem em base64 PNG para uso em HTML
* Gerar imagem em base64 SVG para uso em HTML
* Ler e validar códigos de barras e linhas digitáveis
* Montar os registros A, G e Z do arquivo de retorno, na versão 5 do layout. Não lê arquivos do banco nem aceita cartão ou PIX como forma de arrecadação

## Quando usar

Use para guias de **arrecadação**: tributos, taxas e contas de concessionárias, como água, luz e telefone. São os códigos que começam com 8.

**Não serve para boleto bancário de cobrança**, que segue outro layout.

## Instalação

```bash
pip install febraban_barcode
```

Requer Python 3.11 ou mais novo.

## Utilização

```python
from datetime import date

from febraban_barcode import calcular_dac, gerar_numeracao_codigo_de_barras
from febraban_barcode.constants import (
    MODULO10_VALOR_EFETIVO,
    PRODUTO_ARRECADACAO,
    SEGMENTO_TELECOMUNICACOES,
)
from febraban_barcode.image import image_png

# Gera o código de barras
codigo_de_barras = gerar_numeracao_codigo_de_barras(
    produto=PRODUTO_ARRECADACAO,
    segmento=SEGMENTO_TELECOMUNICACOES,
    codigo_moeda=MODULO10_VALOR_EFETIVO,
    valor=10.99,
    id_empresa_orgao='1042',  # troque pelo código da sua empresa ou órgão
    vencimento=date(2023, 12, 31),
    dados_campo_livre='54321',
)
print(codigo_de_barras)
# 84670000000109910422023123100000000000054321

# Gera a linha digitável
linha_digitavel = calcular_dac(codigo_de_barras)
print(linha_digitavel)
# 84670000000 9   10991042202 0   31231000000 4   00000054321 5

# Gera a imagem em PNG
image_png('codigo_de_barras.png', codigo_de_barras, linha_digitavel)
```

### Outros usos

Os exemplos abaixo continuam o código anterior.

Ler e validar um código de barras ou uma linha digitável:

```python
from febraban_barcode import decode_codigo_de_barras

dados = decode_codigo_de_barras(linha_digitavel, as_dict=True)
print(dados['valido'], dados['valor_efetivo_referencia'], dados['vencimento'])
# True 10.99 2023-12-31
```

Gerar a imagem em SVG, ou em base64 para usar em HTML:

```python
from febraban_barcode.base64 import base64_png, base64_svg, html_base64_img
from febraban_barcode.image import image_svg

image_svg('codigo_de_barras.svg', codigo_de_barras, linha_digitavel)

html_base64_img('png.html', base64_png(codigo_de_barras, linha_digitavel))
html_base64_img('svg.html', base64_svg(codigo_de_barras, linha_digitavel))
```

Calcular só os dígitos verificadores:

```python
from febraban_barcode.functions import calc_dac_modulo10, calc_dac_modulo11

print(calc_dac_modulo10('01230067896'))  # 3
print(calc_dac_modulo11('01230067896'))  # 0
```

## Documentação e ajuda

* [Referência das funções](https://febraban-barcode.readthedocs.io/pt-br/stable/referencia/) e [arquivo de retorno](https://febraban-barcode.readthedocs.io/pt-br/stable/arquivo-de-retorno/)
* [Versões e mudanças](https://github.com/WilliamSampaio/febraban-barcode/releases)
* [Dúvidas e erros](https://github.com/WilliamSampaio/febraban-barcode/issues): informe a versão do pacote, os parâmetros usados e o resultado esperado. Não inclua dados reais de clientes
* [Relatar uma vulnerabilidade em privado](https://github.com/WilliamSampaio/febraban-barcode/security/advisories/new)
* [Como contribuir](https://github.com/WilliamSampaio/febraban-barcode/blob/master/CONTRIBUTING.md)

## Licença

[MIT](https://github.com/WilliamSampaio/febraban-barcode/blob/master/LICENSE)
