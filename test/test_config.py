from config_fixture import keygen_config

def test_import():
    from keygen_sh.config import set_config, KeygenConfig
    assert KeygenConfig
    assert set_config

def test_set_config(keygen_config):
    from keygen_sh.config import get_config
    config = get_config()

    assert config.api_url == "https://api.keygen.sh"
    assert config.user_agent is None
    assert config.verify_keygen_signature is True

def test_verify_keygen_signature_getter():
    from keygen_sh.config import KeygenConfig

    config = KeygenConfig(
        api_url="https://api.keygen.sh",
        api_version="v1.7",
        api_prefix="v1",
        account="acct",
        product="prod",
        verify_keygen_signature=False,
    )

    assert config.verify_keygen_signature is False

