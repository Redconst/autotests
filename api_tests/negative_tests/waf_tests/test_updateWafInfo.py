import requests
import pytest
from requests_toolbelt.utils import dump
import requests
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
@pytest.mark.parametrize("is_enabled", [True, False])
@pytest.mark.parametrize("lfi", [True, False])
@pytest.mark.parametrize("rce", [True, False])
@pytest.mark.parametrize("session", [True, False])
@pytest.mark.parametrize("cross_site", [True, False])
@pytest.mark.parametrize("injection_sql", [True, False])
def test_putUpdateWafControllerPositive(
    host,
    create_resource,
    is_enabled,
    lfi,
    rce,
    session,
    cross_site,
    injection_sql,
    common_token,
):
    resource_id = create_resource

    waf = Waf(host, common_token["access_token"], resource_id=resource_id)
    body = {
        "ruleset": "waflite",
        "is_enabled": is_enabled,
        "lfi": lfi,
        "rce": rce,
        "session": session,
        "cross_site": cross_site,
        "injection_sql": injection_sql,
    }
    response = waf.PutUpdateWafControllerInfo(body=body)

    assert response.status_code == 200
    assert response.json() == body

    waf = Waf(host, common_token["access_token"], resource_id=resource_id)
    body = {
        "ruleset": "waflite",
        "is_enabled": False,
        "lfi": True,
        "rce": True,
        "session": True,
        "cross_site": True,
        "injection_sql": True,
    }
    response = waf.PutUpdateWafControllerInfo(body=body)


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
@pytest.mark.parametrize(
    "ruleset,is_enabled,lfi,rce,session,cross_site,injection_sql,status_code,expected_result,response_place",
    [
        ("", True, True, True, True, True, True, 200, "", ""),
        ("fsdfs", True, True, True, True, True, True, 200, "", ""),
        (123, True, True, True, True, True, True, 200, "", ""),
        (123.2, True, True, True, True, True, True, 200, "", ""),
        (None, True, True, True, True, True, True, 200, "", ""),
        (
            "waflite",
            "",
            True,
            True,
            True,
            True,
            True,
            400,
            "Input should be a valid boolean, unable to interpret input",
            "msg",
        ),
        (
            "waflite",
            "fsdf",
            True,
            True,
            True,
            True,
            True,
            400,
            "Input should be a valid boolean, unable to interpret input",
            "msg",
        ),
        (
            "waflite",
            123,
            True,
            True,
            True,
            True,
            True,
            400,
            "Input should be a valid boolean, unable to interpret input",
            "msg",
        ),
        (
            "waflite",
            123.2,
            True,
            True,
            True,
            True,
            True,
            400,
            "Input should be a valid boolean",
            "msg",
        ),
        (
            "waflite",
            None,
            True,
            True,
            True,
            True,
            True,
            400,
            "Input should be a valid boolean",
            "msg",
        ),
        (
            "waflite",
            True,
            "",
            True,
            True,
            True,
            True,
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            "fsdf",
            True,
            True,
            True,
            True,
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            123,
            True,
            True,
            True,
            True,
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            123.2,
            True,
            True,
            True,
            True,
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            None,
            True,
            True,
            True,
            True,
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            True,
            "",
            True,
            True,
            True,
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            True,
            "sdfsdf",
            True,
            True,
            True,
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            True,
            123,
            True,
            True,
            True,
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            True,
            123.2,
            True,
            True,
            True,
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            True,
            None,
            True,
            True,
            True,
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            True,
            True,
            "",
            True,
            True,
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            True,
            True,
            "fsdf",
            True,
            True,
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            True,
            True,
            123,
            True,
            True,
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            True,
            True,
            123.2,
            True,
            True,
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            True,
            True,
            None,
            True,
            True,
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            True,
            True,
            True,
            "",
            True,
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            True,
            True,
            True,
            "sdf",
            True,
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            True,
            True,
            True,
            123,
            True,
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            True,
            True,
            True,
            123.2,
            True,
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            True,
            True,
            True,
            None,
            True,
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            True,
            True,
            True,
            True,
            "",
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            True,
            True,
            True,
            True,
            "sdfsd",
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            True,
            True,
            True,
            True,
            123,
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            True,
            True,
            True,
            True,
            123.3,
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
        (
            "waflite",
            True,
            True,
            True,
            True,
            True,
            None,
            400,
            "Invalid value type in conf: should be bool",
            "msg",
        ),
    ],
)
def test_putUpdateWafControllerNegative(
    host,
    create_resource,
    ruleset,
    is_enabled,
    lfi,
    rce,
    session,
    cross_site,
    injection_sql,
    common_token,
    status_code,
    expected_result,
    response_place,
):
    resource_id = create_resource

    waf = Waf(host, common_token["access_token"], resource_id=resource_id)
    body = {
        "ruleset": ruleset,
        "is_enabled": is_enabled,
        "lfi": lfi,
        "rce": rce,
        "session": session,
        "cross_site": cross_site,
        "injection_sql": injection_sql,
    }
    response = waf.PutUpdateWafControllerInfo(body=body)
    assert response.status_code == status_code
    r = response.json()

    if status_code == 200:
        assert r == {**body, **{"ruleset": "waflite"}}

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert r["detail"] == expected_result
        elif response_place == "msg":
            assert r["detail"][0]["msg"] == expected_result

    waf = Waf(host, common_token["access_token"], resource_id=resource_id)
    body = {
        "ruleset": "waflite",
        "is_enabled": False,
        "lfi": True,
        "rce": True,
        "session": True,
        "cross_site": True,
        "injection_sql": True,
    }
    response = waf.PutUpdateWafControllerInfo(body=body)


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
@pytest.mark.parametrize(
    "resource_id,status_code,expected_result,response_place",
    [
        (
            "dfssdf",
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        ("", 404, "Input should be a valid integer", "detail"),
        (
            None,
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (99999, 404, "resource_resource(99999) is not found.", "detail"),
        (
            123.2,
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (306, 200, "", ""),  # костян не сносить
    ],
)
def test_putUpdateWafControllerResource(
    host, common_token, resource_id, status_code, expected_result, response_place
):
    waf = Waf(host, common_token["access_token"], resource_id=resource_id)
    response = waf.PutUpdateWafControllerInfo(
        body={
            "ruleset": "waflite",
            "is_enabled": True,
            "lfi": True,
            "rce": True,
            "session": True,
            "cross_site": True,
            "injection_sql": True,
        }
    )
    assert response.status_code == status_code
    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result

    waf = Waf(host, common_token["access_token"], resource_id=resource_id)
    body = {
        "ruleset": "waflite",
        "is_enabled": False,
        "lfi": True,
        "rce": True,
        "session": True,
        "cross_site": True,
        "injection_sql": True,
    }
    response = waf.PutUpdateWafControllerInfo(body=body)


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
def test_putUpdateWafControllerWithTokens(
    host, create_resource, token, common_token, status_code, expected_result
):
    resource_id = create_resource

    waf = Waf(host, token, resource_id=resource_id)
    response = waf.PutUpdateWafControllerInfo()
    assert response.status_code == status_code
    assert response.json()["detail"] == expected_result
