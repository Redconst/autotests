import pytest
import requests
import jwt
from requests_toolbelt.utils import dump
import requests
from dotenv import load_dotenv
import os


@pytest.fixture()
def common_token(iam=os.getenv("iam_url")):
    response = requests.post(
        iam + "/api/login/oauth/access_token",
        {},
        {
            "grant_type": "password",
            "client_id": "SolarCloud",
            "username": os.getenv("user_login"),
            "password": os.getenv("user_password"),
        },
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    return response.json()
