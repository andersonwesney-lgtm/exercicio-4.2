"""Adaptador MCP stdio: a API HTTP continua sendo a fonte das tarefas."""

import httpx
from mcp.server.fastmcp import FastMCP

API = "http://localhost:8000"
mcp = FastMCP("tarefas-mcp", log_level="WARNING")


@mcp.tool()
def criar_tarefa(titulo: str) -> dict:
    """Cria uma tarefa na API REST e retorna o objeto recebido."""
    resposta = httpx.post(f"{API}/tarefas", json={"titulo": titulo}, timeout=10)
    resposta.raise_for_status()
    return resposta.json()


@mcp.tool()
def listar_tarefas() -> list:
    """Retorna todas as tarefas atuais, consultando a API REST."""
    resposta = httpx.get(f"{API}/tarefas", timeout=10)
    resposta.raise_for_status()
    return resposta.json()


if __name__ == "__main__":
    mcp.run(transport="stdio")
