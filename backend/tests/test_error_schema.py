from fastapi.testclient import TestClient

from app.api import app

client = TestClient(app)


def test_http_error_schema_shape() -> None:
    res = client.get('/assets/missing', headers={'Authorization': 'Bearer invalid'})
    body = res.json()
    assert res.status_code == 401
    assert 'error' in body
    assert {'code', 'message'}.issubset(body['error'].keys())


def test_validation_error_schema_shape(auth_headers) -> None:
    res = client.post(
        '/assets',
        json={'id': '', 'name': 'x', 'owner': ''},
        headers=auth_headers('admin'),
    )
    body = res.json()
    assert res.status_code == 422
    assert body['error']['code'] == 'validation_error'
    assert isinstance(body['detail'], list)
