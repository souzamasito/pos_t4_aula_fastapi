"""Endpoints de operações matemáticas entre dois números inteiros."""

from fastapi import APIRouter, HTTPException, status

from app.models import Numeros, Resultado, TipoOperacao
from app.utils import get_logger

router = APIRouter()

logger = get_logger()

# soma - formato 1
@router.post(
    "/soma/v1/{numero1}/{numero2}",
    response_model=Resultado,
    summary="Soma de dois números",
    description="Realiza a soma de dois números inteiros passados como parâmetros na URL",
    status_code=status.HTTP_200_OK,
    deprecated=True,
)
def soma(numero1: int, numero2: int):
    """Soma dois números recebidos na URL (path parameters).

    Versão obsoleta, marcada como ``deprecated`` na documentação da API.

    Args:
        numero1: Primeiro número da soma.
        numero2: Segundo número da soma.

    Returns:
        Dicionário com a chave ``resultado``, no formato de ``Resultado``.
    """

    logger.info(f"Somando {numero1} + {numero2}")

    total = numero1 + numero2

    logger.info(f"Resultado da soma: {total}")

    return {"resultado": total}


# soma - formato 2 (query parameters)
@router.post(
    "/soma/v2",
    summary="Soma de dois números (query parameters)",
    description="Realiza a soma de dois números inteiros passados como query parameters",
    status_code=status.HTTP_200_OK,
)
def soma_formato2(numero1: int, numero2: int) -> Resultado:
    """Soma dois números recebidos como query parameters.

    Args:
        numero1: Primeiro número da soma.
        numero2: Segundo número da soma.

    Returns:
        Dicionário com a chave ``resultado``, no formato de ``Resultado``.
    """

    logger.info(f"Somando {numero1} + {numero2}")

    total = numero1 + numero2

    logger.info(f"Resultado da soma: {total}")

    return {"resultado": total}


# soma - formato 3 - Passando o número 1 e 2 no corpo da requisição
@router.post(
    "/soma/v3",
    response_model=Resultado,
    summary="Soma de dois números (corpo da requisição)",
    description="Realiza a soma de dois números inteiros passados no corpo da requisição",
    status_code=status.HTTP_200_OK,
)
def soma_formato3(numeros: Numeros):
    """Soma dois números recebidos no corpo da requisição.

    Args:
        numeros: Corpo da requisição com os dois números inteiros.

    Returns:
        Dicionário com a chave ``resultado``, no formato de ``Resultado``.
    """

    logger.info(f"Somando {numeros.numero1} + {numeros.numero2}")

    total = numeros.numero1 + numeros.numero2

    logger.info(f"Resultado da soma: {total}")

    return {"resultado": total}


@router.post(
    "/divisao/v1",
    response_model=Resultado,
    summary="Divisão de dois números",
    description="Realiza a divisão de dois números inteiros passados no corpo da requisição",
    status_code=status.HTTP_200_OK,
)
def divisao(numeros: Numeros):
    """Divide o primeiro número pelo segundo.

    Args:
        numeros: Corpo da requisição com os dois números inteiros.

    Returns:
        Dicionário com a chave ``resultado``, no formato de ``Resultado``.

    Raises:
        HTTPException: Erro 400 se ``numero2`` for zero.
    """

    logger.info(f"Dividindo {numeros.numero1} / {numeros.numero2}")

    if numeros.numero2 == 0:
        logger.error("Tentativa de divisão por zero")

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Divisão por zero não é permitida",
        )

    logger.info(f"Resultado da divisão: {numeros.numero1 / numeros.numero2}")

    return {"resultado": numeros.numero1 / numeros.numero2}


@router.post(
    "/operacao_matematica/v1",
    response_model=Resultado,
    summary="Operação matemática entre dois números",
    description="Realiza a operação matemática entre dois números inteiros passados no corpo da requisição",
    status_code=status.HTTP_200_OK,
)
def operacao_matematica(numeros: Numeros, operacao: TipoOperacao):
    """Executa a operação matemática escolhida entre dois números.

    Args:
        numeros: Corpo da requisição com os dois números inteiros.
        operacao: Operação a executar, recebida como query parameter.

    Returns:
        Dicionário com a chave ``resultado``, no formato de ``Resultado``.

    Raises:
        HTTPException: Erro 400 em uma divisão com ``numero2`` igual a zero.
    """

    logger.info(
        f"Realizando operação {operacao} entre {numeros.numero1} e {numeros.numero2}"
    )

    if operacao == TipoOperacao.soma:
        resultado = numeros.numero1 + numeros.numero2

        logger.info(f"Resultado da soma: {resultado}")

    elif operacao == TipoOperacao.divisao:
        if numeros.numero2 == 0:
            logger.error("Tentativa de divisão por zero")

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Divisão por zero não é permitida",
            )

        resultado = numeros.numero1 / numeros.numero2

        logger.info(f"Resultado da divisão: {resultado}")

    elif operacao == TipoOperacao.multiplicacao:
        resultado = numeros.numero1 * numeros.numero2

        logger.info(f"Resultado da multiplicação: {resultado}")

    elif operacao == TipoOperacao.subtracao:
        resultado = numeros.numero1 - numeros.numero2

        logger.info(f"Resultado da subtração: {resultado}")

    logger.info(f"Resultado final da operação: {resultado}")

    return {"resultado": resultado}