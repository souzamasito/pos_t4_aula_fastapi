# pos_t4_aula_fastapi

API feita com FastAPI, da disciplina Construção de APIs para IA. Tem endpoints de operações matemáticas e um endpoint que gera histórias com IA, usando a [Groq](https://groq.com/).

## Pré-requisitos

- **Python 3.14** ou mais recente
- **[uv](https://docs.astral.sh/uv/)** (recomendado) ou `pip`
- **Chave de API da Groq**, criada em [console.groq.com/keys](https://console.groq.com/keys)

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
pip install "fastapi[standard]" groq
```

## 3. Configurar o `.env`

Copie o arquivo de exemplo:

```bash
cp .env.example .env             # Windows: copy .env.example .env
```

Preencha as variáveis no `.env`:

```env
GROQ_API_KEY=sua_chave_da_groq
API_TOKEN=123
```

| Variável       | Obrigatória | Para que serve                                                                      |
| -------------- | ----------- | ----------------------------------------------------------------------------------- |
| `GROQ_API_KEY` | Só para IA  | Chave usada para gerar as histórias. Sem ela, a API inicia e as operações matemáticas funcionam, mas `/ia/gerar_historia/v1` retorna erro 500 |
| `API_TOKEN`    | Não         | Token exigido nos endpoints. Se a variável não existir, o valor é `123`             |

Não deixe `API_TOKEN=` em branco: o token passa a ser vazio, e não `123`. Para usar o padrão, apague a linha.

O `.env` está no `.gitignore`. Não envie esse arquivo para o repositório, porque ele contém a sua chave. Depois de alterá-lo, reinicie o servidor.

## 4. Executar a aplicação

```bash
# com uv
uv run fastapi dev

# com pip (com o .venv ativo)
fastapi dev
```

A API sobe em **http://127.0.0.1:8000** e recarrega sozinha quando o código muda.

| O quê                | Endereço                    |
| -------------------- | --------------------------- |
| Documentação Swagger | http://127.0.0.1:8000/docs  |
| Documentação ReDoc   | http://127.0.0.1:8000/redoc |

A raiz (http://127.0.0.1:8000) redireciona para o Swagger. Essas páginas não pedem token.

Para parar o servidor, use `Ctrl + C`.

## 5. Testar

| Endpoint                                     | O que faz                        | Entrada                                               |
| -------------------------------------------- | -------------------------------- | ----------------------------------------------------- |
| `POST /operacoes/soma/v1/{numero1}/{numero2}` | Soma (obsoleto)                 | Números na URL                                        |
| `POST /operacoes/soma/v2`                    | Soma                             | `numero1` e `numero2` como query parameters           |
| `POST /operacoes/soma/v3`                    | Soma                             | `numero1` e `numero2` no corpo                        |
| `POST /operacoes/divisao/v1`                 | Divisão                          | `numero1` e `numero2` no corpo                        |
| `POST /operacoes/operacao_matematica/v1`     | Operação escolhida em `operacao` | `operacao` como query parameter e os números no corpo |
| `POST /ia/gerar_historia/v1`                 | Gera uma história com IA         | `tema` no corpo                                       |

Todos esses endpoints pedem o token no query parameter `api_token`, com o valor de `API_TOKEN` definido no `.env`. Os exemplos abaixo usam `123`.

### Operações matemáticas

```bash
curl -X POST "http://127.0.0.1:8000/operacoes/soma/v3?api_token=123" \
  -H "Content-Type: application/json" \
  -d '{"numero1": 2, "numero2": 3}'
# {"resultado":5}
```

Em `operacao_matematica`, `operacao` aceita `soma`, `subtracao`, `multiplicacao` ou `divisao`:

```bash
curl -X POST "http://127.0.0.1:8000/operacoes/operacao_matematica/v1?operacao=multiplicacao&api_token=123" \
  -H "Content-Type: application/json" \
  -d '{"numero1": 2, "numero2": 3}'
# {"resultado":6}
```

### Gerar história

`POST /ia/gerar_historia/v1` recebe um `tema` e devolve uma história escrita pelo modelo `openai/gpt-oss-20b`, executado na Groq. Esse endpoint precisa de internet e de uma `GROQ_API_KEY` válida.

```bash
curl -X POST "http://127.0.0.1:8000/ia/gerar_historia/v1?api_token=123" \
  -H "Content-Type: application/json" \
  -d '{"tema": "um robô que aprende a cozinhar"}'
# {"historia":"..."}
```

### Pelo Swagger

No Swagger (`/docs`), preencha o campo `api_token` em cada requisição.

## Estrutura do projeto

```text
app/
├── main.py                  # Cria a aplicação e registra os routers
├── models.py                # Modelos de entrada e saída
├── utils.py                 # Logging, validação do token e chamada à Groq
├── routers/
│   ├── llm_router.py        # Endpoints de IA (/ia)
│   └── operacoes_router.py  # Operações matemáticas (/operacoes)
└── docs/
    └── padroes_de_desenvolvimento.md
```

O `pyproject.toml` indica ao `fastapi dev` onde está a aplicação (`app.main:app`), por isso o comando dispensa o caminho do arquivo. Execute-o na raiz do projeto.

## Desenvolvimento

Para contribuir, siga os [padrões de desenvolvimento](app/docs/padroes_de_desenvolvimento.md), que tratam de branches, commits e Pull Requests. Antes de cada commit, verifique e formate o código:

```bash
uv run ruff check --fix .
uv run ruff format .
```

## Erros comuns

| Erro                                              | Causa                                       | Solução                                                        |
| ------------------------------------------------- | ------------------------------------------- | -------------------------------------------------------------- |
| `401 {"detail":"Token inválido"}`                 | `api_token` errado                          | Envie o mesmo valor de `API_TOKEN` do `.env`                   |
| `422 Unprocessable Content`                       | `api_token` ausente, ou campo ausente/com valor inválido | Envie `api_token` e os campos do endpoint: `numero1` e `numero2` como inteiros, `operacao` com um dos valores aceitos, ou `tema` como texto |
| `400 {"detail":"Divisão por zero não é permitida"}` | `numero2 = 0` em uma divisão              | Use um divisor diferente de zero                               |
| `GroqError: The api_key client option must be set` no terminal, ao gerar história | `GROQ_API_KEY` não definida     | Crie o `.env` e preencha a chave (passo 3)                     |
| `500 Internal Server Error` em `/ia/gerar_historia/v1` | `GROQ_API_KEY` vazia ou inválida, ou falha de conexão com a Groq | Confira a chave no `.env`, reinicie o servidor e veja o erro no terminal |
| `command not found: fastapi`                      | Ambiente virtual não ativado                | Rode `source .venv/bin/activate` ou use `uv run fastapi dev` |
| `requires-python >=3.14`                          | Versão do Python abaixo da exigida          | Instale o Python 3.14 (`uv python install 3.14`)               |
| `Address already in use`                          | A porta 8000 já está em uso                 | Rode em outra porta: `fastapi dev --port 8001`         |
