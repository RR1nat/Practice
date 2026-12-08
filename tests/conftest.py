import os

import httpx
import pytest


@pytest.fixture
def http():
    with httpx.Client(
        base_url= "https://reqres.in/api",
        headers = {"x-api-key": os.environ["REQRES_API_KEY"]},
        timeout = 10,
    ) as client:
            yield client