from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from recarga import calcular_recarga

app = FastAPI(title="RecargaYa API")


class RecargaRequest(BaseModel):
    monto: int
    premium: bool = False


@app.post("/recarga")
def procesar_recarga(request: RecargaRequest):
    try:
        return calcular_recarga(request.monto, request.premium)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))


@app.get("/health")
def health():
    return {"status": "ok"}
