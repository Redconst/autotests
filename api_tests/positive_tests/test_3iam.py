import requests
import pytest
import countries as countries
import jwt
import datetime
from datetime import datetime
import ipaddress
import time
import datetime
import pytz
from requests_toolbelt.utils import dump
import requests


test_iam_user = ["zq6vhxfw0h@zvvzuv.com", "ztcMq2/ru5g2WWXVh}8{"]
onprem_user = ["test-user@example.com", "9SIWbKWrBcosLDKmM6caE51gf"]


def auth(bearer_token):
    return {"Authorization": f"Bearer {bearer_token}", "Cache-Control": "no-store"}


def login(iam_host, user=test_iam_user):  # сюда пихать юзера для онпрема
    response = requests.post(
        iam_host + "/api/login/oauth/access_token",
        {},
        {
            "grant_type": "password",
            "client_id": "SolarCloud",
            "username": user[0],
            "password": user[1],
        },
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    token = response.json()["access_token"]
    decoded_header = jwt.get_unverified_header(token)
    decoded_payload = jwt.decode(token, options={"verify_signature": False})
    assert decoded_header["typ"] == "JWT", (
        "Ошибка в typ токена, пришло - " + decoded_header["typ"] + "  ожидалось - 'JWT'"
    )
    assert decoded_header["kid"] == "JWT-SolarCloud", (
        "Ошибка в kid токена, пришло - "
        + decoded_header["typ"]
        + "  ожидалось - 'JWT-SolarCloud'"
    )
    # assert datetime.datetime.fromtimestamp(decoded_payload["iat"]) == formatTime(datetime.datetime.now(pytz.timezone("UTC")))
    # assert (len(token) >= 1070), "Ошибка в длине токена, пришло - " + str(len(token)) + "  ожидалось - 1081"
    assert decoded_payload["email"] == test_iam_user[0], (
        "Ошибка в email токена, пришло - "
        + decoded_payload["email"]
        + "  ожидалось - "
        + "zq6vhxfw0h@zvvzuv.com"
    )

    return response.json()


# на препроде не пройдет !!! iam для онпрема
def test_logout(host, iam):
    # запросили токен
    token = login(iam)["access_token"]
    r_token = login(iam)["refresh_token"]
    # выполнили логаут
    response = requests.post(
        iam + "/api/logout", {"id_token_hint": token}, {}, headers=auth(token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    # запросили список ресурсов чтобы проверить что токен не действительный
    response = requests.get(host + "/api/resource/v1/", {}, headers=auth(token))
    assert response.status_code == 401, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 401"
    )
    assert response.json() == {"detail": "Not authenticated."}
    token2 = login(iam)["access_token"]
    r_token2 = login(iam)["refresh_token"]
    # проверили что токены разные
    assert token != token2
    assert r_token != r_token2
    # запросили список ресурсов чтобы проверить что токен действительный
    response = requests.get(host + "/api/resource/v1/", {}, headers=auth(token2))
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 401"
    )


def test_changePassword(iam):
    # запрашиваем токен
    token = login(iam)
    # меняем пароль
    response = requests.post(
        iam + "/api/set-password",
        {},
        {"newPassword": test_iam_user[1] + "1", "oldPassword": test_iam_user[1]},
        headers=auth(token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    # пытаемся авторизоваться со старым паролем
    response = requests.post(
        iam + "/api/login/oauth/access_token",
        {},
        {
            "grant_type": "password",
            "client_id": "SolarCloud",
            "username": test_iam_user[0],
            "password": test_iam_user[1],
        },
    )
    assert response.status_code == 400, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )

    # пытаемся авторизоваться с новым паролем
    response = requests.post(
        iam + "/api/login/oauth/access_token",
        {},
        {
            "grant_type": "password",
            "client_id": "SolarCloud",
            "username": test_iam_user[0],
            "password": test_iam_user[1] + "1",
        },
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    token = response.json()["access_token"]
    # меняем пароль обратно
    response = requests.post(
        iam + "/api/set-password",
        {},
        {"newPassword": test_iam_user[1], "oldPassword": test_iam_user[1] + "1"},
        headers=auth(token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
