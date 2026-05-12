import pytest
from fastapi.testclient import TestClient

from app.api import app

client = TestClient(app)


@pytest.mark.parametrize(
    ("method", "url", "role", "payload", "expected"),
    [
        ("post", "/assets", "viewer", {"id": "C1", "name": "Crane", "owner": "SiteA"}, 403),
        ("post", "/assets", "editor", {"id": "C2", "name": "Crane", "owner": "SiteA"}, 200),
        ("post", "/assets", "admin", {"id": "C3", "name": "Crane", "owner": "SiteA"}, 200),
        ("patch", "/assets/A1/status", "viewer", {"status": "in_use"}, 403),
        ("patch", "/assets/A1/status", "editor", {"status": "in_use"}, 200),
        ("post", "/assets/A1/transfer", "viewer", {"to_owner": "SiteB"}, 403),
        ("post", "/assets/A1/transfer", "admin", {"to_owner": "SiteB"}, 200),
    ],
)
def test_permission_matrix(
    auth_headers, method: str, url: str, role: str, payload: dict, expected: int
) -> None:
    if url != "/assets":
        client.post(
            "/assets",
            json={"id": "A1", "name": "Crane", "owner": "SiteA"},
            headers=auth_headers("admin"),
        )
    res = getattr(client, method)(url, json=payload, headers=auth_headers(role))
    assert res.status_code == expected
