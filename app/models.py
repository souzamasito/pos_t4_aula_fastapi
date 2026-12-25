"""Modelos de entrada e saída usados pelos endpoints da API."""

from enum import Enum

from pydantic import BaseModel


class Numeros(BaseModel):
    """Par de números inteiros usado nas operações matemáticas.

    Attributes:
        numero1: Primeiro número da operação.
        numero2: Segundo número da operação (o divisor, na divisão).
    """

    numero1: int
    numero2: int


class Resultado(BaseModel):
    """Resultado de uma operação matemática.

    Attributes:
        resultado: Valor calculado, inteiro ou decimal.
    """

    resultado: int | float


class TipoOperacao(str, Enum):
    """Operações matemáticas aceitas pela API."""

    soma = "soma"
    divisao = "divisao"
    multiplicacao = "multiplicacao"
    subtracao = "subtracao"


class HistoriaInput(BaseModel):
    """Dados de entrada para gerar uma história.

    Attributes:
        tema: Tema da história.
    """

    tema: str


class HistoriaOutput(BaseModel):
    """História gerada pela IA.

    Attributes:
        historia: Texto completo da história.
    """

    historia: str