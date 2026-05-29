import pytest
from fastapi import status
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_health_ok(client: AsyncClient):
    """Verify that the health check endpoint returns a successful response.

    Send a GET request to the health check endpoint and ensure that the
    application and all its subsystems (database and cache) are healthy,
    returning an HTTP 200 OK status with a complete health report.

    Args:
        client: The asynchronous HTTP client used to perform the request.

    """
    response = await client.get("/v1/")
    # Verify the HTTP status code.
    assert response.status_code == status.HTTP_200_OK
    # Verify the response structure and content.
    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["db"] == "ok"
    assert payload["cache"] == "ok"
    # Verify the presence of application metadata.
    assert "app_name" in payload
    assert "version" in payload
