# Api-python

API simples em FastAPI que expõe um endpoint sem autenticação e retorna uma lista de strings.

## Endpoints

- `GET /strings` - retorna uma lista de strings.

## Como executar

1. Instale as dependências:

```bash
pip install -r requirements.txt
```

2. Inicie a API:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

3. Acesse o endpoint:

```bash
curl http://127.0.0.1:8000/strings
```
