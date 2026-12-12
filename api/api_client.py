import requests
from playwright.sync_api import sync_playwright
from config.config import TIMEOUT


class APIClient:
    def __init__(self, playwright, base_url):
        self.base_url = base_url
        self.request = playwright.request.new_context(base_url=self.base_url, timeout=TIMEOUT)

    def get(self, endpoint):
        url = f"{self.base_url}/{endpoint}"
        response = self.request.get(url, timeout=TIMEOUT)
        response.json()
        return response
    def post(self, endpoint, data):
        url = f"{self.base_url}/{endpoint}"
        response = self.request.post(url, json=data, timeout=TIMEOUT)
        response.json()
        return response
    def put(self, endpoint, data):
        url = f"{self.base_url}/{endpoint}"
        response = self.request.put(url, json=data, timeout=TIMEOUT)
        response.json()
        return response
    def delete(self, endpoint):
        url = f"{self.base_url}/{endpoint}"
        response = self.request.delete(url, timeout=TIMEOUT)
        response.json()
        return response
    def patch(self, endpoint, data):
        url = f"{self.base_url}/{endpoint}"
        response = self.request.patch(url, json=data, timeout=TIMEOUT)
        response.json()
        return response
    def close(self):
        self.request.dispose()