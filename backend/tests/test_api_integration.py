from fastapi.testclient import TestClient

from app.api import app

client = TestClient(app)


def test_asset_crud_and_permissions(auth_headers) -> None:
    payload = {"id": "A100", "name": "Bulldozer", "owner": "YardA"}
    assert client.post("/assets", json=payload, headers=auth_headers("viewer")).status_code == 403
    assert client.post("/assets", json=payload, headers=auth_headers("editor")).status_code == 200
    assert client.get("/assets/A100", headers=auth_headers("viewer")).status_code == 200


def test_list_update_delete(auth_headers) -> None:
    payload = {"id": "A110", "name": "Crane", "owner": "SiteA"}
    client.post("/assets", json=payload, headers=auth_headers("admin"))
    list_resp = client.get("/assets", headers=auth_headers("viewer"))
    assert list_resp.status_code == 200
    assert len(list_resp.json()) >= 1

    update = client.put(
        "/assets/A110",
        json={"id": "A110", "name": "Crane X", "owner": "SiteB"},
        headers=auth_headers("editor"),
    )
    assert update.status_code == 200
    assert update.json()["owner"] == "SiteB"

    assert client.delete("/assets/A110", headers=auth_headers("editor")).status_code == 403
    assert client.delete("/assets/A110", headers=auth_headers("admin")).status_code == 204


def test_duplicate_asset_rejected(auth_headers) -> None:
    payload = {"id": "A300", "name": "Loader", "owner": "YardC"}
    assert client.post("/assets", json=payload, headers=auth_headers("admin")).status_code == 200
    assert client.post("/assets", json=payload, headers=auth_headers("admin")).status_code == 409


def test_transfer_workflow(auth_headers) -> None:
    client.post(
        "/assets",
        json={"id": "A200", "name": "Excavator", "owner": "SiteA"},
        headers=auth_headers("admin"),
    )
    res = client.post(
        "/assets/A200/transfer",
        json={"to_owner": "SiteB"},
        headers=auth_headers("editor"),
    )
    assert res.status_code == 200
    assert res.json()["owner"] == "SiteB"


def test_transfer_from_retired_rejected(auth_headers) -> None:
    client.post(
        "/assets",
        json={"id": "A400", "name": "Dozer", "owner": "SiteA"},
        headers=auth_headers("admin"),
    )
    client.patch("/assets/A400/status", json={"status": "retired"}, headers=auth_headers("admin"))
    res = client.post(
        "/assets/A400/transfer",
        json={"to_owner": "SiteZ"},
        headers=auth_headers("admin"),
    )
    assert res.status_code == 409


def test_not_found_and_bad_role(auth_headers) -> None:
    assert client.get("/assets/missing", headers=auth_headers("viewer")).status_code == 404
    bad = client.get("/assets/missing", headers={"Authorization": "Bearer invalid"})
    assert bad.status_code == 401


def test_status_update_and_invalid_transition(auth_headers) -> None:
    client.post(
        "/assets",
        json={"id": "A500", "name": "Compactor", "owner": "SiteA"},
        headers=auth_headers("admin"),
    )
    ok = client.patch(
        "/assets/A500/status", json={"status": "in_use"}, headers=auth_headers("editor")
    )
    assert ok.status_code == 200

    client.patch("/assets/A500/status", json={"status": "retired"}, headers=auth_headers("admin"))
    bad = client.patch(
        "/assets/A500/status", json={"status": "available"}, headers=auth_headers("admin")
    )
    assert bad.status_code == 409


def test_list_pagination_and_order(auth_headers) -> None:
    for asset_id in ["A003", "A001", "A002"]:
        client.post(
            "/assets",
            json={"id": asset_id, "name": f"Asset {asset_id}", "owner": "SiteA"},
            headers=auth_headers("admin"),
        )
    page = client.get('/assets?limit=2&offset=0', headers=auth_headers('viewer'))
    assert page.status_code == 200
    ids = [row['id'] for row in page.json()]
    assert ids == ["A001", "A002"]

    bad = client.get('/assets?limit=0', headers=auth_headers('viewer'))
    assert bad.status_code == 400
