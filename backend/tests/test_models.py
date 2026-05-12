import pytest

from app.models import Asset


def test_valid_asset() -> None:
    a = Asset(id="A1", name="Crane", owner="SiteA")
    a.validate()


@pytest.mark.parametrize(
    ("id", "name", "owner"),
    [("", "Crane", "SiteA"), ("A2", "Cr", "SiteA"), ("A3", "Crane", "")],
)
def test_invalid_asset(id: str, name: str, owner: str) -> None:
    with pytest.raises(ValueError):
        Asset(id=id, name=name, owner=owner).validate()
