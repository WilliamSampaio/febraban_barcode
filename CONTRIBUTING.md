# Como contribuir

Relatos de erro, sugestões e pull requests são bem-vindos.

## Preparar o ambiente

Você precisa do Python 3.11 ou mais novo e do [Poetry](https://python-poetry.org).

```bash
git clone https://github.com/WilliamSampaio/febraban-barcode
cd febraban-barcode
poetry install --without doc
poetry run task test
```

## Antes de abrir um pull request

1. Se mudar um cálculo, inclua um teste e cite a página do [layout da Febraban](https://portal.febraban.org.br/pagina/3425/33/pt-br/layout-febraban).
2. Formate o código com `poetry run task lint`.
3. Rode `poetry run task test`. O GitHub repete os testes do Python 3.11 ao 3.15.

`README.md` e `docs/index.md` têm o mesmo texto: ao mudar um, copie para o outro.

## Ver a documentação

```bash
poetry install --with doc
poetry run task docs
```

Abra o endereço que aparecer no terminal.

## Relatar um erro

Abra uma [issue](https://github.com/WilliamSampaio/febraban-barcode/issues) com a versão do pacote, os parâmetros usados, o resultado obtido e o esperado. Não inclua dados reais de clientes.

Para vulnerabilidades, use o [relato privado](https://github.com/WilliamSampaio/febraban-barcode/security/advisories/new).
