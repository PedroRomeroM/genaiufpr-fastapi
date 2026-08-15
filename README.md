# Piadas Leves API

Uma API REST feita com FastAPI que disponibiliza piadas curtas, leves e adequadas para todas as idades.

## Endpoints

| Método | Rota | Descrição |
| --- | --- | --- |
| `GET` | `/` | Apresentação da API. |
| `GET` | `/health` | Verificação de disponibilidade. |
| `GET` | `/jokes` | Lista todas as piadas. |
| `GET` | `/jokes?category=animais` | Lista piadas de uma categoria. |
| `GET` | `/jokes/random` | Retorna uma piada aleatória. |
| `GET` | `/jokes/random?category=programação` | Sorteia uma piada de uma categoria. |
| `GET` | `/jokes/{id}` | Busca uma piada pelo identificador. |

A documentação interativa fica disponível em `/docs` quando a aplicação está em execução.

## Executar localmente

O projeto usa Python 3.13 e um ambiente virtual (`venv`).

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
uvicorn app.main:app --reload
```

Abra <http://127.0.0.1:8000/docs> para experimentar a API.

## Testes

```bash
source .venv/bin/activate
pytest -q
```

## Docker

```bash
docker build -t piadas-leves-api .
docker run -d --name piadas-leves-api --restart unless-stopped -p 8000:8000 piadas-leves-api
```

Verifique o serviço com:

```bash
curl http://localhost:8000/health
```
