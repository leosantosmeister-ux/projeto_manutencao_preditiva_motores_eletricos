
import json
import math
import joblib

from datetime import datetime, timezone, timedelta
from pathlib import Path
from flask import Flask, request, jsonify

from database import (
    inicializar_banco,
    salvar_analise,
    listar_analises,
    avaliacao_tecnico,
    obter_classificacao_prevista
)


# CAMINHOS DOS ARQUIVOS
BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR / "models"

CAMINHO_MODELO = MODEL_DIR / "modelo_decision_tree.joblib"
CAMINHO_METADADOS = MODEL_DIR / "metadados_modelo.json"


# CONFIGURAÇÃO DO FLASK
app = Flask(
    __name__,
    static_folder="../frontend",
    static_url_path=""
)
app.json.ensure_ascii = False

# CONFIGURAÇÃO DE ACESSO ENTRE ORIGENS
@app.after_request
def configurar_cors(resposta):
    origem = request.headers.get("Origin")

    if (
        origem == "null"
        or (origem and origem.startswith("http://127.0.0.1:"))
        or (origem and origem.startswith("http://localhost:"))
    ):
        resposta.headers["Access-Control-Allow-Origin"] = origem
        resposta.headers["Vary"] = "Origin"
        resposta.headers["Access-Control-Allow-Headers"] = "Content-Type"
        resposta.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, OPTIONS"

    return resposta

# CARREGAMENTO DO MODELO
modelo = joblib.load(CAMINHO_MODELO)

with open(CAMINHO_METADADOS, "r", encoding="utf-8") as arquivo:
    metadados = json.load(arquivo)

inicializar_banco()

print("Modelo carregado com sucesso!")
print("Versão do modelo:", metadados["versao"])
print("Algoritmo:", metadados["algoritmo"])


# ROTA INICIAL
@app.route("/", methods=["GET"])
def inicio():
    return app.send_static_file("index.html")


# ROTA DE PREVISÃO
@app.route("/prever", methods=["POST"])
def prever():
    dados = request.get_json()

    if not isinstance(dados, dict):
        return jsonify({
            "erro": "Dados inválidos ou não enviados."
        }), 400

    campos = [
        "voltage_v",
        "current_a",
        "temperature_c",
        "vibration_mm_s"
    ]

    if not all(campo in dados for campo in campos):
        return jsonify({
            "erro": "Todos os campos dos sensores devem ser informados."
        }), 400

    try:
        valores = [float(dados[campo]) for campo in campos]
    except (ValueError, TypeError):
        return jsonify({
            "erro": "Todos os valores dos sensores devem ser numéricos."
        }), 400

    if not all(math.isfinite(valor) for valor in valores):
        return jsonify({
            "erro": "Os valores dos sensores devem ser números válidos."
        }), 400

    if valores[0] <= 0 or valores[1] <= 0 or valores[3] < 0:
        return jsonify({
            "erro": "Tensão e corrente devem ser maiores que zero e vibração não pode ser negativa."
        }), 400

    # VALIDAR DADOS NOMINAIS
    campos_nominais = [
        "potencia_nominal_kw",
        "tensao_nominal_v",
        "corrente_nominal_a",
        "frequencia_hz",
        "rotacao_rpm"
    ]

    dados_nominais = {}

    for campo in campos_nominais:
        valor = dados.get(campo)

        if valor is None:
            dados_nominais[campo] = None
            continue

        try:
            valor = float(valor)
        except (ValueError, TypeError):
            return jsonify({
                "erro": f"O campo {campo} deve ser numérico."
            }), 400

        if not math.isfinite(valor) or valor <= 0:
            return jsonify({
                "erro": f"O campo {campo} deve ser maior que zero."
            }), 400

        if campo == "rotacao_rpm" and not valor.is_integer():
            return jsonify({
                "erro": "A rotação nominal deve ser um número inteiro."
            }), 400

        dados_nominais[campo] = (
            int(valor) if campo == "rotacao_rpm" else valor
        )

    # EXECUTAR PREVISÃO
    previsao = modelo.predict([valores])[0]

    data_hora_previsao = datetime.now(
        timezone(timedelta(hours=-3))
    ).strftime("%Y-%m-%d %H:%M:%S")

    dados_analise = {
        "potencia_nominal_kw": dados_nominais["potencia_nominal_kw"],
        "tensao_nominal_v": dados_nominais["tensao_nominal_v"],
        "corrente_nominal_a": dados_nominais["corrente_nominal_a"],
        "frequencia_hz": dados_nominais["frequencia_hz"],
        "rotacao_rpm": dados_nominais["rotacao_rpm"],
        "voltage_v": valores[0],
        "current_a": valores[1],
        "temperature_c": valores[2],
        "vibration_mm_s": valores[3],
        "classificacao_prevista": str(previsao),
        "data_hora_previsao": data_hora_previsao,
        "modelo": metadados["algoritmo"],
        "versao_modelo": metadados["versao"]
    }

    return jsonify({
        "classificacao": str(previsao),
        "modelo": metadados["algoritmo"],
        "versao": metadados["versao"],
        "dados_analise": dados_analise
    })


# ROTA DE SALVAMENTO DA ANÁLISE
@app.route("/analises", methods=["POST"])
def criar_analise():
    dados = request.get_json()

    if not isinstance(dados, dict):
        return jsonify({
            "erro": "Dados inválidos ou não enviados."
        }), 400

    dados_analise = dados.get("dados_analise")

    if not isinstance(dados_analise, dict):
        return jsonify({
            "erro": "Dados da análise não foram enviados."
        }), 400

    campos_obrigatorios = [
        "voltage_v",
        "current_a",
        "temperature_c",
        "vibration_mm_s",
        "classificacao_prevista",
        "data_hora_previsao",
        "modelo",
        "versao_modelo"
    ]

    if not all(campo in dados_analise for campo in campos_obrigatorios):
        return jsonify({
            "erro": "Existem campos obrigatórios ausentes."
        }), 400

    classificacao_tecnico = dados.get("classificacao_tecnico")
    observacao_tecnico = dados.get("observacao_tecnico")

    classificacoes_validas = [
        "normal",
        "low",
        "moderate",
        "high"
    ]

    if classificacao_tecnico is not None:
        if classificacao_tecnico not in classificacoes_validas:
            return jsonify({
                "erro": "Classificação do técnico inválida."
            }), 400

        if not isinstance(observacao_tecnico, str) or not observacao_tecnico.strip():
            return jsonify({
                "erro": "A observação do técnico é obrigatória."
            }), 400

    elif observacao_tecnico:
        return jsonify({
            "erro": "A observação exige uma classificação do técnico."
        }), 400

    dados_analise["classificacao_tecnico"] = classificacao_tecnico
    dados_analise["observacao_tecnico"] = observacao_tecnico

    id_analise = salvar_analise(dados_analise)

    return jsonify({
        "mensagem": "Análise salva com sucesso.",
        "id_analise": id_analise
    }), 201


# ROTA DE HISTÓRICO
@app.route("/analises", methods=["GET"])
def historico():
    resultados = listar_analises()

    return jsonify({
        "total": len(resultados),
        "analises": resultados
    })


# ROTA DE AVALIAÇÃO DO TÉCNICO
@app.route("/analises/<int:id_analise>/avaliacao", methods=["PUT"])
def registrar_avaliacao(id_analise):
    dados = request.get_json()

    if not isinstance(dados, dict):
        return jsonify({
            "erro": "Dados inválidos ou não enviados."
        }), 400

    classificacao_tecnico = dados.get("classificacao_tecnico")
    observacao_tecnico = dados.get("observacao_tecnico")

    classificacoes_validas = [
        "normal",
        "low",
        "moderate",
        "high"
    ]

    if classificacao_tecnico not in classificacoes_validas:
        return jsonify({
            "erro": "Classificação do técnico inválida."
        }), 400

    classificacao_prevista = obter_classificacao_prevista(id_analise)

    if classificacao_prevista is None:
        return jsonify({
            "erro": "Análise não encontrada."
        }), 404

    if classificacao_tecnico != classificacao_prevista:
        if not isinstance(observacao_tecnico, str) or not observacao_tecnico.strip():
            return jsonify({
                "erro": "A observação é obrigatória quando a avaliação diverge da previsão."
            }), 400

    sucesso = avaliacao_tecnico(
        id_analise,
        classificacao_tecnico,
        observacao_tecnico
    )

    if not sucesso:
        return jsonify({
            "erro": "Não foi possível registrar a avaliação."
        }), 400

    return jsonify({
        "mensagem": "Avaliação do técnico registrada com sucesso.",
        "id_analise": id_analise,
        "classificacao_prevista": classificacao_prevista,
        "classificacao_tecnico": classificacao_tecnico,
        "observacao_tecnico": observacao_tecnico
    })


if __name__ == "__main__":
    app.run(debug=True)
