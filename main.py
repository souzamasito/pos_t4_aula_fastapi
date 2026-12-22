from fastapi import FastAPI, status
from pydantic import BaseModel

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
)

class Numeros(BaseModel):
    numero1: int
    numero2: int

class Resultado(BaseModel):
    resultado: int
    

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
         deprecated=True)
def soma(numero1: int, numero2: int):
    total = numero1 + numero2
    return {"resultado": total}

#soma - formato 2 (query parameters)
@app.post("/soma/v2", 
         summary="Soma de dois números (query parameters)",
         description="Realiza a soma de dois números inteiros passados como query parameters",
         tags=["Operações Matemáticas"],
         status_code=status.HTTP_200_OK)
def soma_formato2(numero1: int, numero2: int) -> Resultado:
    total = numero1 + numero2
    return {"resultado": total}

#soma - formato 3 - Passando o número 1 e 2 no corpo da requisição
@app.post("/soma/v3", 
          response_model=Resultado,
          summary="Soma de dois números (corpo da requisição)",
          description="Realiza a soma de dois números inteiros passados no corpo da requisição",
          tags=["Operações Matemáticas"],
          status_code=status.HTTP_200_OK)
def soma_formato3(numeros: Numeros):
    total = numeros.numero1 + numeros.numero2
    return {"resultado": total}


