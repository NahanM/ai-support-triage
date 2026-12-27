import pytest
from fastapi.testclient import TestClient
from app.main import app, obter_banco
from app.services.banco import abrir_banco

client = TestClient(app)

@pytest.fixture
def banco_teste(tmp_path):
    def obter_banco_teste():                          # a substituta
        bnc = abrir_banco(str(tmp_path / "teste.db"))
        yield bnc                                     # entrega pra rota
        bnc.close()                                   # fecha depois

    app.dependency_overrides[obter_banco] = obter_banco_teste  # liga a troca
    yield                                             # o teste roda aqui
    app.dependency_overrides.clear()                  # desfaz a troca
    
CHAMADO = {
    "titulo": "Diário não salva presença",
    "descricao": "Nenhum professor consegue salvar presença.",
    "usuarios_afetados": 15,
    "possui_workaround": False,
}

def test_grava_e_rele(banco_teste):                         # A: a fixture
    resposta = client.post("/chamados", json={"chamado": CHAMADO})
    assert resposta.status_code == 201               # 201 = criado
    id = resposta.json()["id"]

    salvo = client.get(f"/chamados/{id}").json()     # relê do banco
    assert salvo["titulo"] == CHAMADO["titulo"]
    assert salvo["descricao"] == CHAMADO["descricao"]
    assert salvo["usuarios_afetados"] == CHAMADO["usuarios_afetados"]
    assert salvo["possui_workaround"] == CHAMADO["possui_workaround"]
    assert salvo["categoria"] is None   # sem IA, grava vazio


def test_busca_inexistente(banco_teste):
    resposta = client.get("/chamados/999")

    assert resposta.status_code == 404