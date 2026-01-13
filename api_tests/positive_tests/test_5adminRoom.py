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
import random
from bs4 import BeautifulSoup

global access_token
global refresh_token
global user_id
global user_createdIp
global email


def auth(bearer_token):
    return {
        "Authorization": f"Bearer {bearer_token}",
        "Cache-Control": "no-store",
        "Host": "iam.p.rtsl.onl",
    }


# админ не может в ресейлерский, а только в админский, обычный юзер, только в ресейлейский но не в админский
def test_access_token(iam, admin_user):
    response = requests.post(
        iam + "/api/login/oauth/access_token",
        {},
        {
            "grant_type": "password",
            "client_id": "SolarCloud",
            "username": admin_user["login"],
            "password": admin_user["password"],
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
    assert decoded_payload["email"] == admin_user[0], (
        "Ошибка в email токена, пришло - "
        + decoded_payload["email"]
        + "  ожидалось - "
        + admin_user[0]
    )
    assert decoded_payload["isAdmin"] == True, (
        "Ошибка в isAdmin токена, пришло - "
        + decoded_payload["isAdmin"]
        + "  ожидалось - "
        + True
    )

    global access_token
    access_token = token
    global refresh_token
    refresh_token = response.json()["refresh_token"]


def test_capcha(admin_host, client_id="SolarCloud"):
    response = requests.get(
        admin_host + "/api/captcha/" + client_id, {}, headers={"Host": "iam.p.rtsl.onl"}
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    assert response.json()["status"] == "ok", (
        "Ошибка в статусе, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 'ok'"
    )
    assert response.json()["data"]["type"] != None, (
        "Ошибка в типе капчи, пришло - "
        + str(response.json()["data"]["type"])
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 'ok'"
    )
    assert response.json()["data"]["captchaId"] != None, (
        "Ошибка в id капчи, пришло - "
        + str(response.json()["data"]["captchaId"])
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 'ok'"
    )
    assert response.json()["data"]["captchaImage"] != None, (
        "Ошибка в изображении капчи, пришло - "
        + str(response.json()["data"]["captchaImage"])
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 'ok'"
    )


def test_organization(admin_host):
    response = requests.get(
        admin_host + "/api/organization/", {}, headers=auth(access_token)
    )
    # assert response.url == 0
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    assert response.json() == {
        "status": "ok",
        "msg": "",
        "sub": "",
        "name": "",
        "data": {
            "client_id": "SolarCloud",
            "displayName": "Built-in Organization",
            "whiteLabel": {
                "labels": {
                    "title": {
                        "ru": "Solar Space панель управления",
                        "en": "Solar Space Control Panel",
                    },
                    "welcome": {
                        "ru": "Добро пожаловать в Solar Space",
                        "en": "Welcome to Solar Space",
                    },
                },
                "contacts": {"support": "test-cloud-support@rt-solar.ru"},
                "colors": {"primary": "#fe6e36", "on-primary": "#ffffff"},
                "copyright": "Solar Space © 2024",
            },
            "platformUrls": [
                "http://localhost:4200",
                "http://solar.cp.local",
                "http://solar.cp.local:4200",
                "https://staging.p.rtsl.onl",
                "https://control-panel.p.rtsl.onl",
                "http://localhost:4300",
                "https://admin-panel.p.rtsl.onl",
            ],
        },
        "data2": None,
    }, (
        "Ошибка в структуре ответа, пришло - "
        + str(response.json())
        + str(dump.dump_all(response).decode("utf-8"))
    )


def test_organizationUser(admin_host):
    global email
    email = f"{random.randint(0, 10000)}automatickuserfor{random.randint(0, 10000)}adminroomtest{random.randint(0, 10000)}@sdf.sdf"
    response = requests.post(
        admin_host + "/api/organization/user",
        {},
        {"email": email},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    assert response.json()["status"] == "ok", (
        "Ошибка в статусе, пришло - "
        + str(response.json()["status"])
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 'ok'"
    )
    assert response.json()["data"]["email"] == email, (
        "Ошибка в email, пришло - "
        + str(response.json()["data"]["email"])
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - "
        + email
    )
    assert response.json()["data"]["isDeleted"] == False, (
        "Ошибка в статусе, пришло - "
        + str(response.json()["data"]["isDeleted"])
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 'false'"
    )
    assert response.json()["data"]["services"] == {}, (
        "Ошибка в сервисах, пришло - "
        + str(response.json()["data"]["services"])
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - {}"
    )

    global user_id
    user_id = response.json()["data"]["id"]
    global user_createdIp
    user_createdIp = response.json()["data"]["createdIp"]

    response = requests.get(
        admin_host + "/api/organization/user/" + user_id, {}, headers=auth(access_token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    assert response.json()["data"]["id"] == user_id, (
        "Ошибка в id, пришло - "
        + str(response.json()["data"]["id"])
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - "
        + user_id
    )
    assert response.json()["data"]["createdIp"] == user_createdIp, (
        "Ошибка в Ip , пришло - "
        + str(response.json()["data"]["createdIp"])
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - "
        + str(user_createdIp)
    )
    assert response.json()["data"]["email"] == email, (
        "Ошибка в email, пришло - "
        + str(response.json()["data"]["email"])
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - "
        + email
    )
    assert response.json()["data"]["services"] == {}, (
        "Ошибка в services, пришло - "
        + str(response.json()["data"]["services"])
        + str(dump.dump_all(response).decode("utf-8"))
    )

    response = requests.get(
        admin_host + "/api/organization/user/", {}, headers=auth(access_token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    for i in range(len(response.json()["data"])):
        anb = response.json()["data"][i]["email"] == email
        if anb == True:
            assert response.json()["data"][i]["id"] == user_id, (
                "Ошибка в id, пришло - "
                + str(response.json()["data"][i]["id"])
                + str(dump.dump_all(response).decode("utf-8"))
                + "   ожидалось - "
                + str(user_id)
            )
            assert response.json()["data"][i]["email"] == email, (
                "Ошибка в email, пришло - "
                + str(response.json()["data"][i]["email"])
                + str(dump.dump_all(response).decode("utf-8"))
                + "   ожидалось - "
                + email
            )
            assert response.json()["data"][i]["services"] == {}, (
                "Ошибка в services, пришло - "
                + str(response.json()["data"][i]["services"])
                + str(dump.dump_all(response).decode("utf-8"))
            )
            break
    if anb == False:
        assert False, "пользователь не найден"


def test_signIn(admin_host, admin_user, frontend_host):
    # выудили токены юзера
    response = requests.get(
        admin_host + "/api/organizations/access_token/" + user_id,
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    user_token = response.json()["access_token"]
    user_Rtoken = response.json()["refresh_token"]

    decoded_header = jwt.get_unverified_header(user_token)
    decoded_payload = jwt.decode(user_token, options={"verify_signature": False})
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
    assert decoded_payload["email"] == email, (
        "Ошибка в email токена, пришло - "
        + decoded_payload["email"]
        + "  ожидалось - "
        + admin_user[0]
    )
    assert decoded_payload["isAdmin"] == False, (
        "Ошибка в isAdmin токена, пришло - "
        + decoded_payload["isAdmin"]
        + "  ожидалось - "
        + True
    )

    response = requests.get(
        frontend_host
        + "/auth/sign-in"
        + (f"?accessToken={user_token}&refreshToken={user_Rtoken}"),
        {},
    )
    # assert response.status_code == response.json()
    assert response.status_code == 200
    page = BeautifulSoup(response.content, "html.parser")
    if frontend_host == "https://control-panel.p.rtsl.onl":
        assert page.title.string == "Control Panel", (
            "Ошибка в заголовке страницы, пришло - "
            + page.title.string
            + "  ожидалось - 'Control Panel'"
        )
    else:
        assert page.title.string == "Solar Space", (
            "Ошибка в заголовке страницы, пришло - "
            + page.title.string
            + "  ожидалось - 'Solar Space'"
        )


def test_refreshToken(iam):
    global refresh_token
    response = requests.post(
        iam + "/api/login/oauth/refresh_token",
        {},
        {
            "grant_type": "refresh_token",
            "client_id": "SolarCloud",
            "refresh_token": refresh_token,
        },
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    token = response.json()["access_token"]
    decoded_header = jwt.get_unverified_header(token)
    decoded_payload = jwt.decode(token, options={"verify_signature": False})
    assert decoded_header["typ"] == "JWT", (
        "Ошибка в typ токена, пришло - " + decoded_header["typ"] + " ожидалось - 'JWT'"
    )
    assert decoded_header["kid"] == "JWT-SolarCloud", (
        "Ошибка в kid токена, пришло - "
        + decoded_header["kid"]
        + " ожидалось - 'JWT-SolarCloud'"
    )
    # assert datetime.datetime.fromtimestamp(decoded_payload["iat"]) == formatTime(datetime.datetime.now(pytz.timezone("UTC")))
    # assert (len(token) >= 1081), "Ошибка в длине токена, пришло - " + str(len(token)) + " ожидалось - 1081"

    global access_token
    access_token = token

    refresh_token = response.json()["refresh_token"]


def test_logout(admin_host, iam, admin_user):
    global access_token
    global refresh_token
    # выполнили логаут
    response = requests.post(
        iam + "/api/logout/",
        {"id_token_hint": access_token},
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    # запросили список ресурсов чтобы проверить что токен не действительный
    response = requests.get(
        admin_host + "/api/organization/user/", {}, headers=auth(access_token)
    )
    assert response.status_code == 400, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 401"
    )
    # assert response.json() == {"detail": "Not authenticated."}
    response = requests.post(
        iam + "/api/login/oauth/access_token",
        {},
        {
            "grant_type": "password",
            "client_id": "SolarCloud",
            "username": admin_user[0],
            "password": admin_user[1],
        },
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    token = response.json()["access_token"]
    r_token = response.json()["refresh_token"]
    # проверили что токены разные
    assert token != access_token
    assert r_token != refresh_token
    # запросили список ресурсов чтобы проверить что токен действительный
    response = requests.get(
        admin_host + "/api/organization/user/", {}, headers=auth(token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )

    access_token = token
    refresh_token = r_token


@pytest.mark.parametrize(
    "AntiDDoS,BotShield,WAF",
    [
        (True, True, True),
        (True, False, True),
        (True, True, False),
        (True, False, False),
        (False, True, True),
        (False, False, True),
        (False, True, False),
        (False, False, False),
    ],
)
def test_services(admin_host, AntiDDoS, BotShield, WAF):
    # запросили список доступных сервисов
    response = requests.get(
        admin_host + "/api/organization/service/", {}, headers=auth(access_token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    assert response.json()["status"] == "ok", (
        "Ошибка в статусе, пришло - "
        + str(response.json()["status"])
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 'ok'"
    )
    assert response.json()["data"] == [
        {"id": "da482f4a-b014-4038-8bdc-cb06ba078af3", "service": "BotShield"},
        {"id": "b58edca2-cea4-43ce-bde0-b7a5db5e90f1", "service": "WAF"},
        {"id": "91920522-8f78-4e86-bdec-5bb0a008209c", "service": "AntiDDoS"},
    ], (
        "Ошибка в сервисах, пришло - "
        + str(response.json()["data"])
        + str(dump.dump_all(response).decode("utf-8"))
    )
    # запросили список сервисов пользователя
    response = requests.get(
        admin_host + "/api/user/" + user_id + "/service/",
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    assert response.json()["status"] == "ok", (
        "Ошибка в статусе, пришло - "
        + str(response.json()["status"])
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 'ok'"
    )
    # assert response.json()["data"] == [], "Ошибка в сервисах, пришло - " +str(response.json()["data"])+ str(dump.dump_all(response).decode('utf-8'))

    # добавляем выключенные сервисы
    response = requests.post(
        admin_host + "/api/user/" + user_id + "/service",
        {},
        [
            {
                "organizationServiceId": "91920522-8f78-4e86-bdec-5bb0a008209c",  # AntiDDoS
                "isDisabled": AntiDDoS,
            },
            {
                "organizationServiceId": "da482f4a-b014-4038-8bdc-cb06ba078af3",  # BotShield
                "isDisabled": BotShield,
            },
            {
                "organizationServiceId": "b58edca2-cea4-43ce-bde0-b7a5db5e90f1",  # WAF
                "isDisabled": WAF,
            },
        ],
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )

    # запросили данные пользователя
    response = requests.get(
        admin_host + "/api/organization/user/" + user_id, {}, headers=auth(access_token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    assert response.json()["data"]["id"] == user_id, (
        "Ошибка в id, пришло - "
        + str(response.json()["data"]["id"])
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - "
        + user_id
    )
    assert response.json()["data"]["services"] == {
        "AntiDDoS": {"isDisabled": AntiDDoS},
        "BotShield": {"isDisabled": BotShield},
        "WAF": {"isDisabled": WAF},
    }, (
        "Ошибка в services, пришло - "
        + str(response.json()["data"]["services"])
        + str(dump.dump_all(response).decode("utf-8"))
    )

    # запросили список сервисов пользователя
    response = requests.get(
        admin_host + "/api/user/" + user_id + "/service/",
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    assert response.json()["status"] == "ok", (
        "Ошибка в статусе, пришло - "
        + str(response.json()["status"])
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 'ok'"
    )
    assert {
        "id": "AntiDDoS/built-in/" + user_id,
        "organizationServiceId": "91920522-8f78-4e86-bdec-5bb0a008209c",
        "isDisabled": AntiDDoS,
    } in response.json()["data"], (
        "Ошибка в сервисах, пришло - "
        + str(response.json()["data"])
        + str(dump.dump_all(response).decode("utf-8"))
    )
    assert {
        "id": "BotShield/built-in/" + user_id,
        "organizationServiceId": "da482f4a-b014-4038-8bdc-cb06ba078af3",
        "isDisabled": BotShield,
    } in response.json()["data"], (
        "Ошибка в сервисах, пришло - "
        + str(response.json()["data"])
        + str(dump.dump_all(response).decode("utf-8"))
    )

    assert {
        "id": "WAF/built-in/" + user_id,
        "organizationServiceId": "b58edca2-cea4-43ce-bde0-b7a5db5e90f1",
        "isDisabled": WAF,
    } in response.json()["data"], (
        "Ошибка в сервисах, пришло - "
        + str(response.json()["data"])
        + str(dump.dump_all(response).decode("utf-8"))
    )
