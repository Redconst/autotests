import requests
import pytest
from requests_toolbelt.utils import dump
import requests
from negative_tests.constants import COMMON_USER as common_user
from negative_tests.api_requests.resource import Resource
from negative_tests.api_requests.web_protection import (
    WebProtection,
)
from negative_tests.api_requests.headers import Header
from negative_tests.api_requests.usefull_methods import (
    Usefull_methods,
)
from negative_tests.api_requests.origins import Origin


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
@pytest.mark.parametrize(
    "resource_id,status_code,expected_result,response_place",
    [
        ("", 404, "Not Found", "detail"),
        (
            "sdf",
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (
            None,
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (9999999, 400, "Undefined error occurred.", "detail"),  # ????
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Undefined error occurred.",
            "detail",
        ),
        (
            123.2,
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (0, 400, "Undefined error occurred.", "detail"),  # ????
    ],
)
def test_createOriginsResourceNegative(
    host, common_token, resource_id, status_code, expected_result, response_place
):
    origin = Origin(host, common_token["access_token"], resource_id=resource_id)
    response = origin.PostCreateOrigins(
        body=[
            {
                "data": "103.12.148.105",
                "mode": "primary",
                "weight": 50,
                "max_fails": 0,
                "fail_timeout": 10,
                "target_port": 443,
            }
        ]
    )
    assert response.status_code == status_code
    r = response.json()

    if status_code in [400, 404]:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert r["detail"] == expected_result
        elif response_place == "msg":
            assert r["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
@pytest.mark.parametrize(
    "origins,status_code,expected_result,response_place",
    [
        (
            [],
            400,
            "You must define at least one primary origin",
            "detail",
        ),  # пустой origins
        (None, 400, "Field required", "msg"),  # пустой origins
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
            "msg",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "You must define at least one primary origin",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "msg",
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
            "You must define at least one primary origin",
            "detail",
        ),  # оба backup
    ],
)
def test_createOriginsNegative(
    host,
    create_resource,
    origins,
    common_token,
    status_code,
    expected_result,
    response_place,
):
    # создаем ресурс+протекшон
    resource_id = create_resource

    origin = Origin(host, common_token["access_token"], resource_id=resource_id)
    response = origin.PostCreateOrigins(body=origins)
    st = response.status_code

    details = ""
    if status_code == 400:
        details = response.json()["detail"]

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


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
def test_createOriginsPositive(host, create_resource, common_token):
    # создаем ресурс+протекшон
    resource_id = create_resource
    # создаем origin
    origin = Origin(host, common_token["access_token"], resource_id=resource_id)
    body = [
        {
            "data": "103.12.148.105",
            "mode": "primary",
            "weight": 50,
            "max_fails": 0,
            "fail_timeout": 10,
            "target_port": 443,
        },
        {
            "data": "113.12.148.105",
            "mode": "primary",
            "weight": 50,
            "max_fails": 0,
            "fail_timeout": 10,
            "target_port": 443,
        },
    ]
    response = origin.PostCreateOrigins(body=body)
    assert response.status_code == 201

    assert response.json()[1]["data"] == body[1]["data"]
    assert response.json()[1]["mode"] == body[1]["mode"]
    assert response.json()[1]["weight"] == body[1]["weight"]
    assert response.json()[1]["max_fails"] == body[1]["max_fails"]
    assert response.json()[1]["fail_timeout"] == body[1]["fail_timeout"]
    assert response.json()[1]["target_port"] == body[1]["target_port"]
    or_id = response.json()[1]["id"]

    # чекаем что количество оригинов равно 2
    response = origin.GetOrigins()
    assert response.status_code == 200
    assert len(response.json()) == 2

    # редачим origin
    origin = Origin(host, common_token["access_token"], resource_id=resource_id)
    body2 = [
        {
            "data": "103.12.148.105",
            "mode": "primary",
            "weight": 50,
            "max_fails": 0,
            "fail_timeout": 10,
            "target_port": 443,
        },
        {
            "data": "103.12.138.105",
            "mode": "backup",
            "weight": 51,
            "max_fails": 3,
            "fail_timeout": 11,
            "target_port": 8080,
            "id": or_id,
        },
    ]

    response = origin.PostCreateOrigins(body=body2)

    assert response.status_code == 201
    assert response.json()[1]["data"] == body2[1]["data"]
    assert response.json()[1]["mode"] == body2[1]["mode"]
    assert response.json()[1]["weight"] == body2[1]["weight"]
    assert response.json()[1]["max_fails"] == body2[1]["max_fails"]
    assert response.json()[1]["fail_timeout"] == body2[1]["fail_timeout"]
    assert response.json()[1]["target_port"] == body2[1]["target_port"]

    # чекаем что количество оригинов равно 2
    response = origin.GetOrigins()
    assert response.status_code == 200
    assert len(response.json()) == 2

    body3 = [
        {
            "data": "103.12.148.105",
            "mode": "primary",
            "weight": 50,
            "max_fails": 0,
            "fail_timeout": 10,
            "target_port": 443,
        }
    ]

    response = origin.PostCreateOrigins(body=body3)


@pytest.mark.parametrize(
    "token,status_code,expected_result",
    [
        ("dfssdf", 401, "Incorrect token."),  # не токен
        ("", 401, "Unauthenticated"),  # пустой токен
        (
            "eyJhbGciOiJSUzI1NiIsImtpZCI6IkpXVC1Tb2xhckNsb3VkIiwidHlwIjoiSldUIn0.eyJhZHZhbmNlZCI6dHJ1ZSwiYXVkIjpbIlNvbGFyQ2xvdWQiXSwiZW1haWwiOiJ0ZXN0LXVzZXJAZXhhbXBsZS5jb20iLCJleHAiOjE3NTU1ODk3NDEsImZpcnN0TmFtZSI6IiIsImhhc0ZyZWVUYXJpZmYiOmZhbHNlLCJpYXQiOjE3NTU1ODg4NDEsImlkIjoiODNlZjU1N2ItMjdjOS00MDQ5LTg1NTgtOTViMWQwZGYxNzBmIiwiaXNBZG1pbiI6ZmFsc2UsImlzRGVsZXRlZCI6ZmFsc2UsImlzR2xvYmFsQWRtaW4iOmZhbHNlLCJpc01haW5Pcmdhbml6YXRpb24iOnRydWUsImlzVXNlclR5cGVBY2NlcHRlZCI6dHJ1ZSwiaXNzIjoiaHR0cHM6Ly9pYW0ucC5ydHNsLm9ubCIsImp0aSI6ImFkbWluLzA5YjVhNDNmLTRiZjAtNGVlZi05MWFkLWFjMTA5YjgyZDI2YSIsImxhc3ROYW1lIjoiIiwibmJmIjoxNzU1NTg4ODQxLCJub25jZSI6IiIsIm9yZ2FuaXphdGlvbklkIjoiM2I4MWY5YjYtODAyYS00ZGM4LTg1ODktMDJkNDc0Y2Q2YzU3Iiwic2NvcGUiOiIiLCJzZXJ2aWNlcyI6eyJBbnRpRERvUyI6eyJpc0Rpc2FibGVkIjpmYWxzZX0sIkJvdFNoaWVsZCI6eyJpc0Rpc2FibGVkIjpmYWxzZX0sIldBRiI6eyJpc0Rpc2FibGVkIjpmYWxzZX19LCJzdWIiOiI4M2VmNTU3Yi0yN2M5LTQwNDktODU1OC05NWIxZDBkZjE3MGYiLCJ0YWciOiIiLCJ0b2tlblR5cGUiOiJhY2Nlc3MtdG9rZW4iLCJ1c2VyVHlwZSI6ImluZGl2aWR1YWwifQ.oVPbe30bPoP5JL3eeEFsFy6iNc4cF7786t7oyX7iOmK4gtp7UOJbOjK-oUL0mLrx1CEPLkmmJpYGRLZ0UJVVNeWQdEhhiLMKZ-NhOBr4aHpxKzByjFaAMm0X-btuO_kAnTA8tfbRO1DnPvjtzUipHI7Tt8XYl-EGHjU8hUOr0JA1tnPhNeX7PDePtILb71eGECc4iCqjitE94Dzcto5XplHist3__EUq1Tp8AJzUANtAfZgRK9E_8t6ZrXXjdGcp1nVU5pS3HcuWsVJfGiyN3TmUOwMM8CA_42EQE3zO7drCNCWLvipXIFP_2sLOt59fuz06r1ZBuKlBAnnqrKCo7g",
            401,
            "Token expired.",
        ),  # протухший токен
        (
            "eyJhbGciOiJSUzI1NiIsImtpZCI6IkpXVC1Tb2xhckNsb3VkIiwidHlwIjoiSldUIn0.eyJhZHZhbmNlZCI6dHJ1ZSwiYXVkIjpbIlNvbGFyQ2xvdWQiXSwiZW1haWwiOiJhZG1pbkBleGFtcGxlLmNvbSIsImV4cCI6MTc1NTU5MTY0NiwiZmlyc3ROYW1lIjoiIiwiaGFzRnJlZVRhcmlmZiI6ZmFsc2UsImlhdCI6MTc1NTU5MDc0NiwiaWQiOiJhZWM5YzI2Yi1jOTc0LTRmZDItOGJjYi1mMThmMDIyYjRmOTIiLCJpc0FkbWluIjp0cnVlLCJpc0RlbGV0ZWQiOmZhbHNlLCJpc0dsb2JhbEFkbWluIjp0cnVlLCJpc01haW5Pcmdhbml6YXRpb24iOnRydWUsImlzVXNlclR5cGVBY2NlcHRlZCI6ZmFsc2UsImlzcyI6Imh0dHBzOi8vaWFtLnAucnRzbC5vbmwiLCJqdGkiOiJhZG1pbi9iYTdiNjE3OS02N2QyLTQ0YzQtOGQxNy1jNTBhYTRjOWVmZDgiLCJsYXN0TmFtZSI6IiIsIm5iZiI6MTc1NTU5MDc0Niwibm9uY2UiOiIiLCJvcmdhbml6YXRpb25JZCI6IjNiODFmOWI2LTgwMmEtNGRjOC04NTg5LTAyZDQ3NGNkNmM1NyIsInNjb3BlIjoiIiwic2VydmljZXMiOnt9LCJzdWIiOiJhZWM5YzI2Yi1jOTc0LTRmZDItOGJjYi1mMThmMDIyYjRmOTIiLCJ0YWciOiJzdGFmZiIsInRva2VuVHlwZSI6ImFjY2Vzcy10b2tlbiIsInVzZXJUeXBlIjoiIn0.S02P-FInD1DgZZmStNuDEZHQLJMK9U-P2MQqiH2dC0rhLJ9I4Eo6ChR6NjgH-ILnsF4NtbKVRqgHnZs_EGJubPKINXV_pnrAZY-S9xAplEMe1YNPoxsyXGPdcSG2fcu6qfudAULF0lxzZE2WcnQLk3LIqSf-uZ6phX9HIPfsXlgrTHbzNieNX9LQeccoQRieHuDzttUACuZm45gj6E3-nap6z39ixnZktIF52S2D8izV2PaIyNBgON-dtSuCDBQNtckbHLRndaOvSDot9wX-16puXepHaTnP_9gJWfT_6NGpZfBcL_E908-wAHasLWVyvVvaC-we8UI1FyMClKKnnQ",
            401,
            "Token expired.",
        ),  # админский токен
    ],
)
def test_createOriginsWithTokens(host, token, status_code, expected_result):
    origin = Origin(host, token, resource_id=123)
    response = origin.PostCreateOrigins()
    assert response.status_code == status_code
    assert response.json()["detail"] == expected_result
