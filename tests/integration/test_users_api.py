import uuid

import pytest
from fastapi import status
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_create_user_success(client: AsyncClient, unique_email: str, valid_password: str) -> None:
    """Verify that a valid POST request successfully creates a user."""
    payload = {
        "email": unique_email,
        "password": valid_password,
        "full_name": "Integration Test User",
    }
    response = await client.post("/v1/users/", json=payload)

    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["email"] == unique_email
    assert data["full_name"] == "Integration Test User"
    assert "id" in data
    assert "hashed_password" not in data  # Ensure we don't leak the hash


@pytest.mark.asyncio
async def test_create_user_already_exists(client: AsyncClient, unique_email: str, valid_password: str) -> None:
    """Verify that creating a user with an existing email returns 409 Conflict."""
    payload = {
        "email": unique_email,
        "password": valid_password,
        "full_name": "First User",
    }
    # Create the user the first time
    await client.post("/v1/users/", json=payload)

    # Attempt to create the exact same user again
    response = await client.post("/v1/users/", json=payload)
    assert response.status_code == status.HTTP_409_CONFLICT
    assert "already exists" in response.json()["message"].lower()


@pytest.mark.asyncio
async def test_create_user_validation_error(client: AsyncClient, unique_email: str) -> None:
    """Verify that an invalid payload returns 422 Unprocessable Entity."""
    payload = {
        "email": unique_email,
        "password": "short",  # Fails min_length=8 validation
        "full_name": "Integration Test User",
    }
    response = await client.post("/v1/users/", json=payload)
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT


@pytest.mark.asyncio
async def test_get_user_success(client: AsyncClient, unique_email: str, valid_password: str) -> None:
    """Verify that a created user can be fetched by their ID."""
    # Setup: Create a user
    create_resp = await client.post("/v1/users/", json={"email": unique_email, "password": valid_password})
    user_id = create_resp.json()["id"]

    # Action: Fetch the user
    response = await client.get(f"/v1/users/{user_id}")
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["id"] == user_id


@pytest.mark.asyncio
async def test_get_user_not_found(client: AsyncClient) -> None:
    """Verify that fetching a non-existent user ID returns 404 Not Found."""
    random_id = str(uuid.uuid4())
    response = await client.get(f"/v1/users/{random_id}")
    assert response.status_code == status.HTTP_404_NOT_FOUND


@pytest.mark.asyncio
async def test_get_users_list(client: AsyncClient, unique_email: str, valid_password: str) -> None:
    """Verify that the paginated users list works correctly."""
    # Ensure at least one user exists
    await client.post("/v1/users/", json={"email": unique_email, "password": valid_password})

    response = await client.get("/v1/users/?limit=10&offset=0")
    assert response.status_code == status.HTTP_200_OK

    data = response.json()
    assert "items" in data
    assert "total" in data
    assert isinstance(data["items"], list)
    assert data["total"] >= 1


@pytest.mark.asyncio
async def test_update_user_success(client: AsyncClient, unique_email: str, valid_password: str) -> None:
    """Verify that a user's details can be partially updated via PATCH."""
    # Setup: Create a user
    create_resp = await client.post(
        "/v1/users/", json={"email": unique_email, "password": valid_password, "full_name": "Old Name"}
    )
    user_id = create_resp.json()["id"]

    # Action: Update the full name
    update_payload = {"full_name": "New Name Updated"}
    response = await client.patch(f"/v1/users/{user_id}", json=update_payload)

    assert response.status_code == status.HTTP_200_OK
    assert response.json()["full_name"] == "New Name Updated"


@pytest.mark.asyncio
async def test_delete_user_success(client: AsyncClient, unique_email: str, valid_password: str) -> None:
    """Verify that a user can be successfully deleted."""
    # Setup: Create a user
    create_resp = await client.post("/v1/users/", json={"email": unique_email, "password": valid_password})
    user_id = create_resp.json()["id"]

    # Action: Delete the user
    delete_resp = await client.delete(f"/v1/users/{user_id}")
    assert delete_resp.status_code == status.HTTP_204_NO_CONTENT

    # Verification: Try to fetch the deleted user
    fetch_resp = await client.get(f"/v1/users/{user_id}")
    assert fetch_resp.status_code == status.HTTP_404_NOT_FOUND
