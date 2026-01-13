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


def get_ip(mask):
    ipslist = []
    # pow(2,32)-1
    for i in range(pow(2, 12)):
        a = ipaddress.ip_address(i)
        ipslist.append(str(a) + "/" + str(mask))

    return ipslist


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


def greyips(iam_host, host, login):
    token = get_token(iam_host, login[0], login[1])
    # создали ресурс и протекшен
    domains = [{"url": "battle.fr"}]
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
    ipslist = get_ip(32)
    for j in range(len(ipslist)):
        address = ipaddress.ip_network(ipslist[j])
        if address.is_private == True:
            response = requests.post(
                host
                + "/api/protection/v1/"
                + str(local_resource_id)
                + "/list/"
                + "black/",
                {},
                [{"ip_data": ipslist[j]}],
                headers=auth(token),
            )
            # id_1 = id_1 + 1
            assert response.status_code == 400, (
                "Ошибка в статус коде, пришло - "
                + str(response.status_code)
                + str(response.url)
                + str(dump.dump_all(response).decode("utf-8"))
                + " ожидалось - 400"
            )
            print(ipslist[j])
    response = requests.delete(
        host + "/api/resource/v1/" + str(local_resource_id), headers=auth(token)
    )
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - 204"
    )
