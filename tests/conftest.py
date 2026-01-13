import json

import pytest
import logging
import time

from src.core.config_loader import load_config
from src.clients.users_client import UsersClient
from src.clients.posts_client import PostsClient
from src.clients.comments_client import CommentsClient
from src.core.logger import get_logger

from src.clients.albums_client import AlbumsClient


@pytest.fixture(scope="session")
def config(pytestconfig):
    """
    Session-level fixture that loads the global configuration.

    Returns:
        dict containing base_url, timeout, and log_level
    """
    env = pytestconfig.getoption("--env")
    return load_config()


@pytest.fixture(scope="session")
def test_data():
    """
    Session-level fixture that loads test data from data/test_data.json.
    """
    with open("data/test_data.json", encoding="utf-8") as f:
        return json.load(f)


@pytest.fixture
def users_client(config):
    """
    Create and return a UsersClient instance.
    """
    return UsersClient(
        base_url=config["base_url"],
        timeout=config["timeout"],
    )


@pytest.fixture
def posts_client(config):
    """
    Create and return a PostsClient instance.
    """
    return PostsClient(
        base_url=config["base_url"],
        timeout=config["timeout"],
    )


@pytest.fixture
def comments_client(config):
    """
    Create and return a CommentsClient instance.
    """
    return CommentsClient(
        base_url=config["base_url"],
        timeout=config["timeout"],
    )


def pytest_runtest_setup(item):
    """
    Called before each test.
    Logs the start of the test execution.
    """
    logger = get_logger("TEST")
    logger.info(f"=== START {item.name} ===")



def pytest_runtest_teardown(item, nextitem):
    """
    Called after each test.
    Logs the end of the test execution.
    """
    logger = get_logger("TEST")
    logger.info(f"=== END {item.name} ===")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_call(item):
    marker = item.get_closest_marker("timeout")
    if not marker:
        yield
        return

    timeout_seconds = marker.args[0]
    logger = get_logger("TIMEOUT")

    start_time = time.time()
    yield  # pytest runs the test HERE
    duration = time.time() - start_time

    if duration > timeout_seconds:
        message = (
            f"Test '{item.name}' exceeded timeout: "
            f"{duration:.2f}s > {timeout_seconds}s"
        )
        logger.error(message)
        pytest.fail(message, pytrace=False)


@pytest.fixture
def albums_client(config):
    return AlbumsClient(
        base_url=config["base_url"],
        timeout=config["timeout"],
    )

def pytest_addoption(parser):
    parser.addoption(
        "--env",
        action="store",
        default="DEV",
        help="Environment to run tests against (DEV, QA, PROD)",
    )


