# Padrões de desenvolvimento

Este guia reúne os padrões sugeridos para contribuir com o projeto: como nomear branches, escrever commits, verificar o código e abrir Pull Requests.

- [Fluxo resumido](#fluxo-resumido)
- [1. Branches](#1-branches)
- [2. Commits](#2-commits)
- [3. Pre-commit: formatação, estilo e verificação](#3-pre-commit-formatação-estilo-e-verificação)
- [4. Pull Request](#4-pull-request)
- [Referências](#referências)

## Fluxo resumido

1. Atualize a `main` e crie uma branch.
2. Faça commits pequenos, no padrão Conventional Commits.
3. Deixe o pre-commit formatar e verificar o código a cada commit.
4. Envie a branch e abra um Pull Request (PR).
5. Ajuste o que a revisão pedir, faça o merge e apague a branch.

```bash
git switch main
git pull
git switch -c feat/endpoint-potencia

# ...altere o código...

git add app/routers/operacoes_router.py
git commit -m "feat(operacoes): adiciona endpoint de potência"
git push -u origin feat/endpoint-potencia
```

## 1. Branches

A `main` deve estar sempre funcionando. Por isso, evite commits diretos nela: cada mudança começa em uma branch própria e entra por PR.

Use o formato `<tipo>/<descricao-curta>`:

| Prefixo     | Quando usar                               | Exemplo                       |
| ----------- | ----------------------------------------- | ----------------------------- |
| `feat/`     | Nova funcionalidade                       | `feat/endpoint-potencia`      |
| `fix/`      | Correção de erro                          | `fix/divisao-por-zero`        |
| `hotfix/`   | Correção urgente do que está em produção  | `hotfix/token-invalido`       |
| `docs/`     | Documentação                              | `docs/guia-de-commits`        |
| `refactor/` | Reorganização sem mudar o comportamento   | `refactor/separa-routers`     |
| `chore/`    | Manutenção e dependências                 | `chore/atualiza-fastapi`      |

Algumas equipes usam `feature/` e `bugfix/` no lugar de `feat/` e `fix/`. Aqui, os prefixos curtos repetem os tipos de commit.

**Dicas**

- Use letras minúsculas e hífens, sem espaços nem acentos.
- Trate um único assunto por branch.
- Se houver uma tarefa associada, inclua o número: `fix/42-divisao-por-zero`.
- Prefira branches de vida curta: quanto mais tempo abertas, maior a chance de conflito.
- Apague a branch depois do merge.

## 2. Commits

O [Conventional Commits](https://www.conventionalcommits.org/pt-br/v1.0.0/) é uma convenção para mensagens de commit. Ela deixa o histórico fácil de ler e permite que ferramentas gerem changelogs e versões automaticamente.

### Formato

```text
<tipo>[escopo opcional]: <descrição>

[corpo opcional]

[rodapé(s) opcional(is)]
```

- **Tipo:** a natureza da mudança, como `feat` ou `fix`.
- **Escopo:** a parte do código afetada, entre parênteses, como `feat(ia):`.
- **Descrição:** um resumo curto da mudança.
- **Corpo:** o contexto e o motivo, quando o resumo não basta.
- **Rodapé:** informações extras, como `Refs: #42` ou `BREAKING CHANGE: ...`.

Exemplo completo:

```text
fix(operacoes): impede divisão por zero

A divisão por zero gerava erro 500. Agora o endpoint
responde 400 com uma mensagem explicativa.

Refs: #42
```

### Tipos comuns

| Tipo       | Quando usar                                             | Exemplo                                              |
| ---------- | ------------------------------------------------------- | ---------------------------------------------------- |
| `feat`     | Nova funcionalidade                                     | `feat(ia): adiciona endpoint de gerar história`      |
| `fix`      | Correção de erro                                        | `fix(operacoes): impede divisão por zero`            |
| `docs`     | Apenas documentação                                     | `docs: explica a configuração do .env`               |
| `style`    | Formatação, sem mudar a lógica                          | `style: formata o código com ruff`                   |
| `refactor` | Reorganização que não corrige erro nem cria funcionalidade | `refactor: move endpoints para routers`           |
| `perf`     | Melhoria de desempenho                                  | `perf(ia): reutiliza o cliente da Groq`              |
| `test`     | Criação ou ajuste de testes                             | `test(operacoes): cobre divisão por zero`            |
| `build`    | Dependências e empacotamento                            | `build: atualiza o fastapi`                          |
| `ci`       | Integração contínua                                     | `ci: executa o ruff nos pull requests`               |
| `chore`    | Manutenção que não se encaixa nos demais                | `chore: atualiza o .gitignore`                       |
| `revert`   | Reversão de um commit anterior                          | `revert: remove o endpoint de potência`              |

A especificação define apenas `feat` e `fix`. Os demais são convenções muito usadas, e a equipe pode adotar outros.

### Mudanças incompatíveis e versionamento

Uma mudança que quebra o uso atual da API leva `!` antes dos dois-pontos, um rodapé `BREAKING CHANGE:` ou ambos:

```text
feat(operacoes)!: renomeia o campo "resultado" para "valor"

BREAKING CHANGE: clientes que leem "resultado" precisam passar a ler "valor".
```

Os commits se relacionam com o [versionamento semântico](https://semver.org/lang/pt-BR/) (`MAJOR.MINOR.PATCH`) assim:

| Commit                    | Parte da versão | Exemplo           |
| ------------------------- | --------------- | ----------------- |
| `fix`                     | PATCH           | `1.0.0` → `1.0.1` |
| `feat`                    | MINOR           | `1.0.0` → `1.1.0` |
| `!` ou `BREAKING CHANGE`  | MAJOR           | `1.0.0` → `2.0.0` |

### Dicas

- Faça uma mudança lógica por commit. Se a descrição precisa de "e", talvez sejam dois commits.
- Mantenha o mesmo estilo verbal em todas as mensagens. Neste guia: "adiciona", "corrige", "remove".
- Seja específico e procure manter a primeira linha com cerca de 50 a 72 caracteres.
- Confira o que será enviado com `git diff --staged`.
- Nunca inclua senhas, chaves ou o arquivo `.env`.

| Evite               | Prefira                                                 |
| ------------------- | ------------------------------------------------------- |
| `ajustes`           | `fix(ia): trata falha de conexão com a Groq`            |
| `edpoints de soma`  | `feat(operacoes): adiciona endpoints de soma`           |
| `atualiza README`   | `docs: adiciona instruções de instalação com uv`        |

## 3. Pre-commit: formatação, estilo e verificação

O [pre-commit](https://pre-commit.com/) executa verificações automáticas antes de cada commit. Se alguma falhar ou modificar arquivos, o commit é interrompido para você revisar.

| Etapa                 | O que faz                                                    | Ferramenta     |
| --------------------- | ------------------------------------------------------------ | -------------- |
| Formatação            | Padroniza espaços, aspas e quebras de linha                  | `ruff format`  |
| Estilo e verificação  | Aponta imports não usados, nomes indefinidos e outros problemas | `ruff check` |
| Arquivos em geral     | Valida YAML e TOML, detecta chaves privadas e arquivos grandes | `pre-commit-hooks` |

O [Ruff](https://docs.astral.sh/ruff/) já é dependência de desenvolvimento do projeto e pode ser usado sem o pre-commit:

```bash
uv run ruff check --fix .    # verifica e corrige o que for possível
uv run ruff format .         # formata o código
```

### Como configurar

O projeto ainda não tem o pre-commit configurado. Para adotá-lo:

**1.** Adicione a dependência de desenvolvimento:

```bash
uv add --dev pre-commit
```

**2.** Crie o arquivo `.pre-commit-config.yaml` na raiz do projeto:

```yaml
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v6.0.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-toml
      - id: check-merge-conflict
      - id: check-added-large-files
      - id: detect-private-key

  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.17.8
    hooks:
      - id: ruff-check
        args: [--fix]
      - id: ruff-format
```

O `ruff-check` com `--fix` vem antes do `ruff-format`, porque as correções podem gerar código que precisa ser formatado.

**3.** Ative os hooks. Cada pessoa faz isso uma vez, após clonar o projeto:

```bash
uv run pre-commit install
```

**4.** Execute em todos os arquivos na primeira vez:

```bash
uv run pre-commit run --all-files
```

Para atualizar as versões dos hooks, use `uv run pre-commit autoupdate`.

### Quando o commit for interrompido

1. Leia a mensagem do hook que falhou.
2. Corrija o problema ou revise a correção automática com `git diff`.
3. Adicione os arquivos novamente com `git add`.
4. Repita o `git commit`.

Evite pular as verificações com `git commit --no-verify`. O `detect-private-key` encontra chaves privadas, como as de SSH, mas não detecta chaves de API como a `GROQ_API_KEY`.

## 4. Pull Request

O PR apresenta uma mudança para revisão antes que ela entre na `main`.

### Antes de abrir

- [ ] A branch está atualizada com a `main`.
- [ ] A aplicação inicia e os endpoints alterados foram testados no Swagger (`/docs`).
- [ ] `ruff check` e `ruff format` passam sem pendências.
- [ ] A documentação foi atualizada, se necessário.
- [ ] Não há chaves, senhas ou arquivos `.env` nos commits.

### Título e descrição

O título pode seguir o mesmo padrão dos commits: `feat(operacoes): adiciona endpoint de potência`.

Modelo de descrição:

```markdown
## O que mudou
Adiciona o endpoint POST /operacoes/potencia/v1.

## Por quê
Faltava a operação de potência na API. Refs #42

## Como testar
1. Execute `uv run fastapi dev`
2. Envie `{"numero1": 2, "numero2": 3}` para o endpoint
3. O resultado esperado é `{"resultado": 8}`
```

Para que o GitHub preencha esse modelo em todo PR, salve-o em `.github/pull_request_template.md`.

### Revisão

**Quem abre o PR**

- Mantenha o PR pequeno e com um único objetivo.
- Abra como rascunho (*draft*) se ainda não estiver pronto.
- Responda aos comentários e envie os ajustes na mesma branch.

**Quem revisa**

- Concentre-se em lógica, segurança, casos extremos e clareza. A formatação fica com o Ruff.
- Comente o código, não a pessoa, e explique o motivo da sugestão.
- Diferencie o que impede o merge do que é apenas sugestão.

### Merge

Faça o merge depois da aprovação e com as verificações passando. Opções do GitHub:

| Opção                | Resultado na `main`                          | Quando usar                                  |
| -------------------- | -------------------------------------------- | -------------------------------------------- |
| **Squash and merge** | Um único commit por PR                       | PRs pequenos ou com muitos commits de ajuste |
| **Merge commit**     | Todos os commits, mais um commit de merge    | Quando o histórico da branch é relevante     |
| **Rebase and merge** | Todos os commits, em histórico linear        | Quando cada commit já está bem organizado    |

No squash, confira a mensagem final: é ela que ficará no histórico e precisa seguir o Conventional Commits.

Depois do merge, limpe o ambiente local:

```bash
git switch main
git pull
git branch -d feat/endpoint-potencia
```

Após um squash ou rebase, o Git pode não reconhecer a branch como mesclada. Confirme que o PR foi mesclado e use `git branch -D`.

Para reforçar o fluxo, é possível proteger a `main` nas configurações do repositório no GitHub, exigindo PR e aprovação antes do merge.

## Referências

**Documentação oficial**

- [Conventional Commits 1.0.0](https://www.conventionalcommits.org/pt-br/v1.0.0/)
- [Versionamento Semântico](https://semver.org/lang/pt-BR/)
- [pre-commit](https://pre-commit.com/)
- [Ruff: integrações](https://docs.astral.sh/ruff/integrations/)

**Artigos no Medium**

- [Padrões de Commits e Controle de Versão](https://medium.com/@felipemelozx/ipadr%C3%B5es-de-commits-e-controle-de-vers%C3%A3o-0f6ca857d037)
- [Conventional Commit: boas práticas de escrita de commits](https://awallan259.medium.com/conventional-commit-boas-pr%C3%A1ticas-de-escrita-de-commits-5f96fa92384d)
- [Nossos padrões de nomenclatura para branches e commits](https://medium.com/prolog-app/nossos-padr%C3%B5es-de-nomenclatura-para-branches-e-commits-fade8fd17106)
- [Best Practices for Naming Git Branches](https://medium.com/@saldinata.bobby/streamlining-collaboration-best-practices-for-naming-git-branches-4d5a82aaecfd) (em inglês)
- [Best Practices for Branches, Commits, and Pull Requests](https://medium.com/@zubair.sh/github-code-management-best-practices-for-branches-commits-and-pull-requests-1d2a5ce84bfb) (em inglês)
- [O Guia prático do GitHub](https://medium.com/@neilton.rocha/o-guia-pr%C3%A1tico-do-github-como-ser-mais-eficiente-diariamente-9d6ec072d7d4)
