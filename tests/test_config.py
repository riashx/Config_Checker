from config import validate_config


def test_validate_config_success() -> None:
    env = {
        "APP_NAME": "config-checker",
        "APP_ENV": "prod",
        "DEBUG": "false",
        "HOST": "0.0.0.0",
        "PORT": "8000",
        "DATABASE_URL": "postgresql://user:pass@localhost:5432/db",
        "LOG_LEVEL": "INFO",
    }

    config, errors = validate_config(env)

    assert errors == []
    assert config is not None
    assert config.app_name == "config-checker"
    assert config.env == "prod"
    assert config.debug is False
    assert config.host == "0.0.0.0"
    assert config.port == 8000
    assert config.log_level == "INFO"


def test_validate_config_missing_values() -> None:
    config, errors = validate_config({})

    assert config is None
    assert len(errors) == 7
    fields = {error.field for error in errors}
    assert fields == {
        "APP_NAME",
        "APP_ENV",
        "DEBUG",
        "HOST",
        "PORT",
        "DATABASE_URL",
        "LOG_LEVEL",
    }


def test_validate_config_invalid_values() -> None:
    env = {
        "APP_NAME": "config-checker",
        "APP_ENV": "qa",
        "DEBUG": "not-bool",
        "HOST": "localhost",
        "PORT": "99999",
        "DATABASE_URL": "http://not-a-db-url",
        "LOG_LEVEL": "TRACE",
    }

    config, errors = validate_config(env)

    assert config is None
    assert len(errors) == 5
    by_field = {error.field: error for error in errors}

    assert by_field["APP_ENV"].code == "invalid_choice"
    assert by_field["DEBUG"].code == "invalid_bool"
    assert by_field["PORT"].code == "invalid_port"
    assert by_field["DATABASE_URL"].code == "invalid_url"
    assert by_field["LOG_LEVEL"].code == "invalid_choice"
