## conftest.py

import pytest
from utils.logging_config import setup_logging
from utils.logger import get_logger
from utils.http_client import make_retrying_session
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


def pytest_configure(config):
    # configure logger once per session
    setup_logging()

def pytest_addoption(parser):
    parser.addoption(
        "--base-url",
        action="store",
        default="https://reqres.in/api",
        help="Base URL for API test",
    )


@pytest.fixture(scope="session")
def base_url(pytestconfig):
    return pytestconfig.getoption("--base-url")


@pytest.fixture(scope="session")
def api_client():
    """Session-scoped HTTP client with retries & exponential backoff."""
    session = make_retrying_session(
    total=3,
    backoff_factor=1.0,
    status_forcelist=(429, 500, 502, 503, 504),
    )
    session.headers.update({"Accept": "application/json"})
    return session


@pytest.fixture
def test_logger(request):
    """ Provides a logger named after the test node ID """
    node_id = request.node.nodeid.replace("::", ".")
    return get_logger(f"demo.{node_id}")


@pytest.fixture(scope="session")
def driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()