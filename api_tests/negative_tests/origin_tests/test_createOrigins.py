import requests
import pytest
from requests_toolbelt.utils import dump
import requests
from api_autotest.api_tests.negative_tests.constants import COMMON_USER as common_user
from api_autotest.api_tests.negative_tests.api_requests.resource import Resource
from api_autotest.api_tests.negative_tests.api_requests.web_protection import (
    WebProtection,
)
from api_autotest.api_tests.negative_tests.api_requests.headers import Header
from api_autotest.api_tests.negative_tests.api_requests.usefull_methods import (
    Usefull_methods,
)
from api_autotest.api_tests.negative_tests.api_requests.origins import Origin


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
@pytest.mark.parametrize(
    "resource_id,status_code,expected_result,response_place",
    [
        pytest.param("", 400, "Input should be a valid integer, unable to parse string as an integer", "detail" ,marks=pytest.mark.xfail(reason="странный редирект")),
        (
            "sdf",
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "detail",
        ),
        (
            None,
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "detail",
        ),
        (9999999, 404, "Resource not found", "detail"),  # ????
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
            "detail",
        ),
        (0, 404, "Resource not found", "detail"),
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
    origin.Check(response, status_code, expected_result)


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
        (None, 400, "Field required", "detail"),  # пустой origins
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
                    "target_port": 443
                },
                {
                    "data": "103.12.148.231",
                    "mode": "backup",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443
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

    origin.Check(response,status_code,expected_result)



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
def test_createOriginsWithTokens(host, token):
    origin = Origin(host, token, resource_id=123)
    response = origin.PostCreateOrigins()
    assert response.status_code == 401
    assert response.json()["detail"] in ["Incorrect token.","Unauthenticated","Token expired.",'Not authenticated.']
