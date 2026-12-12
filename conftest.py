import pytest
from playwright.sync_api import sync_playwright
from api.api_client import APIClient
from config.config import BASE_URL, TIMEOUT


@pytest.fixture(scope="session")
def playwright():
    with sync_playwright() as p:
        yield p


@pytest.fixture(scope="session")
def api_client(playwright):
        client = APIClient(playwright, base_url=BASE_URL)
        yield client
        client.close()