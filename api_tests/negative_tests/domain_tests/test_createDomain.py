import pytest
from requests_toolbelt.utils import dump
from negative_tests.constants import USER as User
from negative_tests.api_requests.domain import Domain


@pytest.mark.parametrize("common_token", [User], indirect=True)
def test_createDomainsNegative(host, create_resource, common_token):
    resource_id = create_resource
    domain = Domain(host, common_token["access_token"], resource_id=resource_id)
    response = domain.PostCreateDomains(body=[{"url": "костян5.s-k-test.ru"}])
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(status_code)
    )

    domain_id = response.json()[0]["id"]
    domain = Domain(
        host, common_token["access_token"], resource_id=resource_id, domain_id=domain_id
    )
    response = domain.DeleteDomains(params={"did": domain_id})
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(204)
    )


@pytest.mark.parametrize("common_token", [User], indirect=True)
@pytest.mark.parametrize(
    "resource_id,Body,status_code,expected_result,response_place",
    [
        pytest.param(
            1125,
            [{"url": "s-k-test.ru"}],
            400,
            "url: s-k-test.ru already exists",
            "detail",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # уже существующий домен на другом юзере
        pytest.param(
            1125,
            [{"url": "ff2.com"}],
            400,
            "url: ff2.com already exists",
            "detail",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # уже существующий домен на этом же юзере
        pytest.param(
            1125,
            [{"url": ""}],
            400,
            "Invalid hostname format.",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # пустой url
        pytest.param(
            1125,
            [{"url": "dfsdf"}],
            400,
            "Invalid hostname format.",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # кривой url
        (1125, [{}], 400, "Field required", "msg"),  # пустой объект
        (
            9999,
            [{"url": "костян5.s-k-test.ru"}],
            404,
            "Resource 9999 was not found",
            "detail",
        ),  # не существующий ресурс
        pytest.param(
            1455,
            [{"url": "костян2.s-k-test.ru"}],
            404,
            "resource_resource(1455) is not found.",
            "detail",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # удаленный ресурс
        pytest.param(
            1429,
            [{"url": "костян2.s-k-test.ru"}],
            404,
            "resource_resource(1429) is not found.",
            "detail",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # с другого юзера ресурс
        (
            "sdf",
            [{"url": "костян5.s-k-test.ru"}],
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),  # кривой ресурс
        (
            "",
            [{"url": "костян5.s-k-test.ru"}],
            404,
            "Not Found",
            "detail",
        ),  # пустой ресурс
        (
            None,
            [{"url": "костян5.s-k-test.ru"}],
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),  # None ресурc
    ],
)
def test_createDomainsNegative(
    host, resource_id, Body, common_token, status_code, expected_result, response_place
):
    domain = Domain(host, common_token["access_token"], resource_id=resource_id)
    response = domain.PostCreateDomains(body=Body)
    assert response.status_code == status_code, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(status_code)
    )

    if status_code in [400, 404]:
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result
    elif status_code == 201:
        domain_id = response.json()[0]["id"]
        domain = Domain(
            host,
            common_token["access_token"],
            resource_id=resource_id,
            domain_id=domain_id,
        )
        response = domain.DeleteDomains(params={"did": domain_id})
        assert response.status_code == 204, (
            "Ошибка в статус коде, пришло - "
            + str(response.status_code)
            + str(dump.dump_all(response).decode("utf-8"))
            + " ожидалось -"
            + str(204)
        )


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
def test_createDomainsWithTokens(host, token, status_code, expected_result):
    domain = Domain(host, token, resource_id=1477)
    response = domain.PostCreateDomains(body=[{"url": "костян3.s-k-test.ru"}])
    assert response.status_code == status_code
    assert response.json()["detail"] == expected_result
