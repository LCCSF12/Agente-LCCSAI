import time
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from LCCSAI.agent import executar_agente

WEB = Path(__file__).parent / "web"
app = FastAPI(title="LCCSAI")


class Pergunta(BaseModel):
    message: str = Field(min_length=1, max_length=4000)


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.post("/api/chat")
def chat(body: Pergunta):
    # `def` (e não `async def`): o FastAPI roda em thread e não trava o servidor
    inicio = time.perf_counter()
    try:
        resposta = executar_agente(body.message.strip())
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"O agente falhou: {exc}") from exc
    return {
        "answer": str(resposta),
        "elapsed_ms": int((time.perf_counter() - inicio) * 1000),
    }


app.mount("/static", StaticFiles(directory=WEB), name="static")


@app.get("/")
def index():
    return FileResponse(WEB / "index.html")

# Disponibiliza os arquivos do frontend
app.mount(
    "/",
    StaticFiles(directory=WEB, html=True),
    name="web"
)

@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/chat")
def chat(body: Pergunta):
    inicio = time.perf_counter()

    try:
        resposta = executar_agente(body.message.strip())
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"O agente falhou: {exc}"
        ) from exc

    return {
        "answer": str(resposta),
        "elapsed_ms": int(
            (time.perf_counter() - inicio) * 1000
        )
    }


# Frontend — manter depois das rotas da API
app.mount(
    "/",
    StaticFiles(directory=WEB, html=True),
    name="web"
)