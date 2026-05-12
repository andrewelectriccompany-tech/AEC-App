from fastapi.testclient import TestClient

from app.api import app

client = TestClient(app)


def test_create_asset_validation_errors(auth_headers) -> None:
    bad = client.post(
        "/assets",
        json={"id": "", "name": "x", "owner": ""},
        headers=auth_headers("admin"),
    )
    assert bad.status_code == 422


def test_status_update_validation_errors(auth_headers) -> None:
    client.post(
        "/assets",
        json={"id": "A1", "name": "Crane", "owner": "SiteA"},
        headers=auth_headers("admin"),
    )
    bad = client.patch(
        "/assets/A1/status",
        json={"status": "not-real"},
        headers=auth_headers("admin"),
    )
    assert bad.status_code == 422


def test_transfer_validation_errors(auth_headers) -> None:
    client.post(
        "/assets",
        json={"id": "A2", "name": "Loader", "owner": "SiteA"},
        headers=auth_headers("admin"),
    )
    bad = client.post("/assets/A2/transfer", json={"to_owner": ""}, headers=auth_headers("admin"))
    assert bad.status_code == 422
