from fastapi import FastAPI, status, HTTPException, Header, Depends
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from enum import Enum
import logging
from dotenv import load_dotenv
import os
from groq import Groq

load_dotenv()

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger("fastapi")

API_TOKEN = os.getenv("API_TOKEN", "123")
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

logger.info("Mensagem inoformativa")
logger.error("Mensagem de erro")
logger.warning("Mensagem de aviso")
logger.critical("Mensagem crítica")

def commom_api_token(api_token: str):
    
    logger.info(f"Verificando token de autenticação: {api_token}")
    
    if api_token != API_TOKEN:
        logger.error(f"Token inválido: {api_token}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail="Token inválido"
        )
        
    logger.info(f"Token válido: {api_token}")
    return {"api_token": api_token}

app = FastAPI(
    title="API da aula 2",
    summary="API desenvolvida na disciplina de Construção de APIs para IA",
    version="1.0.0",
    contact={
        "name": "Marco Antonio de Souza",
        "url": "https://github.com/souzamasito",
        "email": "desouza.mas@outlook.com",
    },
    license_info={
        "name": "Apache 2.0",
        "url": "https://www.apache.org/licenses/LICENSE-2.0.html",
    },
    dependencies=[Depends(commom_api_token)]
)

#Redireciona a raiz para a documentação
#(add_route não aplica as dependencies globais, então não exige o api_token)
def redirecionar_para_docs(request):
    return RedirectResponse(url="/docs")

app.add_route("/", redirecionar_para_docs, include_in_schema=False)

class Numeros(BaseModel):
    numero1: int
    numero2: int

class Resultado(BaseModel):
    resultado: int
    
class TipoOperacao(str, Enum):
    soma = "soma"
    divisao = "divisao"
    multiplicacao = "multiplicacao"
    subtracao = "subtracao"

class HistoriaInput(BaseModel):
    tema: str

class HistoriaOutput(BaseModel):
    historia: str
    

@app.get("/teste")
def read_root():
    return {"mensagem": "Hello World!"}

#soma - formato 1
@app.post("/soma/v1/{numero1}/{numero2}", 
         response_model=Resultado,
         summary="Soma de dois números",
         description="Realiza a soma dedois números inteiros passados como parâmetros na URL",
         tags= ["Operações Matemáticas"],
         status_code=status.HTTP_200_OK,
         deprecated=True,
        )
def soma(numero1: int, numero2: int):
    
    logger.info(f"Somando {numero1} + {numero2}")
    
    total = numero1 + numero2
    
    logger.info(f"Resultado da soma: {total}")
    
    return {"resultado": total}

#soma - formato 2 (query parameters)
@app.post("/soma/v2", 
         summary="Soma de dois números (query parameters)",
         description="Realiza a soma de dois números inteiros passados como query parameters",
         tags=["Operações Matemáticas"],
         status_code=status.HTTP_200_OK,
         )
def soma_formato2(numero1: int, numero2: int) -> Resultado:
    
    logger.info(f"Somando {numero1} + {numero2}")
    
    total = numero1 + numero2
    
    logger.info(f"Resultado da soma: {total}")
    
    return {"resultado": total}

#soma - formato 3 - Passando o número 1 e 2 no corpo da requisição
@app.post("/soma/v3", 
          response_model=Resultado,
          summary="Soma de dois números (corpo da requisição)",
          description="Realiza a soma de dois números inteiros passados no corpo da requisição",
          tags=["Operações Matemáticas"],
          status_code=status.HTTP_200_OK,
          )
def soma_formato3(numeros: Numeros):
    
    logger.info(f"Somando {numeros.numero1} + {numeros.numero2}")
    
    total = numeros.numero1 + numeros.numero2
    
    logger.info(f"Resultado da soma: {total}")
    
    return {"resultado": total}

@app.post("/divisao/v1",
          response_model=Resultado,
          summary="Divisão de dois números",
          description="Realiza a divisão de dois números inteiros passados no corpo da requisição",
          tags=["Operações Matemáticas"],
          status_code=status.HTTP_200_OK,
          )
def divisao(numeros: Numeros):
    
    logger.info(f"Dividindo {numeros.numero1} / {numeros.numero2}")
    
    if numeros.numero2 == 0:
        
        logger.error("Tentativa de divisão por zero")
        
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Divisão por zero não é permitida")
    
    logger.info(f"Resultado da divisão: {numeros.numero1 / numeros.numero2}")
    
    return {"resultado": numeros.numero1 / numeros.numero2}

@app.post("/operacao_matematica/v1", 
            response_model=Resultado,
            summary="Operação matemática entre dois números",
            description="Realiza a operação matemática entre dois números inteiros passados no corpo da requisição",
            tags=["Operações Matemáticas"],
            status_code=status.HTTP_200_OK,
            )
def operacao_matematica(numeros: Numeros, operacao: TipoOperacao):
   
    logger.info(f"Realizando operação {operacao} entre {numeros.numero1} e {numeros.numero2}")
    
    if operacao == TipoOperacao.soma:
        resultado = numeros.numero1 + numeros.numero2
        
        logger.info(f"Resultado da soma: {resultado}")
    
    elif operacao == TipoOperacao.divisao:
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

@app.post("/gerar_historia/v1", tags=["IA"], status_code=status.HTTP_200_OK, response_model=HistoriaOutput)
def gerar_historia(historia: HistoriaInput):
    
    logger.info(f"Gerando história com o tema: {historia.tema}")
    
    #montar o prompt
    prompt = f"Escreva uma história com o tema: {historia.tema}"
    
    #Fazer requisição para a IA (GROQ) gerar a história
    logger.info(f"Prompt gerado: {prompt}")
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        model="openai/gpt-oss-20b",
    )
    logger.info("Prompt executado com sucesso no GROQ")
    
    #Pegar a resposta do GROQ (a história gerada)
    #Retornar a história gerada
    historia = chat_completion.choices[0].message.content
    logger.info(f"História gerada (primeiros 50 caracteres): {historia[:50]}")
    
    return {"historia": historia}
    