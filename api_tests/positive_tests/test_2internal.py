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
    return {"Authorization": f"Basic {bearer_token}", "Cache-Control": "no-store"}


@pytest.mark.parametrize(
    "host,token",
    [
        ("https://api.p.rtsl.onl", "YXBpZGRvczpzZGZrQFdzazI="),
        ("https://api.solarspace.pro", "YXBpZGRvczp6RVhYIkdxflBRJ2s3NWc="),
    ],
)
@pytest.mark.parametrize(
    "domain, status, domain_status,idomain_status, name, order, limit, offset",
    [
        ("s-k-test.ru", "disabled", "invalid", "invalid", "123", "domain", "100", "0"),
        ("s-k-test.ru", "enabled", "awaited", "awaited", "ыва", "-domain", "10", "0"),
        (
            "s-k-test.ru",
            "disabled",
            "awaited",
            "awaited",
            "fff",
            "domain_status",
            "1",
            "1",
        ),
        (
            "s-k-test.ru",
            "enabled",
            "success",
            "success",
            "sdf",
            "-domain_status",
            "2",
            "70",
        ),
    ],
)
def test_internalResouses(
    domain,
    status,
    domain_status,
    idomain_status,
    name,
    order,
    limit,
    offset,
    host,
    token,
):
    # подготавливаем тело
    body = {
        "filters": {
            "domain": domain,
            "status": [status],
            "domain_status": [domain_status],
            "idomain_status": [idomain_status],
            "name": name,
            "rname": None,
            "user_uuids": ["3fa85f64-5717-4562-b3fc-2c963f66afa6"],
        },
        "order": [order],
        "limit": limit,
        "offset": offset,
    }
    response = requests.post(
        host + "/api/protection/v1/internal/resource/", {}, body, headers=auth(token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    response = requests.post(
        host + "/api/resource/v1/internal/resource/", {}, body, headers=auth(token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )


@pytest.mark.parametrize(
    "host,token",
    [
        ("https://api.p.rtsl.onl", "YXBpZGRvczpzZGZrQFdzazI="),
        ("https://api.solarspace.pro", "YXBpZGRvczp6RVhYIkdxflBRJ2s3NWc="),
    ],
)
@pytest.mark.parametrize(
    "group_by, metrics,date_start, date_end",
    [
        (
            "all",
            "bandwidth_95ptl",
            "2024-10-03T14:21:37.746Z",
            "2024-11-03T14:21:37.746Z",
        ),
        ("user", "rps", "2024-12-03T11:21:37.746Z", "2024-12-23T14:21:37.746Z"),
    ],
)
def test_internalBilling(group_by, metrics, date_start, date_end, host, token):
    body = {
        "group_by": group_by,
        "metrics": [metrics],
        "date_start": date_start,
        "date_end": date_end,
        "user_uuids": ["3fa85f64-5717-4562-b3fc-2c963f66afa6"],
    }

    # prod
    response = requests.post(
        host + "/api/protection/v1/internal/billing/", {}, body, headers=auth(token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )


@pytest.mark.parametrize(
    "host,token",
    [
        ("https://api.p.rtsl.onl", "YXBpZGRvczpzZGZrQFdzazI="),
        ("https://api.solarspace.pro", "YXBpZGRvczp6RVhYIkdxflBRJ2s3NWc="),
    ],
)
@pytest.mark.parametrize(
    "domain, status, domain_status,idomain_status, name, order, limit, offset, checking_field, checking_value",
    [
        (
            "s-k-test.ru",
            "disabled",
            ["success", "awaited", "invalid"],
            "invalid",
            "123",
            "domain",
            "100",
            "0",
            "status",
            "enabled",
        ),
        (
            "s-k-test.ru",
            "enabled",
            ["success", "awaited", "invalid"],
            "awaited",
            "ыва",
            "-domain",
            "10",
            "0",
            "status",
            "disabled",
        ),
        (
            "s-k-test.ru",
            "disabled",
            ["success", "awaited", "invalid"],
            "success",
            "1235",
            "domain",
            "3",
            "5",
            "domain_status",
            "awaited",
        ),
        (
            "s-k-test.ru",
            "enabled",
            ["success", "awaited", "invalid"],
            "invalid",
            "dsfs",
            "-domain",
            "10",
            "20",
            "domain_status",
            "invalid",
        ),
        (
            "s-k-test.ru",
            "disabled",
            ["success", "awaited", "invalid"],
            "awaited",
            "fff",
            "domain_status",
            "1",
            "1",
            "domain_status",
            "success",
        ),
        (
            "s-k-test.ru",
            "enabled",
            ["success", "awaited", "invalid"],
            "success",
            "sdf",
            "-domain_status",
            "2",
            "70",
            "idomain_status",
            "invalid",
        ),
        (
            "s-k-test.ru",
            "enabled",
            ["success", "awaited", "invalid"],
            "success",
            "sdf",
            "-domain_status",
            "2",
            "70",
            "idomain_status",
            "awaited",
        ),
        (
            "s-k-test.ru",
            "enabled",
            ["success", "awaited", "invalid"],
            "awaited",
            "sdf",
            "-domain_status",
            "2",
            "70",
            "idomain_status",
            "success",
        ),
    ],
)
def test_ResousesStatus(
    domain,
    status,
    domain_status,
    idomain_status,
    name,
    order,
    limit,
    offset,
    checking_field,
    checking_value,
    host,
    token,
):
    # подготавливаем тело
    body = {
        "filters": {
            "domain": domain,
            "status": [status],
            "domain_status": domain_status,
            "idomain_status": [idomain_status],
            "name": name,
            "rname": None,
            "user_uuids": ["3fa85f64-5717-4562-b3fc-2c963f66afa6"],
        },
        "order": [order],
        "limit": limit,
        "offset": offset,
    }

    response = requests.post(
        host + "/api/protection/v1/internal/resource/", {}, body, headers=auth(token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    for i in range(len(response.json()["items"])):
        assert response.json()["items"][i][checking_field] != checking_value

    response = requests.post(
        host + "/api/resource/v1/internal/resource/", {}, body, headers=auth(token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    for i in range(len(response.json()["items"])):
        assert response.json()["items"][i][checking_field] != checking_value


@pytest.mark.parametrize(
    "host,token",
    [
        ("https://api.p.rtsl.onl", "YXBpZGRvczpzZGZrQFdzazI="),
        ("https://api.solarspace.pro", "YXBpZGRvczp6RVhYIkdxflBRJ2s3NWc="),
    ],
)
@pytest.mark.parametrize(
    "group_by, metrics,date_start, date_end, checking_field, checking_value",
    [
        (
            "all",
            "bandwidth_95ptl",
            "2024-10-03T14:21:37.746Z",
            "2024-11-03T14:21:37.746Z",
            "metrics",
            "rps",
        ),
        (
            "user",
            "rps",
            "2024-12-03T11:21:37.746Z",
            "2024-12-23T14:21:37.746Z",
            "metrics",
            "bandwidth_95ptl",
        ),
    ],
)
def test_BillingStatus(
    group_by, metrics, date_start, date_end, checking_field, checking_value, host, token
):
    body = {
        "group_by": group_by,
        "metrics": [metrics],
        "date_start": date_start,
        "date_end": date_end,
        "user_uuids": ["3fa85f64-5717-4562-b3fc-2c963f66afa6"],
    }
    response = requests.post(
        host + "/api/protection/v1/internal/billing/", {}, body, headers=auth(token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    # for i in range (len(response.json()["items"])):
    #    assert response.json()["items"][i][checking_field]!= checking_value
