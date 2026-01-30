import requests
import pytest
from requests_toolbelt.utils import dump
import requests
from negative_tests.constants import COMMON_USER as common_user
from negative_tests.api_requests.statistic import Statistic
from negative_tests.api_requests.resource import Resource
from negative_tests.api_requests.usefull_methods import (
    Usefull_methods,
)

from negative_tests.constants import (
    STABLE_RES_ID as stable_res_id,
)
from negative_tests.constants import (
    STABLE_DOM_ID as stable_dom_id,
)


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
@pytest.mark.parametrize(
    "step,date_start,date_end,status_code,expected_result,response_place",
    [
        (
            "",
            "2024-01-26T13:41:07.611Z",
            "2024-09-02T13:41:07.611Z",
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (
            "sdf",
            "2024-01-26T13:41:07.611Z",
            "2024-09-02T13:41:07.611Z",
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (
            None,
            "2024-01-26T13:41:07.611Z",
            "2024-09-02T13:41:07.611Z",
            400,
            "Input should be a valid integer",
            "msg",
        ),
        (
            9999999,
            "2024-01-26T13:41:07.611Z",
            "2024-09-02T13:41:07.611Z",
            400,
            "Input should be less than or equal to 4320",
            "msg",
        ),
        (
            4321,
            "2024-01-26T13:41:07.611Z",
            "2024-09-02T13:41:07.611Z",
            400,
            "Input should be less than or equal to 4320",
            "msg",
        ),
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            "2024-01-26T13:41:07.611Z",
            "2024-09-02T13:41:07.611Z",
            400,
            "Input should be less than or equal to 4320",
            "msg",
        ),
        (
            123.2,
            "2024-01-26T13:41:07.611Z",
            "2024-09-02T13:41:07.611Z",
            400,
            "Input should be a valid integer, got a number with a fractional part",
            "msg",
        ),
        (
            0,
            "2024-01-26T13:41:07.611Z",
            "2024-09-02T13:41:07.611Z",
            400,
            "Input should be greater than 0",
            "msg",
        ),
        (4319, "2024-01-26T13:41:07.611Z", "2024-09-02T13:41:07.611Z", 200, "", ""),
        (4320, "2024-01-26T13:41:07.611Z", "2024-09-02T13:41:07.611Z", 200, "", ""),
        (
            15,
            "",
            "2024-09-02T13:41:07.611Z",
            400,
            "Input should be a valid datetime or date, input is too short",
            "msg",
        ),
        (
            15,
            "sdf",
            "2024-09-02T13:41:07.611Z",
            400,
            "Input should be a valid datetime or date, input is too short",
            "msg",
        ),
        (
            15,
            None,
            "2024-09-02T13:41:07.611Z",
            400,
            "Input should be a valid datetime",
            "msg",
        ),
        # (15,9999999,"2024-09-02T13:41:07.611Z",400,"Invalid hostname format.","msg"),# ???? приходит 200
        (
            15,
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            "2024-09-02T13:41:07.611Z",
            400,
            "Input should be a valid datetime, dates after 9999 are not supported as unix timestamps",
            "msg",
        ),
        # (15,123.2,"2024-09-02T13:41:07.611Z",400,"Invalid hostname.","msg"),#???? приходит 200
        # (15,0,"2024-09-02T13:41:07.611Z",400,"Invalid hostname format.","msg"),#???? приходит 200
        (
            15,
            "2024-01-26T13:41:07.611Z",
            "",
            400,
            "Input should be a valid datetime or date, input is too short",
            "msg",
        ),
        (
            15,
            "2024-01-26T13:41:07.611Z",
            "sdf",
            400,
            "Input should be a valid datetime or date, input is too short",
            "msg",
        ),
        (
            15,
            "2024-01-26T13:41:07.611Z",
            None,
            400,
            "Input should be a valid datetime",
            "msg",
        ),
        (
            15,
            "2024-01-26T13:41:07.611Z",
            9999999,
            400,
            "date_start can't be bigger then date_end",
            "msg",
        ),  # ????
        (
            15,
            "2024-01-26T13:41:07.611Z",
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Input should be a valid datetime, dates after 9999 are not supported as unix timestamps",
            "msg",
        ),  # ????
        (
            15,
            "2024-01-26T13:41:07.611Z",
            123.2,
            400,
            "date_start can't be bigger then date_end",
            "msg",
        ),  # ????
        (
            15,
            "2024-01-26T13:41:07.611Z",
            0,
            400,
            "date_start can't be bigger then date_end",
            "msg",
        ),  # ????
        pytest.param(
            15,
            "2024-01-26T13:41:07.611Z",
            "2024-01-26T13:41:07.611Z",
            400,
            "step can't be bigger then date range",
            "msg",
            marks=pytest.mark.xfail(reason="don't need"),
        ),
        pytest.param(
            15,
            "2024-01-26T13:41:07.611Z",
            "2024-01-26T13:41:07.611Z",
            400,
            "step can't be bigger then date range",
            "msg",
            marks=pytest.mark.xfail(reason="don't need"),
        ),
    ],
)
def test_GetCaptchaNegative(
    host,
    create_resource,
    common_token,
    step,
    date_start,
    date_end,
    status_code,
    expected_result,
    response_place,
):
    resource_id = create_resource

    resource = Resource(host, common_token["access_token"], resource_id=resource_id)
    response = resource.GetResource()
    domain_id = response.json()["domains"][0]["id"]

    body = {
        "domain_ids": [domain_id],
        "step": step,
        "date_start": date_start,
        "date_end": date_end,
        "country_codes": ["US", "RU"],
    }

    statistic = Statistic(host, common_token["access_token"])
    response = statistic.PostGetBSCaptcha(body=body)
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
    "domain_id,status_code,expected_result,response_place",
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
        (None, 400, "Input should be a valid integer", "msg"),
        pytest.param(
            9999999,
            400,
            "Invalid hostname format.",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # баг - приходит 200
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Undefined error occurred.",
            "detail",
        ),
        (
            123.2,
            400,
            "Input should be a valid integer, got a number with a fractional part",
            "msg",
        ),
        pytest.param(
            0,
            400,
            "Invalid hostname format.",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # баг - приходит 200
    ],
)
def test_GetCaptchaNegativeDomain(
    host,
    create_resource,
    common_token,
    domain_id,
    status_code,
    expected_result,
    response_place,
):
    resource_id = create_resource

    resource = Resource(host, common_token["access_token"], resource_id=resource_id)

    body = {
        "domain_ids": [domain_id],
        "step": 15,
        "date_start": "2024-01-26T13:41:07.611Z",
        "date_end": "2024-09-02T13:41:07.611Z",
        "country_codes": ["US", "RU"],
    }

    statistic = Statistic(host, common_token["access_token"])
    response = statistic.PostGetBSCaptcha(body=body)
    assert response.status_code == status_code
    r = response.json()

    if status_code in [400, 404]:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert r["detail"] == expected_result
        elif response_place == "msg":
            assert r["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
def test_GetCaptchaPositive(host, create_resource, common_token):
    resource_id = create_resource

    resource = Resource(host, common_token["access_token"], resource_id=resource_id)
    response = resource.GetResource()
    domain_id = response.json()["domains"][0]["id"]

    body = {
        "domain_ids": [domain_id, stable_dom_id],
        "step": 15,
        "date_start": "2025-01-26T13:41:07.611Z",
        "date_end": "2025-03-02T13:41:07.611Z",
        "country_codes": ["US", "RU"],
    }

    statistic = Statistic(host, common_token["access_token"])
    response = statistic.PostGetBSCaptcha(body=body)
    assert response.status_code == 200
    assert response.json()["country_codes"] == body["country_codes"]


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
@pytest.mark.parametrize(
    "country_codes,status_code,expected_result,response_place",
    [
        ("", 400, "Input should be a valid list", "msg"),
        ("sdf", 400, "Input should be a valid list", "msg"),
        (None, 400, "Input should be a valid list", "msg"),
        (9999999, 400, "Input should be a valid list", "msg"),
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Input should be a valid list",
            "msg",
        ),
        (123.2, 400, "Input should be a valid list", "msg"),
        (0, 400, "Input should be a valid list", "msg"),
        pytest.param(
            [""],
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # 200
        pytest.param(
            ["sdf"],
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # 200),#200
        ([None], 400, "Input should be a valid string", "msg"),
        ([9999999], 400, "Input should be a valid string", "msg"),
        (
            [
                9999999999999999999999999999999999999999999999999999999999999999999999999999999999
            ],
            400,
            "Input should be a valid string",
            "msg",
        ),
        ([123.2], 400, "Input should be a valid string", "msg"),
        ([0], 400, "Input should be a valid string", "msg"),
    ],
)
def test_GetCaptchaNegativeCountryCodes(
    host,
    create_resource,
    common_token,
    country_codes,
    status_code,
    expected_result,
    response_place,
):
    resource_id = create_resource

    resource = Resource(host, common_token["access_token"], resource_id=resource_id)
    response = resource.GetResource()
    domain_id = response.json()["domains"][0]["id"]

    body = {
        "domain_ids": [domain_id],
        "step": 15,
        "date_start": "2024-01-26T13:41:07.611Z",
        "date_end": "2024-09-02T13:41:07.611Z",
        "country_codes": country_codes,
    }

    statistic = Statistic(host, common_token["access_token"])
    response = statistic.PostGetBSCaptcha(body=body)
    assert response.status_code == status_code
    r = response.json()

    if status_code in [400, 404]:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert r["detail"] == expected_result
        elif response_place == "msg":
            assert r["detail"][0]["msg"] == expected_result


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
def test_GetCaptchaWithTokens(host, token, status_code, expected_result):
    statistic = Statistic(host, token)
    response = statistic.PostGetBSCaptcha()
    assert response.status_code == status_code
    assert response.json()["detail"] == expected_result


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
def test_GetCaptchaCountrySort(host, create_resource, common_token):
    resource_id = create_resource

    resource = Resource(host, common_token["access_token"], resource_id=resource_id)
    response = resource.GetResource()
    domain_id = response.json()["domains"][0]["id"]

    body = {
        "domain_ids": [domain_id],
        "step": 15,
        "date_start": "2025-01-26T13:41:07.611Z",
        "date_end": "2025-03-02T13:41:07.611Z",
        "country_codes": ["US", "RU"],
    }

    statistic = Statistic(host, common_token["access_token"])
    response = statistic.PostGetBSCaptcha(body=body)
    assert response.status_code == 200
    assert response.json()["country_codes"] == body["country_codes"]

    body = {**body, **{"country_codes": ["RU"]}}

    response = statistic.PostGetBSCaptcha(body=body)
    assert response.status_code == 200
    assert response.json()["country_codes"] == body["country_codes"]

    body = {**body, **{"country_codes": ["AR"]}}

    response = statistic.PostGetBSCaptcha(body=body)
    assert response.status_code == 200
    assert response.json()["country_codes"] == body["country_codes"]

    body = {
        **body,
        **{
            "country_codes": [
                "BF",
                "BI",
                "BT",
                "VU",
                "GB",
                "HU",
                "VE",
                "VN",
                "GA",
                "HT",
                "GY",
                "GM",
                "GH",
                "GT",
            ]
        },
    }

    response = statistic.PostGetBSCaptcha(body=body)
    assert response.status_code == 200
    assert response.json()["country_codes"] == body["country_codes"]
