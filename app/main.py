"""Ponto de entrada da API.

Carrega as variáveis de ambiente do ``.env``, cria a aplicação FastAPI com
autenticação global por token e registra os routers de IA (``/ia``) e de
operações matemáticas (``/operacoes``).
"""

from dotenv import load_dotenv
from fastapi import Depends, FastAPI
from fastapi.responses import RedirectResponse

from app.routers import llm_router, operacoes_router
from app.utils import commom_api_token

load_dotenv()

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
    dependencies=[Depends(commom_api_token)],
)


# Redireciona a raiz para a documentação
# (add_route não aplica as dependencies globais, então não exige o api_token)
def redirecionar_para_docs(request):
    """Redireciona a raiz da API para a documentação Swagger.

    Args:
        request: Requisição recebida. Não é usada, mas é exigida pelo
            ``add_route``.

    Returns:
        Resposta de redirecionamento para ``/docs``.
    """
    return RedirectResponse(url="/docs")


app.add_route("/", redirecionar_para_docs, include_in_schema=False)

app.include_router(llm_router.router, tags=["IA"], prefix="/ia")
app.include_router(operacoes_router.router, tags=["Operações Matemáticas"], prefix="/operacoes")
