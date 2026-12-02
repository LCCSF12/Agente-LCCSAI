
from fastapi import FastAPI
from pydantic import BaseModel
from LCCSAI.agent import executar_agente

from LCCSAI.tools import consultar_pedido


app = FastAPI(
    title="LCCSAI"
)


class Pergunta(BaseModel):
    pergunta: str


@app.get("/")
def home():
    return {
        "message": "LCCSAI está funcionando!"
    }


@app.post("/perguntar")
def perguntar(dados: Pergunta):

    resposta = executar_agente(
        dados.pergunta
    )

    return {
        "resposta": resposta
    } 
