from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"status": "Online", "msg": "API Lero Lero Rodando!"}

@app.get("/gerar-lero")
def gerar_lero():
    # Um endpoint de exemplo "Lero Lero"
    return {"frase": "A convergência de metas holísticas potencializa o networking institucional."}