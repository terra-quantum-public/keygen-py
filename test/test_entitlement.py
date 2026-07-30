import datetime

import pytest

from config_fixture import keygen_config


def test_imports():
    from keygen_sh.entitlement import Entitlement
    assert Entitlement


@pytest.mark.asyncio
async def test_entitlement_getters(keygen_config):
    from keygen_sh import validate

    l = await validate([], [])
    entitlements = await l.entitlements()

    for e in entitlements:
        assert isinstance(e.id, str)
        assert isinstance(e.code, str)
        assert e.name is None or isinstance(e.name, str)
        assert isinstance(e.created, datetime.datetime)
        assert isinstance(e.updated, datetime.datetime)
