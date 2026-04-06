import requests

API_URL = "http://127.0.0.1:8000"


def get(endpoint: str):
    response = requests.get(f"{API_URL}{endpoint}")
    response.raise_for_status()
    return response.json()


def post(endpoint: str, payload: dict):
    response = requests.post(f"{API_URL}{endpoint}", json=payload)
    response.raise_for_status()
    return response.json()