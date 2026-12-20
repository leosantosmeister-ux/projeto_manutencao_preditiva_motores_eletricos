
from pathlib import Path

import joblib
import pandas as pd
import pytest

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)


# CAMINHOS DOS ARQUIVOS
RAIZ_PROJETO = Path(__file__).resolve().parents[2]

CAMINHO_DATASET = (
    RAIZ_PROJETO / "dataset" / "industrial_motor_sensor_data_preparado.csv"
)

PASTA_MODELOS = RAIZ_PROJETO / "backend" / "models"

LIMITE_APROVACAO = 0.98


# MODELOS CANDIDATOS
MODELOS_CANDIDATOS = [
    ("KNN", "modelo_knn.joblib"),
    ("Naive Bayes", "modelo_naive_bayes.joblib"),
    ("SVM", "modelo_svm.joblib")
]


# PREPARAÇÃO DOS DADOS
def carregar_dados_teste():

    dados = pd.read_csv(CAMINHO_DATASET)

    X = dados[
        [
            "voltage_v",
            "current_a",
            "temperature_c",
            "vibration_mm_s"
        ]
    ]

    y = dados["label"]

    _, X_teste, _, y_teste = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    return X_teste, y_teste


# AVALIAÇÃO DAS MÉTRICAS
def avaliar_modelo(modelo, X_teste, y_teste):

    previsoes = modelo.predict(X_teste)

    metricas = {
        "Acurácia": accuracy_score(y_teste, previsoes),
        "Precisão": precision_score(
            y_teste, previsoes, average="macro", zero_division=0
        ),
        "Recall": recall_score(
            y_teste, previsoes, average="macro", zero_division=0
        ),
        "F1-score": f1_score(
            y_teste, previsoes, average="macro", zero_division=0
        )
    }

    return metricas


# TESTES DOS MODELOS CANDIDATOS
@pytest.mark.parametrize(
    "nome_modelo,arquivo",
    MODELOS_CANDIDATOS
)
def test_modelos_candidatos(nome_modelo, arquivo):

    caminho_modelo = PASTA_MODELOS / arquivo

    assert caminho_modelo.exists(), (
        f"Arquivo do modelo não encontrado: {caminho_modelo}"
    )

    X_teste, y_teste = carregar_dados_teste()

    modelo = joblib.load(caminho_modelo)

    metricas = avaliar_modelo(modelo, X_teste, y_teste)

    print(f"\nModelo: {nome_modelo}")

    for nome, valor in metricas.items():
        print(f"{nome}: {valor:.4f} ({valor * 100:.2f}%)")

        assert valor >= LIMITE_APROVACAO, (
            f"{nome_modelo} REPROVADO: "
            f"{nome} abaixo de 98% ({valor * 100:.2f}%)"
        )

    print(f"Situação: {nome_modelo} APROVADO")


# TESTE DO MODELO DEFINIDO
def test_desempenho_modelo():

    caminho_modelo = (
        PASTA_MODELOS / "modelo_decision_tree.joblib"
    )

    X_teste, y_teste = carregar_dados_teste()

    modelo = joblib.load(caminho_modelo)

    metricas = avaliar_modelo(modelo, X_teste, y_teste)

    for nome, valor in metricas.items():

        assert valor >= LIMITE_APROVACAO, (
            f"{nome} abaixo do limite de 98%: {valor:.4f}"
        )
