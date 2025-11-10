"""
PEP8 - Python Enhancement Proposals

São propostas de melhorias para a linguagem python

The Zen of Python

import this

A ideia do PEP8 é que possamos escrever códigos python de forma pythônica

[1] - Utilizar Camel Case para nomes de classes
class Calculadora:
    pass


class CalculadoraCientifica:
    pass

[2] - Utilize nomes em minúsculos, separados por underline para funções ou variáveis
def soma():
    pass


def soma_dois():
    pass

numero = 4

numero_impar=5

[3] - utilize 4 espaços para indentação(NÃO USAR TAB)
if 'a' in 'banana':
    print("Tem")

[4] - Dua linhas em branco entre classes
class Calculadora:
    pass


class CalculadoraCientifica:
    pass

[5] - imports devem ser feitos em linhas separadas
#imports devem ser colocados no topo do arquivo
#caso tenham muitos imports do mesmo pacote, recomenda-se fazer:
from types import(
    StringType,
    ListType,
    TupleType,
    DictType
    )

"""