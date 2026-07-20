import pytest

from config_fixture import keygen_config


def test_imports():
    from keygen_sh.certificate import Certificate
    assert Certificate


@pytest.mark.asyncio
async def test_certificate_getters(keygen_config):
    from keygen_sh import validate

    l = await validate([], [])
    lf = await l.checkout()
    cert = lf.build_cert()

    assert isinstance(cert.enc, str) and cert.enc
    assert isinstance(cert.sig, str) and cert.sig
    assert isinstance(cert.alg, str) and cert.alg
