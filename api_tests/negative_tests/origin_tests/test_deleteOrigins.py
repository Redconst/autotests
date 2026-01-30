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
    "origin_id,status_code,expected_result,response_place",
    [
        (
            "",
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (
            "sdf",
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (None, 400, "Field required", "msg"),
        pytest.param(
            9999999, 400, "", "msg", marks=pytest.mark.xfail(reason="expected to fail")
        ),  # приходит 204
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
        ),  # ????
        pytest.param(
            0, 400, "", "msg", marks=pytest.mark.xfail(reason="expected to fail")
        ),  # приходит 204
    ],
)
def test_deleteOriginsNegativeOrigin(
    host,
    create_resource,
    common_token,
    origin_id,
    status_code,
    expected_result,
    response_place,
):
    resource_id = create_resource

    origin = Origin(host, common_token["access_token"], resource_id=resource_id)
    response = origin.DeleteOrigins(params={"id": origin_id})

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
    "res_id,status_code,expected_result,response_place",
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
        (
            9999999,
            400,
            "You must leave at least one primary origin",
            "detail",
        ),  # ???????  You must leave at least one primary origin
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
        ),  # ???
        (
            0,
            400,
            "You must leave at least one primary origin",
            "detail",
        ),  #  You must leave at least one primary origin
    ],
)
def test_deleteOriginsNegativeResourse(
    host,
    create_resource,
    common_token,
    res_id,
    status_code,
    expected_result,
    response_place,
):
    resource_id = create_resource

    origin = Origin(host, common_token["access_token"], resource_id=resource_id)

    response = origin.GetOrigins()
    assert response.status_code == 200
    or_id = response.json()[0]["id"]

    origin = Origin(host, common_token["access_token"], resource_id=res_id)
    response = origin.DeleteOrigins(params={"id": or_id})
    assert response.status_code == status_code
    r = response.json()

    if status_code in [400, 404]:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert r["detail"] == expected_result
        elif response_place == "msg":
            assert r["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
def test_deleteOriginsPositive(host, create_resource, common_token):
    # создаем ресурс
    resource_id = create_resource

    origin = Origin(host, common_token["access_token"], resource_id=resource_id)
    # добыли id сохраненного ориджина
    response = origin.GetOrigins()
    assert response.status_code == 200
    or_id = response.json()[0]["id"]

    # попытались удалить единственный ориджин
    response = origin.DeleteOrigins(params={"id": or_id})
    assert response.status_code == 400
    assert response.json()["detail"] == "You must leave at least one primary origin"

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
            "data": "103.12.138.105",
            "mode": "backup",
            "weight": 51,
            "max_fails": 3,
            "fail_timeout": 11,
            "target_port": 8080,
        },
    ]

    response = origin.PostCreateOrigins(body=body)
    assert response.status_code == 201

    or_id = response.json()[1]["id"]
    response = origin.DeleteOrigins(params={"id": or_id})
    assert response.status_code == 204

    response = origin.GetOrigins()
    assert response.status_code == 200
    assert len(response.json()) == 1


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
def test_deleteOriginsWithTokens(host, token, status_code, expected_result):
    origin = Origin(host, token, resource_id=123)
    response = origin.DeleteOrigins(params={"id": 123})
    assert response.status_code == status_code
    assert response.json()["detail"] == expected_result
