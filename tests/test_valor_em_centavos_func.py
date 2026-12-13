from datetime import date

import pytest

from febraban_barcode import constants as c
from febraban_barcode import (
    decode_codigo_de_barras,
    gerar_numeracao_codigo_de_barras,
)
from febraban_barcode.retorno import registro_G, registro_Z


def gerar(valor):
    return gerar_numeracao_codigo_de_barras(
        produto=c.PRODUTO_ARRECADACAO,
        segmento=c.SEGMENTO_TELECOMUNICACOES,
        codigo_moeda=c.MODULO10_VALOR_EFETIVO,
        valor=valor,
        id_empresa_orgao='1042',
        vencimento=date(2023, 12, 31),
        dados_campo_livre='54321',
    )


@pytest.mark.parametrize('valor', [0.29, 1.13, 10.99, 19.99, 1234.56])
def test_codigo_de_barras_mantem_os_centavos(valor):
    dados = decode_codigo_de_barras(gerar(valor), as_dict=True)
    assert dados['valor_efetivo_referencia'] == valor
    assert dados['valido'] is True


def test_todos_os_centavos_ate_mil_reais():
    erros = [
        centavos
        for centavos in range(1, 100_001)
        if gerar(centavos / 100)[4:15] != str(centavos).zfill(11)
    ]
    assert erros == []


def test_registro_g_mantem_os_centavos():
    registro = registro_G(
        codigo_banco='001',
        agencia='1234',
        conta='12345',
        conta_digito='6',
        data_pagamento='20240101',
        data_credito='20240102',
        codigo_de_barras_44=gerar(19.99),
        valor_recebido=19.99,
        valor_tarifa=0.29,
        nsr=1,
        forma_arrecadacao=c.ARRECADACAO_INTERNET_COM_FATURA,
        forma_pagamento=c.PAGAMENTO_DINHEIRO,
    )
    assert registro[81:93] == '000000001999'
    assert registro[93:100] == '0000029'


def test_registro_z_mantem_os_centavos():
    registro = registro_Z(total_registros=3, valor_total_registros=19.99)
    assert registro[7:24] == '00000000000001999'
