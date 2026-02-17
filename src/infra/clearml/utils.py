import os


def setup_clearml_from_dynaconf(
        settings,
        *,
        section: str = "clearml",
        override: bool = False,
) -> None:
    mapping = {
        "api_host": "CLEARML_API_HOST",
        "web_host": "CLEARML_WEB_HOST",
        "files_host": "CLEARML_FILES_HOST",
        "access_key": "CLEARML_API_ACCESS_KEY",
        "secret_key": "CLEARML_API_SECRET_KEY",
        "config_path": "CLEARML_CONFIG_PATH",
    }

    clearml_section = getattr(settings, section, None)
    if not clearml_section:
        raise ValueError(
            f"Секция '{section}' не найдена в настройках. "
            f"Убедитесь, что в вашем файле настроек есть [{section}]"
        )

    for dynaconf_key, env_var in mapping.items():
        value = getattr(clearml_section, dynaconf_key, None)

        if value is None:
            continue

        # Устанавливаем только если переменная ещё не задана или разрешено перезаписывать
        if override or env_var not in os.environ:
            os.environ[env_var] = str(value)
