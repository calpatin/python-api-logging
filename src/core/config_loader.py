import configparser


def load_config() -> dict:
    """
    Read the configuration from config/config.ini and return a dictionary with:

    - base_url
    - timeout
    - log_level
    """

    parser = configparser.ConfigParser()
    parser.read("config/config.ini", encoding="utf-8")

    base_url = parser["DEFAULT"]["base_url"]
    timeout = int(parser["DEFAULT"].get("timeout", 10))
    log_level = parser["DEFAULT"].get("log_level", "DEBUG")

    return {
        "base_url": base_url,
        "timeout": timeout,
        "log_level": log_level,
    }
