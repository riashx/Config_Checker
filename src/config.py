#define schema x loader logic

import os
from dataclasses import dataclass
from typing import Any, Dict, Mapping

@dataclass(frozen=True)
class ConfigError:
    """ A single validation error for one configuration field..."""
    field: str
    message: str
    code: str
    value: Any

@dataclass(frozen=True)
class ValidConfig:
    """Validated application configuration..."""

    app_name: str
    env: str
    debug: bool
    database_url: str
    log_levell: str

ALLOWED_ENVS = {"dev", "staging", "prod"}
ALLOWED_LOG_LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR"}

def parse_bool(raw: str) -> bool:
    value = raw.strip().lower()
    if value in {"1", "true", "yes", "on"}:
        return True
    if value in {"0", "false", "no", "off"}:
        return False
    raise ValueError("expected a bool")


from typing import Mapping

def required_text(
    name: str,
    env: Mapping[str, str],
    errors: list[ConfigError]
) -> str | None:
    raw = env.get(name)
    if raw is None or not raw.strip():
        errors.append(
            ConfigError(
                field=name,
                code="missing",
                message=f"{name} is required",
                value=raw,
            )
        )
        return None
    return raw.strip()

def validate_config(env: Mapping[str, str] | None = None) -> tuple[ValidConfig | None, list [ConfigError]]:
    """Validate env variables and return typed config + structured errors..."""

    source = env or os.environ
    errors: list[ConfigError] = []

    app_name = required_text("APP_NAME", source, errors)
    app_env = required_text("APP_ENV", source, errors)
    debug_raw = required_text("DEBUG", source, errors)
    host = required_text("HOST", source, errors)
    port_raw = required_text("PORT", source, errors)
    database_url = required_text("DATABASE_URL", source, errors)
    log_level = required_text("LOG_LEVEL", source, errors)

    debug: bool | None = None
    port : int | None = None

    if app_env and app_env not in ALLOWED_ENVS:
        errors.append(
            ConfigError(
                field="APP_ENV",
                code="invalid_choice",
                message=f"APP_ENV must be one of {sorted(ALLOWED_ENVS)}",
                value=app_env,
            )
        )
    
    if debug_raw:
        try:
            debug = parse_bool(debug_raw)
        except ValueError:
            errors.append(
                ConfigError(
                    field="DEBUG",
                    code="invalid_choice",
                    message=f"DEBUG must be one of {sorted(ALLOWED_ENVS)}",
                    value=debug_raw,
                )
            )

    if port_raw:
        try:
            port = int(port_raw)
            if not (1 <= port <=  65535):
                raise ValueError
        except ValueError:
            errors.append(
                ConfigError(
                    field="PORT",
                    code="invalid_port",
                    message="PORT must be an integerr between 1 and 65535",
                    value=port_raw,
                )
            )
    
    if database_url and not database_url.startswith(("postgres://", "postgresql://", "sqlite://", "mysql://")):
        errors.append(
            ConfigError(
                field="DATABASE_URL",
                code="invalid_url",
                message="DATABASE_URL must start with postgres://, postgresql://, sqlite://, or mysql://",
                value=database_url,
            )
        )

    if log_level and log_level not in ALLOWED_LOG_LEVELS:
        errors.append(
            ConfigError(
                field="LOG_LEVEL",
                code="invalid_choice",
                message=f"LOG_LEVEL must be one of {sorted(ALLOWED_LOG_LEVELS)}",
                value=log_level,
            )
        )

    if errors:
        return None, errors

    config = ValidConfig(
        app_name=app_name or "",
        env=app_env or "",
        debug=bool(debug),
        host=host or "",
        port=port or 0,
        database_url=database_url or "",
        log_level=log_level or "",
    )
    return config, []