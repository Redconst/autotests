import requests
import pytest
from requests_toolbelt.utils import dump
import requests
import ipaddress
from api_autotest.api_tests.negative_tests.constants import COMMON_USER as common_user
from api_autotest.api_tests.negative_tests.api_requests.web_protection import (
    WebProtection,
)
from api_autotest.api_tests.negative_tests.api_requests.resource import Resource


@pytest.mark.skip(reason="не работает")
@pytest.mark.parametrize("common_token", [common_user], indirect=True)
@pytest.mark.parametrize(
    "geoip_mode,https,www,iphash,status_code,expected_result,response_place",
    [
        ("disabled", True, True, True, 201, "", ""),  # disabled geoip_mode
        ("allow_except", True, True, True, 201, "", ""),  # enabled geoip_mode
        (
            "deny_except",
            False,
            True,
            True,
            201,
            "",
            "",
        ),  # redirect_to_https_enabled - False, redirect_from_www_enabled - True, iphash_enabled - True
        (
            "disabled",
            True,
            False,
            True,
            201,
            "",
            "",
        ),  # redirect_to_https_enabled - False, redirect_from_www_enabled - True, iphash_enabled - True
        (
            "disabled",
            True,
            True,
            False,
            201,
            "",
            "",
        ),  # redirect_to_https_enabled - False, redirect_from_www_enabled - True, iphash_enabled - True
        (
            "disabled",
            False,
            False,
            True,
            201,
            "",
            "",
        ),  # redirect_to_https_enabled - False, redirect_from_www_enabled - True, iphash_enabled - True
        (
            "disabled",
            True,
            False,
            False,
            201,
            "",
            "",
        ),  # redirect_to_https_enabled - False, redirect_from_www_enabled - True, iphash_enabled - True
        (
            "disabled",
            False,
            True,
            False,
            201,
            "",
            "",
        ),  # redirect_to_https_enabled - False, redirect_from_www_enabled - True, iphash_enabled - True
        (
            "disabled",
            False,
            False,
            False,
            201,
            "",
            "",
        ),  # redirect_to_https_enabled - False, redirect_from_www_enabled - True, iphash_enabled - True
        (
            "",
            False,
            True,
            False,
            400,
            "Input should be 'disabled', 'allow_except' or 'deny_except'",
            "detail",
        ),  # пустой geoip_mode
        (
            "xcvxc",
            False,
            True,
            False,
            400,
            "Input should be 'disabled', 'allow_except' or 'deny_except'",
            "detail",
        ),  # кривой geoip_mode
        (
            None,
            False,
            True,
            False,
            400,
            "Input should be 'disabled', 'allow_except' or 'deny_except'",
            "detail",
        ),  # кривой geoip_mode
        (
            "disabled",
            "",
            True,
            False,
            400,
            "Input should be a valid boolean, unable to interpret input",
            "detail",
        ),  # пустой https
        (
            "disabled",
            "sdf",
            True,
            False,
            400,
            "Input should be a valid boolean, unable to interpret input",
            "detail",
        ),  # кривой https
        (
            "disabled",
            None,
            True,
            False,
            400,
            "Input should be a valid boolean",
            "detail",
        ),  # None https
        (
            "disabled",
            True,
            "",
            False,
            400,
            "Input should be a valid boolean, unable to interpret input",
            "detail",
        ),  # пустой www
        (
            "disabled",
            True,
            "fds",
            False,
            400,
            "Input should be a valid boolean, unable to interpret input",
            "detail",
        ),  # кривой www
        (
            "disabled",
            True,
            None,
            False,
            400,
            "Input should be a valid boolean",
            "detail",
        ),  # None www
        (
            "disabled",
            True,
            True,
            "",
            400,
            "Input should be a valid boolean, unable to interpret input",
            "detail",
        ),  # пустой www
        (
            "disabled",
            True,
            True,
            "fdsd",
            400,
            "Input should be a valid boolean, unable to interpret input",
            "detail",
        ),  # кривой www
        (
            "disabled",
            True,
            True,
            None,
            400,
            "Input should be a valid boolean",
            "detail",
        ),  # None www
    ],
)
def test_createProtection(
    host,
    geoip_mode,
    https,
    www,
    iphash,
    common_token,
    status_code,
    expected_result,
    response_place,
):
    resource = Resource(host, common_token["access_token"])
    response = resource.PostCreateResource(
        body={
            "name": "autoresource.ba-qa.ru",
            "domains": [{"url": "autoresource.ba-qa.ru"}],
        }
    )
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(201)
    )
    resource_id = response.json()["id"]
    protection = WebProtection(
        host, common_token["access_token"], resource_id=resource_id
    )

    response = protection.PostCreateProtectionQuery(
        body={
            "geoip_mode": geoip_mode,
            "redirect_to_https_enabled": https,
            "redirect_from_www_enabled": www,
            "iphash_enabled": iphash,
            "origins": [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
        }
    )
    # assert response.status_code == status_code, "Ошибка в статус коде, пришло - " +str(response.status_code)+ str(dump.dump_all(response).decode('utf-8')) + " ожидалось -"+str(status_code)

    response = protection.GetAllProtection()
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(200)
    )

    resource = Resource(host, common_token["access_token"], resource_id=resource_id)
    details = ""
    if status_code == 400:
        details = response.json()["detail"]

    response = resource.DeleteResource()
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(204)
    )

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert details == expected_result
        elif response_place == "msg":
            assert details[0]["msg"] == expected_result


@pytest.mark.skip(reason="не работает")
@pytest.mark.parametrize("common_token", [common_user], indirect=True)
@pytest.mark.parametrize(
    "origins,status_code,expected_result,response_place",
    [
        (
            [],
            400,
            "Value error, You must define at least one origin.",
            "detail",
        ),  # пустой origins
        (None, 400, "Input should be a valid list", "detail"),  # пустой origins
        (
            [
                {
                    "data": "",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
            400,
            "Invalid IPv4 address.",
            "detail",
        ),  # пустая data
        (
            [
                {
                    "data": None,
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
            400,
            "Invalid IPv4 address.",
            "detail",
        ),  # None data
        (
            [
                {
                    "data": "103.12.148.105.34",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
            400,
            "Invalid IPv4 address.",
            "detail",
        ),  # лишний октет
        (
            [
                {
                    "data": "103.12.148",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
            400,
            "Invalid IPv4 address.",
            "detail",
        ),  # не хватает октета
        (
            [
                {
                    "data": "ываыва",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
            400,
            "Invalid IPv4 address.",
            "detail",
        ),  # кривой ip
        (
            [
                {
                    "data": "21:db8:58:74:1c60:2c18:125:2b5f",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
            400,
            "Invalid IPv4 address.",
            "detail",
        ),  # ipv6
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "backup",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
            400,
            'At least one origin must have "primary" mode',
            "detail",
        ),  # mode - backup
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
            400,
            "Input should be 'primary' or 'backup'",
            "detail",
        ),  # пустой mode
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": None,
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
            400,
            "Input should be 'primary' or 'backup'",
            "detail",
        ),  # None mode
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "sdf",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
            400,
            "Input should be 'primary' or 'backup'",
            "detail",
        ),  # кривой mode
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": 0,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
            400,
            "Input should be greater than or equal to 1",
            "detail",
        ),  # 0 weight
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": -1,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
            400,
            "Input should be greater than or equal to 1",
            "detail",
        ),  # -1 weight
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": 9999,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
            400,
            "Input should be less than or equal to 100",
            "detail",
        ),  # 9999 weight
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": "fsd",
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "detail",
        ),  # weight строка
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": None,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
            400,
            "Input should be a valid integer",
            "detail",
        ),  # weight None
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": -1,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
            400,
            "Input should be greater than or equal to 0",
            "detail",
        ),  # -1 max_fails
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 10001,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
            400,
            "Input should be less than or equal to 10000",
            "detail",
        ),  # 10001 max_fails
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": "fsd",
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "detail",
        ),  # строка max_fails
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": None,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
            400,
            "Input should be a valid integer",
            "detail",
        ),  # None max_fails
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 0,
                    "target_port": 443,
                }
            ],
            400,
            "Input should be greater than or equal to 1",
            "detail",
        ),  # 0 fail_timeout
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": -1,
                    "target_port": 443,
                }
            ],
            400,
            "Input should be greater than or equal to 1",
            "detail",
        ),  # -1 fail_timeout
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 9999,
                    "target_port": 443,
                }
            ],
            400,
            "Input should be less than or equal to 1800",
            "detail",
        ),  # 9999 fail_timeout
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": "fsd",
                    "target_port": 443,
                }
            ],
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "detail",
        ),  # fail_timeout строка
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": None,
                    "target_port": 443,
                }
            ],
            400,
            "Input should be a valid integer",
            "detail",
        ),  # fail_timeout None
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": -1,
                }
            ],
            400,
            "Input should be greater than or equal to 0",
            "detail",
        ),  # -1 target_port
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 1000.2,
                }
            ],
            400,
            "Input should be a valid integer, got a number with a fractional part",
            "detail",
        ),  # 1000.2 target_port
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 65536,
                }
            ],
            400,
            "Input should be less than or equal to 65535",
            "detail",
        ),  # 65536 target_port (65535 - max value of tcp port)
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": "fsdf",
                }
            ],
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "detail",
        ),  # target_port строка
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": None,
                }
            ],
            400,
            "Input should be a valid integer",
            "detail",
        ),  # target_port None
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                },
                {
                    "data": "103.12.148",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                },
            ],
            400,
            "Invalid IPv4 address.",
            "detail",
        ),  # у 2го не хватает октета
        (
            [
                {
                    "data": "103.12.148.105",
                    "mode": "backup",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                },
                {
                    "data": "103.12.148.231",
                    "mode": "backup",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                },
            ],
            400,
            'At least one origin must have "primary" mode',
            "detail",
        ),  # оба backup
    ],
)
def test_createProtectionOrigins(
    host, origins, common_token, status_code, expected_result, response_place
):
    resource = Resource(host, common_token["access_token"])
    response = resource.PostCreateResource(
        body={
            "name": "testCreateResourse",
            "domains": [{"url": "autoresource.ba-qa.ru"}],
        }
    )
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(201)
    )
    resource_id = response.json()["id"]

    protection = WebProtection(
        host, common_token["access_token"], resource_id=resource_id
    )
    response = protection.PostCreateProtectionQuery(
        body={
            "geoip_mode": "allow_except",
            "redirect_to_https_enabled": True,
            "redirect_from_www_enabled": True,
            "iphash_enabled": True,
            "origins": origins,
        }
    )
    st = response.status_code
    # assert st == status_code
    resource = Resource(host, common_token["access_token"], resource_id=resource_id)
    details = ""
    if status_code == 400:
        details = response.json()["detail"]

    response = resource.DeleteResource()
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(204)
    )

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert details == expected_result
        elif response_place == "msg":
            assert details[0]["msg"] == expected_result
    assert st == status_code, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(status_code)
    )


@pytest.mark.skip(reason="не работает")
@pytest.mark.parametrize("common_token", [common_user], indirect=True)
@pytest.mark.parametrize(
    "allowed_subnets,status_code",
    [
        (["195.18.201.0/24"], 201),
        (["195.18.201.0/24"], 201),
        (["195.18.201.0/31"], 201),
        (["195.18.201.8/31"], 201),
        (["195.18.201.0/30", "195.18.201.0/24", "195.18.201.8/31"], 201),
    ],
)
def test_createProtectionSecurityServer(
    host, allowed_subnets, common_token, status_code
):
    resource = Resource(host, common_token["access_token"])
    response = resource.PostCreateResource(
        body={
            "name": "testCreateResourse",
            "domains": [{"url": "autoresource.ba-qa.ru"}],
        }
    )
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(201)
    )
    resource_id = response.json()["id"]

    ips = []
    for i in range(len(allowed_subnets)):
        ips += list(ipaddress.ip_network(allowed_subnets[i]).subnets(new_prefix=32))

    protection = WebProtection(
        host, common_token["access_token"], resource_id=resource_id
    )
    response = protection.PostCreateProtectionQuery(
        body={
            "geoip_mode": "disabled",
            "redirect_to_https_enabled": True,
            "redirect_from_www_enabled": True,
            "iphash_enabled": True,
            "allowed_subnets": allowed_subnets,
            "origins": [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
        }
    )
    assert response.status_code == status_code, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(status_code)
    )
    ip = ipaddress.ip_network(response.json()["security_server"])

    resource = Resource(host, common_token["access_token"], resource_id=resource_id)
    response = resource.DeleteResource()
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(204)
    )
    assert ip in ips


@pytest.mark.skip(reason="не работает")
@pytest.mark.parametrize("common_token", [common_user], indirect=True)
@pytest.mark.parametrize(
    "allowed_subnets,status_code,expected_result,response_place",
    [
        (
            ["195.18.201.0/32"],
            404,
            "WP004",
            "detail",
        ),  # граничные значения общего диапазона
        (
            ["195.18.201.255/32"],
            404,
            "WP004",
            "detail",
        ),  # граничные значения общего диапазона
        (
            ["195.18.201.256/32"],
            400,
            "Invalid IP address or network mask",
            "detail",
        ),  # некорректный адрес
        (
            ["195.18.201/32"],
            400,
            "Invalid IP address or network mask",
            "detail",
        ),  # некорректный адрес
        (
            ["195.18.201.1.1/32"],
            400,
            "Invalid IP address or network mask",
            "detail",
        ),  # некорректный адрес
        (
            ["10.0.0.1/32"],
            400,
            "Invalid IP network, not a global subnet.",
            "detail",
        ),  # частные адреса
        (
            ["172.16.0.1/32"],
            400,
            "Invalid IP network, not a global subnet.",
            "detail",
        ),  # частные адреса
        (
            ["192.168.1.1/32"],
            400,
            "Invalid IP network, not a global subnet.",
            "detail",
        ),  # частные адреса
        (
            ["195.18.201.0/23"],
            400,
            "Invalid IP address or network mask",
            "detail",
        ),  # кривые маски подсети
        (
            ["195.18.201.0/16"],
            400,
            "Invalid IP address or network mask",
            "detail",
        ),  # кривые маски подсети
        (
            ["255.255.255.255/32"],
            400,
            "Invalid IP network, not a global subnet.",
            "detail",
        ),  # локальные маски
        (
            ["127.0.0.1/32"],
            400,
            "Invalid IP network, not a global subnet.",
            "detail",
        ),  # локальные маски
        (
            ["0.0.0.0/32"],
            400,
            "Invalid IP network, not a global subnet.",
            "detail",
        ),  # локальные маски
        (["195.18.200.10/32"], 404, "WP004", "detail"),  # адреса за пределами пула
        (["195.18.202.150/32"], 404, "WP004", "detail"),  # адреса за пределами пула
        (
            ["192.168.1.1/32"],
            400,
            "Invalid IP network, not a global subnet.",
            "detail",
        ),  # адреса за пределами пула
        (["8.8.8.8/32"], 404, "WP004", "detail"),  # адреса за пределами пула
    ],
)
def test_createProtectionSecurityServerNegative(
    host, allowed_subnets, common_token, status_code, expected_result, response_place
):
    resource = Resource(host, common_token["access_token"])
    response = resource.PostCreateResource(
        body={
            "name": "testCreateResourse",
            "domains": [{"url": "autoresource.ba-qa.ru"}],
        }
    )
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(201)
    )
    resource_id = response.json()["id"]

    protection = WebProtection(
        host, common_token["access_token"], resource_id=resource_id
    )
    response = protection.PostCreateProtectionQuery(
        body={
            "geoip_mode": "disabled",
            "redirect_to_https_enabled": True,
            "redirect_from_www_enabled": True,
            "iphash_enabled": True,
            "allowed_subnets": allowed_subnets,
            "origins": [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
        }
    )
    assert response.status_code == status_code, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(status_code)
    )

    resource = Resource(host, common_token["access_token"], resource_id=resource_id)
    details = ""
    if status_code == 400 or status_code == 404:
        details = response.json()["detail"]

    response = resource.DeleteResource()
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(204)
    )

    if status_code == 400 or status_code == 404:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert details == expected_result
        elif response_place == "msg":
            assert details[0]["msg"] == expected_result


@pytest.mark.skip(reason="не работает")
@pytest.mark.parametrize(
    "token",
    [
        ("dfssdf"),  # не токен
        (""),  # пустой токен
        (
            "eyJhbGciOiJSUzI1NiIsImtpZCI6IkpXVC1Tb2xhckNsb3VkIiwidHlwIjoiSldUIn0.eyJhZHZhbmNlZCI6dHJ1ZSwiYXVkIjpbIlNvbGFyQ2xvdWQiXSwiZW1haWwiOiJ0ZXN0LXVzZXJAZXhhbXBsZS5jb20iLCJleHAiOjE3NTU1ODk3NDEsImZpcnN0TmFtZSI6IiIsImhhc0ZyZWVUYXJpZmYiOmZhbHNlLCJpYXQiOjE3NTU1ODg4NDEsImlkIjoiODNlZjU1N2ItMjdjOS00MDQ5LTg1NTgtOTViMWQwZGYxNzBmIiwiaXNBZG1pbiI6ZmFsc2UsImlzRGVsZXRlZCI6ZmFsc2UsImlzR2xvYmFsQWRtaW4iOmZhbHNlLCJpc01haW5Pcmdhbml6YXRpb24iOnRydWUsImlzVXNlclR5cGVBY2NlcHRlZCI6dHJ1ZSwiaXNzIjoiaHR0cHM6Ly9pYW0ucC5ydHNsLm9ubCIsImp0aSI6ImFkbWluLzA5YjVhNDNmLTRiZjAtNGVlZi05MWFkLWFjMTA5YjgyZDI2YSIsImxhc3ROYW1lIjoiIiwibmJmIjoxNzU1NTg4ODQxLCJub25jZSI6IiIsIm9yZ2FuaXphdGlvbklkIjoiM2I4MWY5YjYtODAyYS00ZGM4LTg1ODktMDJkNDc0Y2Q2YzU3Iiwic2NvcGUiOiIiLCJzZXJ2aWNlcyI6eyJBbnRpRERvUyI6eyJpc0Rpc2FibGVkIjpmYWxzZX0sIkJvdFNoaWVsZCI6eyJpc0Rpc2FibGVkIjpmYWxzZX0sIldBRiI6eyJpc0Rpc2FibGVkIjpmYWxzZX19LCJzdWIiOiI4M2VmNTU3Yi0yN2M5LTQwNDktODU1OC05NWIxZDBkZjE3MGYiLCJ0YWciOiIiLCJ0b2tlblR5cGUiOiJhY2Nlc3MtdG9rZW4iLCJ1c2VyVHlwZSI6ImluZGl2aWR1YWwifQ.oVPbe30bPoP5JL3eeEFsFy6iNc4cF7786t7oyX7iOmK4gtp7UOJbOjK-oUL0mLrx1CEPLkmmJpYGRLZ0UJVVNeWQdEhhiLMKZ-NhOBr4aHpxKzByjFaAMm0X-btuO_kAnTA8tfbRO1DnPvjtzUipHI7Tt8XYl-EGHjU8hUOr0JA1tnPhNeX7PDePtILb71eGECc4iCqjitE94Dzcto5XplHist3__EUq1Tp8AJzUANtAfZgRK9E_8t6ZrXXjdGcp1nVU5pS3HcuWsVJfGiyN3TmUOwMM8CA_42EQE3zO7drCNCWLvipXIFP_2sLOt59fuz06r1ZBuKlBAnnqrKCo7g"
        ),  # протухший токен
        (
            "eyJhbGciOiJSUzI1NiIsImtpZCI6IkpXVC1Tb2xhckNsb3VkIiwidHlwIjoiSldUIn0.eyJhZHZhbmNlZCI6dHJ1ZSwiYXVkIjpbIlNvbGFyQ2xvdWQiXSwiZW1haWwiOiJhZG1pbkBleGFtcGxlLmNvbSIsImV4cCI6MTc1NTU5MTY0NiwiZmlyc3ROYW1lIjoiIiwiaGFzRnJlZVRhcmlmZiI6ZmFsc2UsImlhdCI6MTc1NTU5MDc0NiwiaWQiOiJhZWM5YzI2Yi1jOTc0LTRmZDItOGJjYi1mMThmMDIyYjRmOTIiLCJpc0FkbWluIjp0cnVlLCJpc0RlbGV0ZWQiOmZhbHNlLCJpc0dsb2JhbEFkbWluIjp0cnVlLCJpc01haW5Pcmdhbml6YXRpb24iOnRydWUsImlzVXNlclR5cGVBY2NlcHRlZCI6ZmFsc2UsImlzcyI6Imh0dHBzOi8vaWFtLnAucnRzbC5vbmwiLCJqdGkiOiJhZG1pbi9iYTdiNjE3OS02N2QyLTQ0YzQtOGQxNy1jNTBhYTRjOWVmZDgiLCJsYXN0TmFtZSI6IiIsIm5iZiI6MTc1NTU5MDc0Niwibm9uY2UiOiIiLCJvcmdhbml6YXRpb25JZCI6IjNiODFmOWI2LTgwMmEtNGRjOC04NTg5LTAyZDQ3NGNkNmM1NyIsInNjb3BlIjoiIiwic2VydmljZXMiOnt9LCJzdWIiOiJhZWM5YzI2Yi1jOTc0LTRmZDItOGJjYi1mMThmMDIyYjRmOTIiLCJ0YWciOiJzdGFmZiIsInRva2VuVHlwZSI6ImFjY2Vzcy10b2tlbiIsInVzZXJUeXBlIjoiIn0.S02P-FInD1DgZZmStNuDEZHQLJMK9U-P2MQqiH2dC0rhLJ9I4Eo6ChR6NjgH-ILnsF4NtbKVRqgHnZs_EGJubPKINXV_pnrAZY-S9xAplEMe1YNPoxsyXGPdcSG2fcu6qfudAULF0lxzZE2WcnQLk3LIqSf-uZ6phX9HIPfsXlgrTHbzNieNX9LQeccoQRieHuDzttUACuZm45gj6E3-nap6z39ixnZktIF52S2D8izV2PaIyNBgON-dtSuCDBQNtckbHLRndaOvSDot9wX-16puXepHaTnP_9gJWfT_6NGpZfBcL_E908-wAHasLWVyvVvaC-we8UI1FyMClKKnnQ"
        )  # админский токен
    ],
)
def test_createProtectionWithTokens(host, token, status_code, expected_result):
    protection = WebProtection(host, token, resource_id=1234)
    response = protection.PostCreateProtectionQuery(
        body={
            "geoip_mode": "enabled",
            "redirect_to_https_enabled": True,
            "redirect_from_www_enabled": True,
            "iphash_enabled": True,
            "origins": [
                {
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
        }
    )
    assert response.status_code == status_code, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(status_code)
    )
    assert response.json()["detail"] == expected_result


@pytest.mark.skip(reason="не работает")
@pytest.mark.parametrize("common_token", [common_user], indirect=True)
def test_createLotsProtection(host, common_token):
    resource = Resource(host, common_token["access_token"])
    response = resource.PostCreateResource(
        body={
            "name": "testCreateResourse",
            "domains": [{"url": "autoresource.ba-qa.ru"}],
        }
    )
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(201)
    )
    resource_id1 = response.json()["id"]

    response = resource.PostCreateResource(
        body={"name": "testCreateResourse", "domains": [{"url": "костян7.s-k-test.ru"}]}
    )
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(201)
    )
    resource_id2 = response.json()["id"]

    body = {
        "geoip_mode": "disabled",
        "redirect_to_https_enabled": True,
        "redirect_from_www_enabled": True,
        "iphash_enabled": True,
        "origins": [
            {
                "data": "103.12.148.105",
                "mode": "primary",
                "weight": 50,
                "max_fails": 0,
                "fail_timeout": 10,
                "target_port": 443,
            }
        ],
    }
    protection = WebProtection(host, common_token["access_token"])
    response = protection.PostCreateProtectionQueryLots(
        params={
            "resource_id": resource_id1,
            "resource_id": resource_id2,
        },
        body=[body, body],
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(200)
    )
    assert len(response.json()["items"]) == 2
    # докинуть ассертов на тело

    resource = Resource(host, common_token["access_token"], resource_id=resource_id1)
    response = resource.DeleteResource()
    resource = Resource(host, common_token["access_token"], resource_id=resource_id2)
    response = resource.DeleteResource()
