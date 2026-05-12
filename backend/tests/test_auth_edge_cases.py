import jwt
from fastapi.testclient import TestClient

from app.api import app
from app.auth import create_access_token
from app.settings import settings

client = TestClient(app)


def test_missing_credentials_returns_401() -> None:
    res = client.get('/assets')
    assert res.status_code == 401
    assert res.json()['error']['code'] == 'missing_credentials'


def test_malformed_authorization_header_returns_401() -> None:
    res = client.get('/assets', headers={'Authorization': 'Token abc'})
    assert res.status_code == 401
    assert res.json()['error']['code'] == 'invalid_authorization_header'


def test_expired_token_returns_401() -> None:
    token = create_access_token('viewer', expires_minutes=-1)
    res = client.get('/assets', headers={'Authorization': f'Bearer {token}'})
    assert res.status_code == 401
    assert res.json()['error']['code'] == 'invalid_token'


def test_invalid_audience_or_issuer_returns_401() -> None:
    token = jwt.encode(
        {'role': 'viewer', 'aud': 'wrong', 'iss': 'wrong'},
        settings.jwt_secret_key,
        algorithm=settings.jwt_algorithm,
    )
    res = client.get('/assets', headers={'Authorization': f'Bearer {token}'})
    assert res.status_code == 401


def test_missing_role_claim_returns_401() -> None:
    token = jwt.encode(
        {'aud': 'aec-app-api', 'iss': 'aec-app'},
        settings.jwt_secret_key,
        algorithm=settings.jwt_algorithm,
    )
    res = client.get('/assets', headers={'Authorization': f'Bearer {token}'})
    assert res.status_code == 401


def test_not_before_in_future_returns_401() -> None:
    from datetime import UTC, datetime, timedelta

    token = jwt.encode(
        {
            'role': 'viewer',
            'aud': 'aec-app-api',
            'iss': 'aec-app',
            'nbf': datetime.now(UTC) + timedelta(minutes=5),
            'exp': datetime.now(UTC) + timedelta(minutes=10),
        },
        settings.jwt_secret_key,
        algorithm=settings.jwt_algorithm,
    )
    res = client.get('/assets', headers={'Authorization': f'Bearer {token}'})
    assert res.status_code == 401


def test_missing_subject_claim_returns_401() -> None:
    token = jwt.encode(
        {'role': 'viewer', 'aud': 'aec-app-api', 'iss': 'aec-app'},
        settings.jwt_secret_key,
        algorithm=settings.jwt_algorithm,
    )
    res = client.get('/assets', headers={'Authorization': f'Bearer {token}'})
    assert res.status_code == 401
