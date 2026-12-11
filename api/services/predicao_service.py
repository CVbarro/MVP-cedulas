from pathlib import Path

import joblib
import pandas as pd

CAMINHO_MODELO = Path(__file__).parent.parent / "model" / "modelo.joblib"
ROTULOS = {0: "Autêntica", 1: "Falsa"}


class PredicaoService:
    def __init__(self, caminho: Path = CAMINHO_MODELO):
        self._modelo = joblib.load(caminho)

    def prever(self, atributos: dict) -> dict:
        classe = int(self._modelo.predict(pd.DataFrame([atributos]))[0])
        return {"classe": classe, "resultado": ROTULOS[classe]}
