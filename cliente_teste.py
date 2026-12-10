"""Exercita MCP stdio e imprime somente o envelope JSON exigido."""

import asyncio
import json
from pathlib import Path
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.types import CallToolResult, TextContent


def extrair_resultado(resposta: CallToolResult, tipo: type):
    """Lê a resposta real do SDK, sem descartar itens de uma lista."""
    if resposta.isError:
        detalhes = "; ".join(c.text for c in resposta.content if isinstance(c, TextContent))
        raise RuntimeError(f"Ferramenta MCP falhou: {detalhes}")

    if resposta.structuredContent is not None:
        valor = resposta.structuredContent
        # Tipos genéricos são envolvidos em 'result' pelo FastMCP 1.30.
        if set(valor) == {"result"}:
            valor = valor["result"]
    else:
        if any(not isinstance(c, TextContent) for c in resposta.content):
            raise ValueError("Resposta inesperada: conteúdo não textual")
        blocos = [json.loads(c.text) for c in resposta.content]
        if tipo is list:
            valor = blocos[0] if len(blocos) == 1 and isinstance(blocos[0], list) else blocos
        elif len(blocos) == 1:
            valor = blocos[0]
        else:
            raise ValueError("Esperado um único objeto na resposta MCP")

    if not isinstance(valor, tipo):
        raise ValueError(f"Formato inesperado: esperado {tipo.__name__}")
    return valor


async def main() -> dict:
    servidor = Path(__file__).resolve().with_name("servidor_mcp.py")
    parametros = StdioServerParameters(command=sys.executable, args=[str(servidor)])
    async with stdio_client(parametros) as (leitura, escrita):
        async with ClientSession(leitura, escrita) as sessao:
            await sessao.initialize()
            ferramentas = await sessao.list_tools()
            criado = await sessao.call_tool("criar_tarefa", {"titulo": "tarefa via mcp"})
            tarefa = extrair_resultado(criado, dict)
            listagem = await sessao.call_tool("listar_tarefas", {})
            return {
                "tools": [f.name for f in ferramentas.tools],
                "criar_resultado": tarefa,
                "listar_resultado": extrair_resultado(listagem, list),
            }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(main()), ensure_ascii=False))
