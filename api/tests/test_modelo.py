"""Barra a implantação de um modelo abaixo dos requisitos mínimos."""
from pathlib import Path

import joblib
import pandas as pd
import pytest
from sklearn.metrics import accuracy_score, f1_score, recall_score

from services.predicao_service import CAMINHO_MODELO

DADOS_TESTE = Path(__file__).parent / "teste.csv"
# O recall é o mais exigente: deixar passar nota falsa é o pior erro.
REQUISITOS = [(accuracy_score, 0.98), (recall_score, 0.99), (f1_score, 0.98)]


@pytest.mark.parametrize("metrica, minimo", REQUISITOS)
def test_desempenho_minimo(metrica, minimo):
    dados = pd.read_csv(DADOS_TESTE)
    modelo = joblib.load(CAMINHO_MODELO)
    previsto = modelo.predict(dados.drop(columns="classe"))
    assert metrica(dados["classe"], previsto) >= minimo
