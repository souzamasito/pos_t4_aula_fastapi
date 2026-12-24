# pos_t4_aula_fastapi

API de operações matemáticas feita com FastAPI, da disciplina Construção de APIs para IA.

## Pré-requisitos

- **Python 3.14** ou mais recente
- **[uv](https://docs.astral.sh/uv/)** (recomendado) ou `pip`

Para instalar o `uv`:

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## 1. Clonar o projeto

```bash
git clone https://github.com/souzamasito/pos_t4_aula_fastapi.git
cd pos_t4_aula_fastapi
```

## 2. Instalar as bibliotecas

### Com uv (recomendado)

```bash
uv sync
```

Esse comando cria o ambiente virtual `.venv` e instala as versões fixadas no `uv.lock`.

### Com pip

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install "fastapi[standard]"
```

## 3. Executar a aplicação

```bash
# com uv
uv run fastapi dev main.py

# com pip (com o .venv ativo)
fastapi dev main.py
```

A API sobe em **http://127.0.0.1:8000** e recarrega sozinha quando o código muda.

| O quê                | Endereço                    |
| -------------------- | --------------------------- |
| Documentação Swagger | http://127.0.0.1:8000/docs  |
| Documentação ReDoc   | http://127.0.0.1:8000/redoc |

Para parar o servidor, use `Ctrl + C`.

## 4. Testar

Todos os endpoints pedem o token no query parameter `api_token`. O token local é `123`.

```bash
curl -X POST "http://127.0.0.1:8000/soma/v3?api_token=123" \
  -H "Content-Type: application/json" \
  -d '{"numero1": 2, "numero2": 3}'
# {"resultado":5}
```

No Swagger (`/docs`), preencha o campo `api_token` em cada requisição.

## Erros comuns

| Erro                                              | Causa                                       | Solução                                                        |
| ------------------------------------------------- | ------------------------------------------- | -------------------------------------------------------------- |
| `401 {"detail":"Token inválido"}`                 | `api_token` errado                          | Envie `?api_token=123`                                         |
| `422 Unprocessable Content`                       | `api_token` ausente, ou número ausente/com tipo errado | Envie `api_token` e os números `numero1` e `numero2` como inteiros |
| `400 {"detail":"Divisão por zero não é permitida"}` | `numero2 = 0` em `/divisao/v1`            | Use um divisor diferente de zero                               |
| `command not found: fastapi`                      | Ambiente virtual não ativado                | Rode `source .venv/bin/activate` ou use `uv run fastapi dev main.py` |
| `requires-python >=3.14`                          | Versão do Python abaixo da exigida          | Instale o Python 3.14 (`uv python install 3.14`)               |
| `Address already in use`                          | A porta 8000 já está em uso                 | Rode em outra porta: `fastapi dev main.py --port 8001`         |
