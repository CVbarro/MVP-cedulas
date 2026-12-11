# MVP: detector de cédulas falsas
- `notebook/`: treinamento do modelo (Colab)
- `api/`: FastAPI com o modelo embarcado e testes
- `app/`: front-end em HTML, CSS e JS

## Executar com Docker

    docker compose up --build

Abra http://localhost:5500. Testes: `docker compose run --rm api pytest`.

## Executar sem Docker
API:

    cd api
    uv run uvicorn main:app

Front (outro terminal):

    cd app
    python -m http.server 5500

Abra http://localhost:5500.

## Testes

    cd api
    uv run pytest

## Trocar o modelo
Substitua `api/model/modelo.joblib` e rode os testes. Mantenha `tests/teste.csv` fora do treino.
