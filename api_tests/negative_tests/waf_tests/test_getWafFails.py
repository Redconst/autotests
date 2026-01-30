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
@pytest.mark.parametrize(
    "domain_ids,date_start,date_end,limit,offset,status_code,expected_result,response_place",
    [
        (
            [],
            "2024-07-23T12:48:04.629Z",
            "2024-07-24T12:48:04.629Z",
            10,
            0,
            400,
            "List should have at least 1 item after validation, not 0",
            "msg",
        ),
        (
            [None],
            "2024-07-23T12:48:04.629Z",
            "2024-07-24T12:48:04.629Z",
            0,
            0,
            400,
            "Input should be a valid integer",
            "msg",
        ),
        (
            ["asd"],
            "2024-07-23T12:48:04.629Z",
            "2024-07-24T12:48:04.629Z",
            0,
            0,
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (
            [999999],
            "2024-07-23T12:48:04.629Z",
            "2024-07-24T12:48:04.629Z",
            10,
            0,
            400,
            "Domains [999999] is not found",
            "detail",
        ),
        (
            [308, None],
            "2024-07-23T12:48:04.629Z",
            "2024-07-24T12:48:04.629Z",
            0,
            0,
            400,
            "Input should be a valid integer",
            "msg",
        ),
        (
            None,
            "2024-07-23T12:48:04.629Z",
            "2024-07-24T12:48:04.629Z",
            0,
            0,
            400,
            "Input should be a valid list",
            "msg",
        ),
        (
            999999,
            "2024-07-23T12:48:04.629Z",
            "2024-07-24T12:48:04.629Z",
            0,
            0,
            400,
            "Input should be a valid list",
            "msg",
        ),
        (
            123.2,
            "2024-07-23T12:48:04.629Z",
            "2024-07-24T12:48:04.629Z",
            0,
            0,
            400,
            "Input should be a valid list",
            "msg",
        ),
        (
            308,
            "2024-07-23T12:48:04.629Z",
            "2024-07-24T12:48:04.629Z",
            0,
            0,
            400,
            "Input should be a valid list",
            "msg",
        ),
        (
            {},
            "2024-07-23T12:48:04.629Z",
            "2024-07-24T12:48:04.629Z",
            0,
            0,
            400,
            "Input should be a valid list",
            "msg",
        ),
        (
            "",
            "2024-07-23T12:48:04.629Z",
            "2024-07-24T12:48:04.629Z",
            0,
            0,
            400,
            "Input should be a valid list",
            "msg",
        ),
        (
            "fsdf",
            "2024-07-23T12:48:04.629Z",
            "2024-07-24T12:48:04.629Z",
            0,
            0,
            400,
            "Input should be a valid list",
            "msg",
        ),
        (
            [308],
            "2024-07-23T12:48:04.629Z",
            "2024-07-24T12:48:04.629Z",
            "",
            0,
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (
            [308],
            "2024-07-23T12:48:04.629Z",
            "2024-07-24T12:48:04.629Z",
            "sdf",
            0,
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (
            [308],
            "2024-07-23T12:48:04.629Z",
            "2024-07-24T12:48:04.629Z",
            None,
            0,
            400,
            "Input should be a valid integer",
            "msg",
        ),
        (
            [308],
            "2024-07-23T12:48:04.629Z",
            "2024-07-24T12:48:04.629Z",
            10.2,
            0,
            400,
            "Input should be a valid integer, got a number with a fractional part",
            "msg",
        ),
        (
            [308],
            "2024-07-23T12:48:04.629Z",
            "2024-07-24T12:48:04.629Z",
            10,
            "",
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (
            [308],
            "2024-07-23T12:48:04.629Z",
            "2024-07-24T12:48:04.629Z",
            10,
            "sdf",
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (
            [308],
            "2024-07-23T12:48:04.629Z",
            "2024-07-24T12:48:04.629Z",
            10,
            None,
            400,
            "Input should be a valid integer",
            "msg",
        ),
        (
            [308],
            "2024-07-23T12:48:04.629Z",
            "2024-07-24T12:48:04.629Z",
            10,
            10.2,
            400,
            "Input should be a valid integer, got a number with a fractional part",
            "msg",
        ),
        (
            [308],
            "",
            "2024-07-24T12:48:04.629Z",
            0,
            0,
            400,
            "Input should be a valid datetime or date, input is too short",
            "msg",
        ),
        (
            [308],
            "fdsf",
            "2024-07-24T12:48:04.629Z",
            0,
            0,
            400,
            "Input should be a valid datetime or date, input is too short",
            "msg",
        ),
        (
            [308],
            123,
            "2024-07-24T12:48:04.629Z",
            0,
            0,
            400,
            "Input should be greater than 0",
            "msg",
        ),
        (
            [308],
            123.2,
            "2024-07-24T12:48:04.629Z",
            0,
            0,
            400,
            "Input should be greater than 0",
            "msg",
        ),
        (
            [308],
            None,
            "2024-07-24T12:48:04.629Z",
            0,
            0,
            400,
            "Input should be a valid datetime",
            "msg",
        ),
        (
            [308],
            "2024-07-24T12:48:04.629Z",
            "",
            0,
            0,
            400,
            "Input should be a valid datetime or date, input is too short",
            "msg",
        ),
        (
            [308],
            "2024-07-24T12:48:04.629Z",
            "fdsf",
            0,
            0,
            400,
            "Input should be a valid datetime or date, input is too short",
            "msg",
        ),
        (
            [308],
            "2024-07-24T12:48:04.629Z",
            123,
            0,
            0,
            400,
            "Input should be greater than 0",
            "msg",
        ),
        (
            [308],
            "2024-07-24T12:48:04.629Z",
            123.2,
            0,
            0,
            400,
            "Input should be greater than 0",
            "msg",
        ),
        (
            [308],
            "2024-07-24T12:48:04.629Z",
            None,
            0,
            0,
            400,
            "Input should be a valid datetime",
            "msg",
        ),
    ],
)
def test_getWafFailsNegative(
    host,
    domain_ids,
    date_start,
    date_end,
    limit,
    offset,
    common_token,
    status_code,
    expected_result,
    response_place,
):
    waf = Waf(host, common_token["access_token"])
    body = {
        "domain_ids": domain_ids,
        "date_start": date_start,
        "date_end": date_end,
        "limit": limit,
        "offset": offset,
    }
    response = waf.PostGetFails(body=body)
    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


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
def test_getWafFailsWithTokens(host, token, status_code, expected_result):
    waf = Waf(host, token)
    response = waf.PostGetFails()
    assert response.status_code == status_code
    assert response.json()["detail"] == expected_result
