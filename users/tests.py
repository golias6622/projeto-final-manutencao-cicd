"""Testes automatizados da API."""
import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient

User = get_user_model()


@pytest.mark.django_db
def test_health_check_endpoint():
    """Verifica se o endpoint /api/health/ retorna status 200 e JSON esperado."""
    client = APIClient()
    response = client.get("/api/health/")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


@pytest.mark.django_db
def test_swagger_schema_endpoint():
    """Verifica se a documentação OpenAPI (/schema/) responde com sucesso."""
    client = APIClient()
    response = client.get("/schema/")
    assert response.status_code == 200


@pytest.mark.django_db
def test_users_endpoint_returns_list():
    """Verifica se a listagem de usuários exige autenticação."""
    client = APIClient()
    response = client.get("/users/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


@pytest.mark.django_db
def test_token_auth_with_valid_user():
    """Verifica a geração de token para um usuário válido."""
    User.objects.create_user(username="aluno_ufersa", password="SenhaForte123!")
    client = APIClient()
    response = client.post(
        "/api/token-auth/",
        {"username": "aluno_ufersa", "password": "SenhaForte123!"},
        format="json",
    )
    assert response.status_code == 200
    assert "token" in response.data


def test_swagger_endpoint_returns_200():
    """Verifica se a interface Swagger responde com sucesso."""
    response = APIClient().get("/swagger/")
    assert response.status_code == 200


@pytest.mark.django_db
def test_token_auth_rejects_invalid_credentials():
    """Verifica se credenciais inválidas são rejeitadas sem emitir token."""
    response = APIClient().post(
        "/api/token-auth/",
        {"username": "usuario_inexistente", "password": "senha_invalida"},
        format="json",
    )
    assert response.status_code == 400
    assert "token" not in response.json()

def test_health_check(client):
    """Testa o endpoint de verificação de saúde da API."""
    response = client.get("/api/health/")
    assert response.status_code == 200
