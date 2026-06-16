import pytest

@pytest.mark.asyncio
async def test_health_endpoint(client):
    """Teste l'état opérationnel du service (GET /api/v1/health)."""
    response = await client.get("/api/v1/health")
    assert response.status_code == 200
    
    json_response = response.json()
    assert json_response["success"] is True
    assert json_response["data"]["status"] == "ok"


@pytest.mark.asyncio
async def test_version_endpoint(client):
    """Teste les détails de la version et de l'environnement (GET /api/v1/version)."""
    response = await client.get("/api/v1/version")
    assert response.status_code == 200
    
    json_response = response.json()
    assert json_response["success"] is True
    assert json_response["data"]["environment"] is not None