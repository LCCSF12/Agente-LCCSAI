from LCCSAI.agent import executar_agente


def test_agente_consulta_pedido():
    resposta = executar_agente(
        "Qual é o status do pedido 1024?"
    )

    assert "transporte" in resposta.lower()