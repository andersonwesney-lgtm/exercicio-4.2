import json
import unittest

from mcp.types import CallToolResult, TextContent

from cliente_teste import extrair_resultado


def texto(valor):
    return TextContent(type="text", text=json.dumps(valor))


class FormatosSDK(unittest.TestCase):
    def test_lista_estruturada_preserva_todos_itens(self):
        tarefas = [{"id": 1}, {"id": 2}]
        resposta = CallToolResult(content=[], structuredContent={"result": tarefas})
        self.assertEqual(extrair_resultado(resposta, list), tarefas)

    def test_multiplos_blocos_textuais_preservam_todos_itens(self):
        tarefas = [{"id": 1}, {"id": 2}]
        resposta = CallToolResult(content=[texto(t) for t in tarefas])
        self.assertEqual(extrair_resultado(resposta, list), tarefas)

    def test_lista_textual_e_vazia(self):
        for tarefas in ([], [{"id": 1}, {"id": 2}]):
            self.assertEqual(extrair_resultado(CallToolResult(content=[texto(tarefas)]), list), tarefas)
        self.assertEqual(extrair_resultado(CallToolResult(content=[]), list), [])

    def test_objeto_recebido_sem_modificacao(self):
        tarefa = {"id": 9, "titulo": "Consulta", "concluida": False}
        for resposta in (
            CallToolResult(content=[texto(tarefa)]),
            CallToolResult(content=[], structuredContent=tarefa),
            CallToolResult(content=[], structuredContent={"result": tarefa}),
        ):
            self.assertEqual(extrair_resultado(resposta, dict), tarefa)

    def test_erro_da_ferramenta_nao_vira_resultado(self):
        with self.assertRaisesRegex(RuntimeError, "indisponível"):
            extrair_resultado(CallToolResult(content=[TextContent(type="text", text="API indisponível")], isError=True), dict)

    def test_formato_invalido_e_rejeitado(self):
        with self.assertRaises(ValueError):
            extrair_resultado(CallToolResult(content=[texto("não é tarefa")]), dict)


if __name__ == "__main__":
    unittest.main()
