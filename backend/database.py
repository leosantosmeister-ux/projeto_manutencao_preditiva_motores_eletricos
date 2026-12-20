
import sqlite3

from pathlib import Path


CAMINHO_BANCO = Path(__file__).resolve().parent / "database.db"


# CONEXÃO COM O BANCO
def conectar_banco():
    return sqlite3.connect(CAMINHO_BANCO, timeout=10)


# INICIALIZAÇÃO DO BANCO
def inicializar_banco():
    conexao = conectar_banco()

    try:
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS analises (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                data_hora TEXT NOT NULL DEFAULT (datetime('now', '-3 hours')),
                data_hora_previsao TEXT,

                potencia_nominal_kw REAL,
                tensao_nominal_v REAL,
                corrente_nominal_a REAL,
                frequencia_hz REAL,
                rotacao_rpm INTEGER,

                voltage_v REAL NOT NULL,
                current_a REAL NOT NULL,
                temperature_c REAL NOT NULL,
                vibration_mm_s REAL NOT NULL,

                classificacao_prevista TEXT NOT NULL,
                modelo TEXT NOT NULL,
                versao_modelo TEXT NOT NULL,

                classificacao_tecnico TEXT,
                observacao_tecnico TEXT,
                data_hora_avaliacao TEXT
            )
        """)

        # VERIFICAR E ATUALIZAR ESTRUTURA DO BANCO
        colunas = [
            coluna[1]
            for coluna in conexao.execute(
                "PRAGMA table_info(analises)"
            ).fetchall()
        ]

        if "data_hora_avaliacao" not in colunas:
            conexao.execute("""
                ALTER TABLE analises
                ADD COLUMN data_hora_avaliacao TEXT
            """)

        if "data_hora_previsao" not in colunas:
            conexao.execute("""
                ALTER TABLE analises
                ADD COLUMN data_hora_previsao TEXT
            """)

        conexao.commit()

    finally:
        conexao.close()

# SALVAR ANÁLISE
def salvar_analise(dados):
    conexao = conectar_banco()

    try:
        cursor = conexao.cursor()

        cursor.execute("""
            INSERT INTO analises (
                data_hora_previsao,
                potencia_nominal_kw,
                tensao_nominal_v,
                corrente_nominal_a,
                frequencia_hz,
                rotacao_rpm,
                voltage_v,
                current_a,
                temperature_c,
                vibration_mm_s,
                classificacao_prevista,
                modelo,
                versao_modelo,
                classificacao_tecnico,
                observacao_tecnico,
                data_hora_avaliacao
            )
            VALUES (
                ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
                CASE
                    WHEN ? IS NOT NULL
                    THEN datetime('now', '-3 hours')
                    ELSE NULL
                END
            )
        """, (
            dados["data_hora_previsao"],
            dados.get("potencia_nominal_kw"),
            dados.get("tensao_nominal_v"),
            dados.get("corrente_nominal_a"),
            dados.get("frequencia_hz"),
            dados.get("rotacao_rpm"),
            dados["voltage_v"],
            dados["current_a"],
            dados["temperature_c"],
            dados["vibration_mm_s"],
            dados["classificacao_prevista"],
            dados["modelo"],
            dados["versao_modelo"],
            dados.get("classificacao_tecnico"),
            dados.get("observacao_tecnico"),
            dados.get("classificacao_tecnico")
        ))

        conexao.commit()

        return cursor.lastrowid

    finally:
        conexao.close()

# LISTAR ANÁLISES
def listar_analises():
    conexao = conectar_banco()

    try:
        cursor = conexao.cursor()

        cursor.execute("""
            SELECT
                id,
                data_hora,
                data_hora_previsao,
                potencia_nominal_kw,
                tensao_nominal_v,
                corrente_nominal_a,
                frequencia_hz,
                rotacao_rpm,
                voltage_v,
                current_a,
                temperature_c,
                vibration_mm_s,
                classificacao_prevista,
                modelo,
                versao_modelo,
                classificacao_tecnico,
                observacao_tecnico,
                data_hora_avaliacao
            FROM analises
            ORDER BY id DESC
        """)

        resultados = cursor.fetchall()

        colunas = [
            descricao[0] for descricao in cursor.description
        ]

        return [
            dict(zip(colunas, linha))
            for linha in resultados
        ]

    finally:
        conexao.close()

# AVALIAÇÃO DO TÉCNICO
def avaliacao_tecnico(id_analise, classificacao_tecnico, observacao_tecnico=None):
    conexao = conectar_banco()

    try:
        cursor = conexao.cursor()

        cursor.execute("""
            UPDATE analises
            SET
                classificacao_tecnico = ?,
                observacao_tecnico = ?,
                data_hora_avaliacao = datetime('now', '-3 hours')
            WHERE id = ?
        """, (
            classificacao_tecnico,
            observacao_tecnico,
            id_analise
        ))

        conexao.commit()

        return cursor.rowcount > 0

    finally:
        conexao.close()

# CONSULTAR CLASSIFICAÇÃO PREVISTA
def obter_classificacao_prevista(id_analise):
    conexao = conectar_banco()

    try:
        cursor = conexao.cursor()

        cursor.execute("""
            SELECT classificacao_prevista
            FROM analises
            WHERE id = ?
        """, (id_analise,))

        resultado = cursor.fetchone()

        if resultado:
            return resultado[0]

        return None

    finally:
        conexao.close()