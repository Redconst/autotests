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


def auth(bearer_token):
    return {"Authorization": f"Bearer {bearer_token}", "Cache-Control": "no-store"}


def get_token(iam_host, login, password):
    response = requests.post(
        iam_host + "/api/login/oauth/access_token",
        {},
        {
            "grant_type": "password",
            "client_id": "SolarCloud",
            "password": password,
            "username": login,
        },
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    return response.json()["access_token"]


@pytest.mark.parametrize(
    "login,password,AntiDDoS,BotShield,WAF,is_protection,is_tariff,AntiDDoS_status,BotShield_status,WAF_status",
    [
        (
            "d5ensm203u@smykwb.com",
            "ztcMq2/ru5g2WWXVh}8{",
            True,
            True,
            True,
            False,
            False,
            403,
            403,
            403,
        ),  # тарифа нет
        (
            "64v2nbrzeh@dygovil.com",
            "ztcMq2/ru5g2WWXVh}8{",
            False,
            True,
            True,
            True,
            True,
            200,
            403,
            403,
        ),  # базовый тариф - только AntiDDoS
        (
            "9nehpp21px@osxofulk.com",
            "ztcMq2/ru5g2WWXVh}8{",
            False,
            False,
            True,
            True,
            True,
            200,
            200,
            403,
        ),  # оптимальный тариф - только AntiDDoS и BotShield
        (
            "rkmionph9b@zvvzuv.com",
            "ztcMq2/ru5g2WWXVh}8{",
            False,
            False,
            False,
            True,
            True,
            200,
            200,
            200,
        ),  # продвинутый тариф - AntiDDoS, BotShield, WAF
    ],
)
def test_userStatus(
    iam,
    host,
    login,
    password,
    AntiDDoS,
    BotShield,
    WAF,
    is_protection,
    is_tariff,
    AntiDDoS_status,
    BotShield_status,
    WAF_status,
):
    # запрашиваем токен пользователя
    token = get_token(iam, login, password)
    decoded_header = jwt.get_unverified_header(token)
    decoded_payload = jwt.decode(token, options={"verify_signature": False})
    # чекаем базовые данные токена + данные о сервисах
    assert decoded_header["typ"] == "JWT", (
        "Ошибка в typ токена, пришло - " + decoded_header["typ"] + "  ожидалось - 'JWT'"
    )
    assert decoded_header["kid"] == "JWT-SolarCloud", (
        "Ошибка в kid токена, пришло - "
        + decoded_header["typ"]
        + "  ожидалось - 'JWT-SolarCloud'"
    )
    assert decoded_payload["services"]["AntiDDoS"]["isDisabled"] == AntiDDoS
    assert decoded_payload["services"]["BotShield"]["isDisabled"] == BotShield
    assert decoded_payload["services"]["WAF"]["isDisabled"] == WAF
    # запрашиваем статус пользователя
    response = requests.get(host + "/api/resource/v1/user_status/", headers=auth(token))
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - 200"
    )
    assert response.json()["is_resource"] == False, (
        "Ошибка в теле ответа, пришло - "
        + str(response.json()["is_resource"])
        + " ожидалось - False"
    )
    assert response.json()["is_protection"] == False, (
        "Ошибка в теле ответа, пришло - "
        + str(response.json()["is_protection"])
        + " ожидалось - False"
    )
    assert response.json()["is_tariff"] == is_tariff, (
        "Ошибка в теле ответа, пришло - "
        + str(response.json()["is_tariff"])
        + " ожидалось - "
        + str(is_tariff)
    )
    # создали ресурс и протекшен
    domains = [{"url": "battle.co"}]
    response = requests.post(
        host + "/api/resource/v1/",
        {},
        {"name": "auto_test_resource2", "domains": domains},
        headers=auth(token),
    )
    # assert response.json() == 0
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - 201"
    )
    local_resource_id = response.json()["id"]
    origins = [
        {
            "data": "52.16.25.241",
            "weight": "50",
            "fail_timeout": "1",
            "max_fails": "1",
            "mode": "primary",
            "target_port": 0,
        }
    ]
    response = requests.post(
        host + "/api/protection/v1/" + str(local_resource_id),
        {},
        {
            "geoip_mode": "disabled",
            "redirect_to_https_enabled": True,
            "redirect_from_www_enabled": True,
            "iphash_enabled": False,
            "status": "enabled",
            "origins": origins,
            "is_enabled": False,
        },
        headers=auth(token),
    )
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - 201"
    )

    # хуета
    response = requests.put(
        host + "/api/protection/v1/" + str(local_resource_id),
        json={"is_enabled": False},
        headers=auth(token),
    )

    # запрашиваем статус пользователя
    response = requests.get(host + "/api/resource/v1/user_status/", headers=auth(token))
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - 200"
    )
    assert response.json()["is_resource"] == True, (
        "Ошибка в теле ответа, пришло - "
        + str(response.json()["is_resource"])
        + " ожидалось - True"
    )
    assert response.json()["is_protection"] == is_protection, (
        "Ошибка в теле ответа, пришло - "
        + str(response.json()["is_protection"])
        + " ожидалось - False"
    )
    assert response.json()["is_tariff"] == is_tariff, (
        "Ошибка в теле ответа, пришло - "
        + str(response.json()["is_tariff"])
        + " ожидалось - "
        + str(is_tariff)
    )

    # включаем антиддос
    response = requests.put(
        host + "/api/protection/v1/" + str(local_resource_id),
        json={"is_enabled": True},
        headers=auth(token),
    )
    assert response.status_code == AntiDDoS_status, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - "
        + str(AntiDDoS_status)
    )
    # включаем антибот
    response = requests.put(
        host + "/api/protection/v1/" + str(local_resource_id) + "/bot-shield/",
        json={"is_enabled": True},
        headers=auth(token),
    )
    assert response.status_code == BotShield_status, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - "
        + str(BotShield_status)
    )
    # включаем ваф
    response = requests.put(
        host + "/api/protection/v1/" + str(local_resource_id) + "/waf/",
        json={"is_enabled": True},
        headers=auth(token),
    )
    assert response.status_code == WAF_status, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - "
        + str(WAF_status)
    )

    # запрашиваем статус пользователя
    response = requests.get(host + "/api/resource/v1/user_status/", headers=auth(token))
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - 200"
    )
    assert response.json()["is_resource"] == True, (
        "Ошибка в теле ответа, пришло - "
        + str(response.json()["is_resource"])
        + " ожидалось - "
    )
    assert response.json()["is_protection"] == is_protection, (
        "Ошибка в теле ответа, пришло - "
        + str(response.json()["is_protection"])
        + " ожидалось - "
        + str(is_protection)
    )
    assert response.json()["is_tariff"] == is_tariff, (
        "Ошибка в теле ответа, пришло - "
        + str(response.json()["is_tariff"])
        + " ожидалось - "
        + str(is_tariff)
    )

    # удаляем ресурс
    response = requests.delete(
        host + "/api/resource/v1/" + str(local_resource_id), headers=auth(token)
    )
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - 204"
    )
