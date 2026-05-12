from fastapi.testclient import TestClient

from app.api import app
from app.settings import settings

client = TestClient(app)


def test_token_issuer_enabled_when_flag_true() -> None:
    original = settings.allow_dev_token_issuer
    settings.allow_dev_token_issuer = True
    try:
        res = client.post('/auth/token', json={'role': 'admin'})
    finally:
        settings.allow_dev_token_issuer = original
    assert res.status_code == 200
    assert 'access_token' in res.json()


def test_token_issuer_disabled_when_flag_false() -> None:
    original = settings.allow_dev_token_issuer
    settings.allow_dev_token_issuer = False
    try:
        res = client.post('/auth/token', json={'role': 'admin'})
    finally:
        settings.allow_dev_token_issuer = original
    assert res.status_code == 403
    assert res.json()['error']['code'] == 'forbidden'
