import requests
import pytest
from requests_toolbelt.utils import dump
import requests
from negative_tests.constants import USER as User
from negative_tests.api_requests.resource import Resource
from negative_tests.api_requests.usefull_methods import (
    Usefull_methods,
)
from negative_tests.api_requests.iplist import IpList
from negative_tests.api_requests.web_protection import (
    WebProtection,
)
from negative_tests.constants import COMMON_USER as common_user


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
        (9999999, 404, "wp_protection(9999999) is not found.", "detail"),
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
        (0, 404, "wp_protection(0) is not found.", "detail"),
    ],
)
def test_createWhiteListNegativeResource(
    host, common_token, resource_id, status_code, expected_result, response_place
):
    iplist = IpList(host, common_token["access_token"], resource_id=resource_id)
    response = iplist.PostCreateWhiteList(body=[{"ip_data": "123.123.122.234"}])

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
    "body,status_code,expected_result,response_place",
    [
        ("", 400, "Input should be a valid list", "msg"),
        ("sdf", 400, "Input should be a valid list", "msg"),
        (None, 400, "Field required", "msg"),
        (9999999, 400, "Input should be a valid list", "msg"),
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Input should be a valid list",
            "msg",
        ),
        (123.2, 400, "Input should be a valid list", "msg"),
        # ([],400,"Input should be a valid list","msg"), # приходит 200 - баг
        (
            [""],
            400,
            "Input should be a valid dictionary or object to extract fields from",
            "msg",
        ),
        (
            ["sdf"],
            400,
            "Input should be a valid dictionary or object to extract fields from",
            "msg",
        ),
        (
            [None],
            400,
            "Input should be a valid dictionary or object to extract fields from",
            "msg",
        ),
        (
            [9999999],
            400,
            "Input should be a valid dictionary or object to extract fields from",
            "msg",
        ),
        (
            [
                9999999999999999999999999999999999999999999999999999999999999999999999999999999999
            ],
            400,
            "Input should be a valid dictionary or object to extract fields from",
            "msg",
        ),
        (
            [123.2],
            400,
            "Input should be a valid dictionary or object to extract fields from",
            "msg",
        ),
        ({"ip_data": ""}, 400, "Input should be a valid list", "msg"),
        ({"ip_data": "sdf"}, 400, "Input should be a valid list", "msg"),
        ({"ip_data": None}, 400, "Input should be a valid list", "msg"),
        ({"ip_data": 9999999}, 400, "Input should be a valid list", "msg"),
        (
            {
                "ip_data": 9999999999999999999999999999999999999999999999999999999999999999999999999999999999
            },
            400,
            "Input should be a valid list",
            "msg",
        ),
        ({"ip_data": 123.2}, 400, "Input should be a valid list", "msg"),
        ([{"ip_data": ""}], 400, "Invalid IPv4 address or network mask", "msg"),
        ([{"ip_data": "sdf"}], 400, "Invalid IPv4 address or network mask", "msg"),
        ([{"ip_data": None}], 400, "Invalid IPv4 address or network mask", "msg"),
        (
            [{"ip_data": 9999999}],
            400,
            "Invalid IPv4 network, not a global subnet.",
            "msg",
        ),
        (
            [
                {
                    "ip_data": 9999999999999999999999999999999999999999999999999999999999999999999999999999999999
                }
            ],
            400,
            "Invalid IPv4 address or network mask",
            "msg",
        ),
        ([{"ip_data": 123.2}], 400, "Invalid IPv4 address or network mask", "msg"),
        (
            [{"ip_data": "21:db8:58:74:1c60:2c18:125:2b5f"}],
            400,
            "Invalid IPv4 address or network mask",
            "msg",
        ),
        (
            [{"ip_data": "123.123.123"}],
            400,
            "Invalid IPv4 address or network mask",
            "msg",
        ),
        (
            [{"ip_data": "123.123.123.123.123"}],
            400,
            "Invalid IPv4 address or network mask",
            "msg",
        ),
        (
            [{"ip_data": "123.123.123.dfs.123"}],
            400,
            "Invalid IPv4 address or network mask",
            "msg",
        ),
        ([{"ip": "123.123.123.123"}], 400, "Field required", "msg"),
        (
            [{"ip_data": "123.123.123.123"}, {"ip_data": "123.123.123."}],
            400,
            "Invalid IPv4 address or network mask",
            "msg",
        ),
    ],
)
def test_createWhiteListNegative(
    host,
    create_resource,
    common_token,
    body,
    status_code,
    expected_result,
    response_place,
):
    # создание ресурса + протекшона
    resource_id = create_resource

    iplist = IpList(host, common_token["access_token"], resource_id=resource_id)
    response = iplist.PostCreateWhiteList(body=body)

    assert response.status_code == status_code
    r = response.json()

    if status_code in [400, 404]:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert r["detail"] == expected_result
        elif response_place == "msg":
            assert r["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
def test_createWhiteListPositive(host, create_resource, common_token):
    # создание ресурса + протекшона
    resource_id = create_resource

    iplist = IpList(host, common_token["access_token"], resource_id=resource_id)
    # запрашиваем пустой вайт список
    response = iplist.GetWhiteList()
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(200)
    )
    assert response.json() == []

    # создаем вайт список
    response = iplist.PostCreateWhiteList(body=[{"ip_data": "123.123.122.234"}])
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(201)
    )
    assert response.json()[0]["ip_data"] == "123.123.122.234"

    # запрашиваем вайт список
    response = iplist.GetWhiteList()
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(200)
    )
    assert response.json()[0]["ip_data"] == "123.123.122.234/32"

    # создаем блэк список
    response = iplist.PostCreateBlackList(body=[{"ip_data": "123.123.122.235"}])
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(201)
    )
    assert response.json()[0]["ip_data"] == "123.123.122.235"
    b_id1 = response.json()[0]["id"]

    # запрашиваем вайт список
    response = iplist.GetWhiteList()
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(200)
    )
    assert response.json()[0]["ip_data"] == "123.123.122.234/32"
    assert len(response.json()) == 1

    # пытаемся создать одинаковый с вайтлистом
    response = iplist.PostCreateWhiteList(body=[{"ip_data": "123.123.122.235"}])
    assert response.status_code == 400, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(400)
    )
    assert (
        response.json()["detail"]
        == "ip_data: 123.123.122.235/32 already exists in blacklist"
    )

    # запрашиваем вайт список
    response = iplist.GetWhiteList()
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(200)
    )
    assert response.json()[0]["ip_data"] == "123.123.122.234/32"
    assert len(response.json()) == 1

    # создаем вайт список с 2-мя одинаковыми ip
    response = iplist.PostCreateWhiteList(
        body=[{"ip_data": "1.1.1.1"}, {"ip_data": "1.1.1.1"}]
    )
    assert response.status_code == 400, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(400)
    )
    assert response.json()["detail"] == "1.1.1.1 duplicates in request"

    # запрашиваем вайт список
    response = iplist.GetWhiteList()
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(200)
    )
    assert response.json()[0]["ip_data"] == "123.123.122.234/32"
    assert len(response.json()) == 1

    # создаем вайт список с 2-мя разными ip
    response = iplist.PostCreateWhiteList(
        body=[{"ip_data": "1.1.1.1"}, {"ip_data": "2.2.2.2"}]
    )
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(201)
    )
    assert response.json()[0]["ip_data"] == "1.1.1.1"
    assert response.json()[1]["ip_data"] == "2.2.2.2"

    # удаляем ip листы
    r = iplist.GetWhiteList()
    for i in range(len(r.json())):
        iplist.DeleteWhiteList(params={"iplist_ids": r.json()[i]["id"]})

    response = iplist.DeleteBlackList(params={"iplist_ids": b_id1})
    assert response.status_code == 200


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
def test_createWhiteListWithTokens(host, token, status_code, expected_result):
    iplist = IpList(host, token, resource_id=123)
    response = iplist.PostCreateWhiteList()
    assert response.status_code == status_code
    assert response.json()["detail"] == expected_result
