import configparser


def load_config(env: str = "DEV") -> dict:
    """
    Load configuration for the given environment.
    """

    parser = configparser.ConfigParser()
    parser.read("config/config.ini", encoding="utf-8")

    if env not in parser:
        raise ValueError(
            f"Environment '{env}' not found in config.ini"
        )

    config = parser[env]

    return {
        "base_url": config["base_url"],
        "timeout": int(parser["DEFAULT"].get("timeout", 10)),
        "log_level": parser["DEFAULT"].get("log_level", "INFO"),
    }
