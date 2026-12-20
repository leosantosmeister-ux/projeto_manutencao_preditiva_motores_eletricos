from app import app


# TESTE DA ROTA PRINCIPAL
def test_rota_principal():
    cliente = app.test_client()

    resposta = cliente.get("/")

    assert resposta.status_code == 200
    assert resposta.mimetype == "text/html"
    assert b"formulario-analise" in resposta.data