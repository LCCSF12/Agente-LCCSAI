from mcp.server.fastmcp import FastMCP

mcp = FastMCP("LCCSAI Tools")


PEDIDOS = {
    "1027": {
        "status": "Em transporte",
        "previsao_entrega": "2026-12-02",
        "rastreio": "BR849201948BR",
        "item": "Fone de Ouvido Bluetooth",
        "cliente": "Ana Paula",
    },
    "1028": {
        "status": "Entregue",
        "previsao_entrega": "2026-11-25",
        "rastreio": "BR331948201BR",
        "item": "Teclado Mecânico Compacto",
        "cliente": "Carlos Eduardo",
    },
    "1029": {
        "status": "Em processamento",
        "previsao_entrega": "2026-12-05",
        "rastreio": None,
        "item": "Cafeteira Elétrica",
        "cliente": "Mariana Souza",
    },
    "1030": {
        "status": "Aguardando pagamento",
        "previsao_entrega": None,
        "rastreio": None,
        "item": "Mochila para Notebook",
        "cliente": "Lucas Ferreira",
    },
    "1031": {
        "status": "Saiu para entrega",
        "previsao_entrega": "2026-11-29",
        "rastreio": "BR774102938BR",
        "item": "Garrafa Térmica 950ml",
        "cliente": "Fernanda Lima",
    },
    "1032": {
        "status": "Em transporte",
        "previsao_entrega": "2026-12-03",
        "rastreio": "BR559283746BR",
        "item": "Luminária de Mesa LED",
        "cliente": "Rafael Almeida",
    },
    "1033": {
        "status": "Cancelado",
        "previsao_entrega": None,
        "rastreio": None,
        "item": "Mouse Sem Fio",
        "cliente": "Beatriz Rocha",
    },
    "1034": {
        "status": "Entregue",
        "previsao_entrega": "2026-11-20",
        "rastreio": "BR102938475BR",
        "item": "Cadeira Ergonômica",
        "cliente": "Thiago Oliveira",
    },
    "1035": {
        "status": "Em processamento",
        "previsao_entrega": "2026-12-06",
        "rastreio": None,
        "item": "Carregador Portátil 20000mAh",
        "cliente": "Juliana Martins",
    },
    "1036": {
        "status": "Em transporte",
        "previsao_entrega": "2026-12-01",
        "rastreio": "BR998877665BR",
        "item": "Webcam Full HD",
        "cliente": "Gabriel Santos",
    },

}


@mcp.tool()
def consultar_pedido(numero: str) -> str:
    """Consulta o status de um pedido."""

    return PEDIDOS.get(
        numero,
        "Pedido não encontrado."
    )


@mcp.tool()
def consultar_horario() -> str:
    """Consulta o horário de atendimento."""

    return "Segunda a sexta, das 09h às 18h."


if __name__ == "__main__":
    mcp.run(transport="stdio")