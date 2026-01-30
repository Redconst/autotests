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
from negative_tests.api_requests.waf import Waf


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
@pytest.mark.parametrize(
    "key,value,status_code,expected_result,response_place",
    [
        ("key", "value", 201, "", ""),
        ("", "value", 400, "Invalid header key.", "msg"),
        (123, "value", 400, "Input should be a valid string", "msg"),
        (123.33, "value", 400, "Input should be a valid string", "msg"),
        (None, "value", 400, "Input should be a valid string", "msg"),
        ("key", "", 400, "Invalid header value.", "msg"),
        ("key", 123, 400, "Input should be a valid string", "msg"),
        ("key", 123.33, 400, "Input should be a valid string", "msg"),
        ("key", None, 400, "Input should be a valid string", "msg"),
    ],
)
def test_createHeaderNegative(
    host,
    create_resource,
    common_token,
    key,
    value,
    status_code,
    expected_result,
    response_place,
):
    resource_id = create_resource

    body = [{"key": key, "value": value}]
    header = Header(host, common_token["access_token"], resource_id=resource_id)
    response = header.PostCreateHeader(body=body)
    assert response.status_code == status_code

    r = response.json()

    if status_code == 201:
        h_id = response.json()[0]["id"]
        header.DeleteHeaders(params={"id": h_id})

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert r["detail"] == expected_result
        elif response_place == "msg":
            assert r["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
@pytest.mark.parametrize(
    "body,status_code,expected_result,response_place",
    [
        (
            [{"key": "key", "value": "value"}, {"key": "key", "value": "value"}],
            400,
            "Duplicate keys found: key",
            "detail",
        ),
        (
            [{"key": "key", "value": "value"}, {"key": "key1", "value": "value"}],
            201,
            "",
            "",
        ),
        (
            [{"key": "key", "value": "value"}, {"key": "key", "value": "value1"}],
            400,
            "Duplicate keys found: key",
            "detail",
        ),
        (
            [{"key": "key1", "value": "value1"}, {"key": "key2", "value": "value2"}],
            201,
            "",
            "",
        ),
        (
            [{"key": "key", "value": "value1"}, {"key": 123, "value": "value2"}],
            400,
            "Input should be a valid string",
            "msg",
        ),
        (
            [{"key": "key", "value": "value1"}, {"key": "key", "value": 2}],
            400,
            "Input should be a valid string",
            "msg",
        ),
    ],
)
def test_createHeaderLots(
    host,
    create_resource,
    common_token,
    body,
    status_code,
    expected_result,
    response_place,
):
    resource_id = create_resource

    header = Header(host, common_token["access_token"], resource_id=resource_id)
    response = header.PostCreateHeader(body=body)
    assert response.status_code == status_code
    r = response.json()

    if status_code == 201:
        res = header.GetHeaders()
        for i in range(len(res.json())):
            header.DeleteHeaders(params={"id": res.json()[i]["id"]})

        assert r[0]["key"] == body[0]["key"]
        assert r[0]["value"] == body[0]["value"]
        assert r[1]["key"] == body[1]["key"]
        assert r[1]["value"] == body[1]["value"]

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert r["detail"] == expected_result
        elif response_place == "msg":
            assert r["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
@pytest.mark.parametrize(
    "body1,body2,status_code,expected_result,response_place",
    [
        (
            [{"key": "key", "value": "value"}],
            [{"key": "key", "value": "value"}],
            400,
            "key: key already exists.",
            "detail",
        ),
        (
            [{"key": "key", "value": "value"}],
            [{"key": "key1", "value": "value"}],
            201,
            "",
            "",
        ),
        (
            [{"key": "key", "value": "value"}],
            [{"key": "key", "value": "value1"}],
            400,
            "key: key already exists.",
            "detail",
        ),
        (
            [{"key": "key1", "value": "value1"}],
            [{"key": "key2", "value": "value2"}],
            201,
            "",
            "",
        ),
    ],
)
def test_createHeadersOneByOne(
    host,
    create_resource,
    common_token,
    body1,
    body2,
    status_code,
    expected_result,
    response_place,
):
    resource_id = create_resource

    header = Header(host, common_token["access_token"], resource_id=resource_id)
    response = header.PostCreateHeader(body=body1)
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(status_code)
    )

    response = header.PostCreateHeader(body=body2)
    assert response.status_code == status_code, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(status_code)
    )

    r = response.json()

    if status_code == 201:
        assert r[0]["key"] == body2[0]["key"]
        assert r[0]["value"] == body2[0]["value"]

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert r["detail"] == expected_result
        elif response_place == "msg":
            assert r["detail"][0]["msg"] == expected_result

    res = header.GetHeaders()
    for i in res.json():
        red = header.DeleteHeaders(params={"id": i["id"]})
        assert red.status_code == 204, (
            "Ошибка в статус коде, пришло - "
            + str(red.status_code)
            + str(dump.dump_all(red).decode("utf-8"))
            + " ожидалось -"
            + str(204)
        )


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
@pytest.mark.parametrize(
    "token,status_code,expected_result",
    [
        ("dfssdf", 401, "Not authenticated."),  # не токен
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
def test_createHeaderWithTokens(
    host, create_resource, token, status_code, expected_result
):
    resource_id = create_resource

    header = Header(host, token, resource_id=resource_id)
    response = header.PostCreateHeader()
    assert response.status_code == status_code

    assert response.json()["detail"] == expected_result
