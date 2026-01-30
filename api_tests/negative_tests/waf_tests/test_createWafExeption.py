import requests
import pytest
from requests_toolbelt.utils import dump
from negative_tests.constants import COMMON_USER as common_user
from negative_tests.api_requests.resource import Resource
from negative_tests.api_requests.web_protection import (
    WebProtection,
)
from negative_tests.api_requests.usefull_methods import (
    Usefull_methods,
)
from negative_tests.api_requests.waf import Waf


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
@pytest.mark.parametrize(
    "host_b,path,params,rule_id",
    [  # добавить проверку с /string?f=1 в path
        ("example.com", "/string", "?f=1", "920420"),
        ("example.com", "/string", "?f=1&dd=2", "920420"),
    ],
)
def test_createWafExeptionParams(
    host, create_resource, host_b, path, params, rule_id, common_token
):
    resource_id = create_resource

    resource = Resource(host, common_token["access_token"], resource_id=resource_id)
    response = resource.GetResource()
    domain_id = response.json()["domains"][0]["id"]

    waf = Waf(host, common_token["access_token"], resource_id=resource_id)
    body = {
        "domain_id": domain_id,
        "host": host_b,
        "path": path + params,
        "rule_id": rule_id,
    }
    response = waf.PostCreateWafException(body=body)
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(204)
    )
    r = response.json()

    response = waf.DeleteException(params={"id": r["id"]})

    assert r["domain_id"] == domain_id
    assert r["host"] == host_b
    assert r["path"] == path
    assert r["rule_id"] == rule_id


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
@pytest.mark.parametrize(
    "host_b,path,rule_id,status_code,expected_result,response_place",
    [  # добавить проверку с /string?f=1 в path
        ("example.com", "/string", "920420", 200, "", ""),
        ("", "/string", "920420", 400, "Empty domain", "msg"),
        ("vds", "/string", "920420", 400, "Invalid hostname format.", "msg"),
        (123, "/string", "920420", 400, "Input should be a valid string", "msg"),
        (123.2, "/string", "920420", 400, "Input should be a valid string", "msg"),
        (None, "/string", "920420", 400, "Input should be a valid string", "msg"),
        (
            "example.com",
            "",
            "920420",
            400,
            "String should have at least 1 character",
            "msg",
        ),
        ("example.com", "qsad", "920420", 400, "Path id is not valid", "msg"),
        ("example.com", 123, "920420", 400, "Input should be a valid string", "msg"),
        ("example.com", 123.2, "920420", 400, "Input should be a valid string", "msg"),
        ("example.com", None, "920420", 400, "Input should be a valid string", "msg"),
        (
            "example.com",
            "/string",
            "",
            400,
            "WAFExceptionRequest.0: Rule is is not valid or not allowed: ",
            "detail",
        ),
        (
            "example.com",
            "/string",
            "sdf",
            400,
            "WAFExceptionRequest.0: Rule is is not valid or not allowed: sdf",
            "detail",
        ),
        (
            "example.com",
            "/string",
            920420,
            400,
            "Input should be a valid string",
            "msg",
        ),
        (
            "example.com",
            "/string",
            920420.2,
            400,
            "Input should be a valid string",
            "msg",
        ),
        ("example.com", "/string", None, 400, "Input should be a valid string", "msg"),
    ],
)
def test_createWafExeption(
    host,
    create_resource,
    host_b,
    path,
    rule_id,
    common_token,
    status_code,
    expected_result,
    response_place,
):
    resource_id = create_resource

    resource = Resource(host, common_token["access_token"], resource_id=resource_id)
    response = resource.GetResource()
    domain_id = response.json()["domains"][0]["id"]

    waf = Waf(host, common_token["access_token"], resource_id=resource_id)
    body = {"domain_id": domain_id, "host": host_b, "path": path, "rule_id": rule_id}
    response = waf.PostCreateWafException(body=body)
    assert response.status_code == status_code
    r = response.json()

    resource = Resource(host, common_token["access_token"], resource_id=resource_id)
    if status_code == 200:
        exceptions_id = r["id"]
        waf = Waf(host, common_token["access_token"], exceptions_id=exceptions_id)
        response = waf.DeleteException(params={"id": r["id"]})

        assert r["domain_id"] == domain_id
        assert r["host"] == host_b
        assert r["path"] == path
        assert r["rule_id"] == rule_id

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert r["detail"] == expected_result
        elif response_place == "msg":
            assert r["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
@pytest.mark.parametrize(
    "domain_id,status_code,expected_result,response_place",
    [
        (
            "",
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (
            "vds",
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        pytest.param(
            9999,
            400,
            "wp_protecteddomain(9999) is not found.",
            "detail",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # багло - приходит WAFExceptionRequest.0: Rule is is not valid or not allowed: 920420
        (
            123.2,
            400,
            "Input should be a valid integer, got a number with a fractional part",
            "msg",
        ),
        (0, 400, "Input should be greater than 0", "msg"),
        (None, 400, "Input should be a valid integer", "msg"),
    ],
)
def test_createWafExeptionDomain(
    host,
    create_resource,
    domain_id,
    common_token,
    status_code,
    expected_result,
    response_place,
):
    resource_id = create_resource

    waf = Waf(host, common_token["access_token"], resource_id=resource_id)
    body = {
        "domain_id": domain_id,
        "host": "example.com",
        "path": "/string",
        "rule_id": "920420",
    }
    response = waf.PostCreateWafException(body=body)
    assert response.status_code == status_code
    r = response.json()

    if status_code in [400, 404]:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert r["detail"] == expected_result
        elif response_place == "msg":
            assert r["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
def test_createAnotherWafExeption(host, create_resource, common_token):
    resource_id = create_resource

    resource = Resource(host, common_token["access_token"], resource_id=resource_id)
    response = resource.GetResource()
    domain_id = response.json()["domains"][0]["id"]

    waf = Waf(host, common_token["access_token"], resource_id=resource_id)
    body = {
        "domain_id": domain_id,
        "host": "example.com",
        "path": "/string",
        "rule_id": "920420",
    }
    response = waf.PostCreateWafException(body=body)
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(200)
    )

    response = waf.PostGetExceptions(
        body={"domain_ids": [domain_id], "offset": 0, "limit": 10}
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(200)
    )
    assert response.json()["total_count"] == 1
    r = response.json()["items"][0]
    assert r["domain_id"] == domain_id
    assert r["host"] == "example.com"
    assert r["path"] == "/string"
    assert r["rule_id"] == "920420"

    response = waf.PostCreateWafException(body=body)
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(200)
    )

    response = waf.PostGetExceptions(
        body={"domain_ids": [domain_id], "offset": 0, "limit": 10}
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(200)
    )
    assert response.json()["total_count"] == 1
    r = response.json()["items"][0]
    assert r["domain_id"] == domain_id
    assert r["host"] == "example.com"
    assert r["path"] == "/string"
    assert r["rule_id"] == "920420"

    response = waf.PostGetExceptions(
        body={"domain_ids": [domain_id], "offset": 0, "limit": 10}
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(200)
    )
    assert response.json()["total_count"] == 1
    exceptions_id = response.json()["items"][0]["id"]

    waf = Waf(host, common_token["access_token"], exceptions_id=exceptions_id)
    response = waf.DeleteException(params={"id": r["id"]})


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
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
def test_createWafExeptionWithTokens(
    host, create_resource, token, common_token, status_code, expected_result
):
    resource_id = create_resource

    waf = Waf(host, token, resource_id=resource_id)
    response = waf.PostCreateWafException()
    assert response.status_code == status_code
    assert response.json()["detail"] == expected_result
