"""Funções compartilhadas: logging, autenticação e acesso à IA da Groq."""

import logging
import os

from fastapi import HTTPException, status
from groq import Groq


def get_logger():
    """Configura o logging da aplicação e retorna o logger.

    Returns:
        Logger ``fastapi``, com nível ``INFO`` na configuração raiz.
    """
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
    )
    
    logger = logging.getLogger("fastapi")
    
    return logger

def commom_api_token(api_token: str):
    """Valida o token de autenticação da API.

    Usada como dependência global do FastAPI, recebe o token pelo query
    parameter ``api_token`` e o compara com a variável de ambiente
    ``API_TOKEN`` (``123`` se ela não estiver definida).

    Args:
        api_token: Token enviado na requisição.

    Returns:
        Dicionário com o token validado, na chave ``api_token``.

    Raises:
        HTTPException: Erro 401 se o token for inválido.
    """
    
    API_TOKEN = os.getenv("API_TOKEN", "123")
    
    logger = get_logger()

    logger.info(f"Verificando token de autenticação: {api_token}")

    if api_token != API_TOKEN:
        logger.error(f"Token inválido: {api_token}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Token inválido"
        )

    logger.info(f"Token válido: {api_token}")
    return {"api_token": api_token}

def execute_prompt(prompt: str, model: str = "openai/gpt-oss-20b"):
    """Envia um prompt para um modelo da Groq e retorna a resposta.

    Usa a chave definida na variável de ambiente ``GROQ_API_KEY``.

    Args:
        prompt: Texto enviado ao modelo como mensagem do usuário.
        model: Identificador do modelo na Groq.

    Returns:
        Texto da resposta gerada pelo modelo.

    Raises:
        groq.GroqError: Se a chave não estiver definida ou se a chamada à
            Groq falhar.
    """
     
    logger = get_logger()
    
     # Fazer requisição para a IA (GROQ) gerar a história
    logger.info(f"Prompt gerado: {prompt}")
    client = Groq(
        api_key=os.getenv("GROQ_API_KEY"),
    )
        
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user", 
                "content": prompt
            }
        ],
        model=model,
    )
    logger.info("Prompt executado com sucesso no GROQ")

    # Pegar a resposta do GROQ 
    resultado = chat_completion.choices[0].message.content
    
    return resultado