from fastapi import FastAPI

app = FastAPI(title="API Hastiful")

@app.get("/strings", response_model=list[str])
def get_strings():
    """Retorna uma lista de strings sem autenticação."""
    return [
        "olá",
        "mundo",
        "api",
        "hastiful",
        "sem autenticação"
    ]
