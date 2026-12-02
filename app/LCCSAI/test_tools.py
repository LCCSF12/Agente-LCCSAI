from LCCSAI.tools import consultar_pedido


def test_consultar_pedido():
    resultado = consultar_pedido.invoke(
        {"numero": "1024"}
    )

    assert resultado == "Em transporte"
    
    


