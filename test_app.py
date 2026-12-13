
import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"
    assert response.json["lab_id"] == "9999"
    assert response.headers["X-Lab-ID"] == "7672"


def test_atualizar_aluno_com_sucesso(client):
    response = client.put(
        "/alunos/7672",
        json={"nome": "Gabriel"}
    )

    assert response.status_code == 200
    assert response.json["nome"] == "Gabriel"
    assert response.json["device_id"] == "7672"
    assert response.json["lab_id"] == "7672"


def test_atualizar_aluno_sem_nome(client):
    response = client.put(
        "/alunos/7672",
        json={}
    )

    assert response.status_code == 400
    assert response.json["lab_id"] == "7672"
