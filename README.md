# Exercício 4.2 — MCP local para a API de tarefas

**Aluno:** Anderson Wesney de Almeida Souza.

Servidor MCP com o SDK oficial Python. As ferramentas `criar_tarefa(titulo)` e `listar_tarefas()` consomem a [API do exercício 4.1](https://github.com/andersonwesney-lgtm/exercicio-4.1) por HTTP em `http://localhost:8000`.

## Preparação

Com Python 3.10 ou superior, na raiz deste repositório:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Em outro terminal, na pasta do exercício 4.1, mantenha a API em execução:

```powershell
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Reiniciar a API limpa seu armazenamento em memória. Cada execução do cliente cria uma tarefa nova. Nenhum dado da página HTML de exercícios anteriores é utilizado.

## Executar o cliente

```powershell
.\.venv\Scripts\python.exe cliente_teste.py
```

O cliente inicia `servidor_mcp.py` por stdio usando o mesmo interpretador Python, descobre as ferramentas, cria `tarefa via mcp` e lista as tarefas. Imprime um único objeto JSON no stdout com `tools`, `criar_resultado` e `listar_resultado`. Os logs do servidor e erros vão para stderr. O processo do servidor MCP é encerrado ao sair do contexto do cliente.

## Contrato e decisões

| Ferramenta MCP | Chamada HTTP | Resultado |
|---|---|---|
| `criar_tarefa(titulo: str)` | POST `/tarefas` com o título informado | Objeto recebido da API, incluindo ID e conclusão |
| `listar_tarefas()` | GET `/tarefas` | Lista completa recebida da API |

MCP padroniza descoberta e invocação das ferramentas; HTTP mantém o contrato da aplicação. A API continua sendo a fonte dos dados. O adaptador não mantém uma lista paralela nem inventa valores caso a API esteja indisponível: erros HTTP são propagados pelo protocolo e o cliente termina com erro.

O SDK pode representar listas em vários blocos de texto. O cliente utiliza o conteúdo estruturado quando disponível e preserva todos os itens no formato textual. Isso evita mostrar somente a primeira tarefa.

O servidor usa nível de log `WARNING`: execuções bem-sucedidas produzem apenas o JSON do cliente. Isso também permite a leitura por coletores que combinam stdout e stderr. Avisos e erros continuam disponíveis em stderr; falhas da API não são ocultadas.

## Avaliação

Testes locais do tratamento de respostas:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Seis testes passaram. A integração real foi verificada com criação de título dinâmico por MCP, consulta independente por HTTP, criação por HTTP seguida de listagem MCP completa e chamada inválida sem alteração das tarefas.

Com a API no ar, ative este ambiente e rode o avaliador na raiz do repositório:

```powershell
.\.venv\Scripts\Activate.ps1
autograde validar 4.2
```

O avaliador executa `python cliente_teste.py`; portanto, esse `python` precisa ter as dependências de `requirements.txt` instaladas. A avaliação faz chamadas reais ao servidor MCP e à API.
