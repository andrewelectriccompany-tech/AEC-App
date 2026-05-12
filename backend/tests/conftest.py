import pytest

from app.auth import Role, create_access_token
from app.db import Base, engine


def pytest_runtest_setup(item):
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


@pytest.fixture
def auth_headers():
    def _factory(role: Role) -> dict[str, str]:
        token = create_access_token(role)
        return {"Authorization": f"Bearer {token}"}

    return _factory
