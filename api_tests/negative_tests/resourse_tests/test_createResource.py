import requests
import pytest
from requests_toolbelt.utils import dump
from api_autotest.api_tests.negative_tests.constants import USER as User
from api_autotest.api_tests.negative_tests.api_requests.resource import Resource
from dotenv import load_dotenv
import os


def env_value(*names, default=None):
    for name in names:
        value = os.getenv(name)
        if value not in (None, ""):
            return value
    return default


@pytest.mark.parametrize("common_token", [User], indirect=True)
@pytest.mark.parametrize(
    "name,domains,status_code,expected_result,response_place",
    [
        (
            "auto_test_resource",
            [],
            400,
            "No domains specified",
            "msg",
        ),  # пустой блок с доменами
        (
            "auto_test_resource",
            [{"url": ""}],
            400,
            "Empty domain",
            "msg",
        ),  # пустой домен
        ("auto_test_resource",[{"url": None}],400,"Input should be a valid string","msg"),
        ("auto_test_resource", [{}], 400, "Field required", "msg"),  # пустой объект
        (
            "auto_test_resource",
            None,
            400,
            "Input should be a valid list",
            "msg",
        ),  # пустой объект
        (
            "auto_test_resource",
            123,
            400,
            "Input should be a valid list",
            "msg",
        ),  # пустой объект
        (None, [{"url": "autoresource.ba-qa.ru"}], 201, "", ""),  # None имя
        (
            "auto_test_resource",
            [{"url": "autoresource.ba-qa.ru"}],
            201,
            "",
            "",
        ),  # обычное имя
        (
            "",
            [{"url": "sdf4.com"}],
            400,
            "String should have at least 1 character",
            "msg",
        ),  # пустое имя
        (
            "auto_test_resource",
            [{"url": "костя.ква-ква-солар.рф"}],
            400,
            "Domains already exists: {'костя.ква-ква-солар.рф'}",
            "detail",
        ),  # существующий в системе домен
        (
            "auto_test_resource",
            [{"url": ":;g/а.com"}],
            400,
            "Codepoint U+003A at position 1 of ':;g/а' not allowed",
            "msg",
        ),  # Проблемы в доменном имени
        (
            "auto_test_resource",
            [{"url": "sdf1."}],
            400,
            "Invalid hostname.",
            "msg",
        ),  # Проблемы в региональном имени
        (
            "auto_test_resource",
            [{"url": "sdf3.com"}],
            400,
            "url: sdf3.com not configured on public DNS servers.",
            "detail",
        ),  # несуществующий домен
        (
            "auto_test_resource",
            [{"url": "sdf3.com"}, {"url": f"1{os.getenv('do_not_touch_resource')}"}],
            400,
            "url: sdf3.com not configured on public DNS servers.",
            "detail",
        ),  # один из доменов не существует
    ],
)
def test_createresource(
    host, common_token, name, domains, status_code, expected_result, response_place
):
    resource = Resource(host, common_token["access_token"])
    response = resource.GetResources(params={"rname": os.getenv("DO_NOT_TOUCH_RESOURCE")})
    # пытаемся найти ресурс, если нашли сносим
    try:
        res_id = response.json()["items"][0]["id"]
    except (TypeError,IndexError,KeyError) as e:
        print(f"Произошла ошибка: {type(e).__name__}")
        res_id = None
    if res_id != None:
        resource = Resource(host, common_token["access_token"], resource_id=res_id)
        response = resource.DeleteResource()

    response = resource.PostCreateResource(body={"name": name, "domains": domains})
    resource.Check(response, status_code, expected_result)

    # assert response.json()["detail"][1]["msg"] == expected_result, f"Ошибка в detail, пришло - {str(response.json()["detail"][1]["msg"])} ожидалось - {expected_result}"
    if status_code == 201:
        id = response.json()["id"]
        response = resource.PostCreateResource(body={"name": name, "domains": domains})
        assert response.status_code == 400, (
            "Ошибка в статус коде, пришло - "
            + str(response.status_code)
            + str(dump.dump_all(response).decode("utf-8"))
            + " ожидалось -"
            + str(status_code)
        )
        assert (
            response.json()["detail"]
            == "Domains already exists: {'autoresource.ba-qa.ru'}"
        ), "Ошибка в detail, пришло - " + str(response.json()["detail"])
        resource = Resource(host, common_token["access_token"], resource_id=id)

        response = resource.DeleteResource()
        assert response.status_code == 204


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
def test_createresourceWithTokens(host, token):
    resource = Resource(host, token)
    response = resource.PostCreateResource(
        body={"name": "auto_test_resource", "domains": "sdf3.com"}
    )
    assert response.status_code == 401
    assert response.json()["detail"] in ["Incorrect token.","Unauthenticated","Token expired.",'Not authenticated.']


@pytest.mark.parametrize("common_token", [User], indirect=True)
@pytest.mark.parametrize(
    "name_1,domains_1,name_2,domains_2,status_code,expected_result,response_place",
    [
        (
            "первый ресурс",
            [{"url": "костя.s-k-test.ru"}],
            "второй ресурс",
            [{"url": "костя.s-k-test.ru"}],
            400,
            "Duplicated urls in: ['костя.s-k-test.ru', 'костя.s-k-test.ru']",
            "",
        ),  # одинаковые домены
        (
            "auto_test_resource",
            [{"url": "sdf3.com"}],
            "auto_test_resource",
            [{"url": os.getenv("DO_NOT_TOUCH_RESOURCE")}],
            400,
            "url: sdf3.com not configured on public DNS servers.",
            "detail",
        ),  # один из доменов не существует
        (
            "auto_test_resource",
            [{"url": "sdf3.com"}],
            "auto_test_resource",
            [{"url": "sdf8.com"}],
            400,
            "url: sdf3.com not configured on public DNS servers.",
            "detail",
        ),  # оба домена не существуют и разные
        (
            "auto_test_resource",
            [{"url": "sdf3.com"}],
            "auto_test_resource",
            [{"url": "sdf3.com"}],
            400,
            "Duplicated urls in: ['sdf3.com', 'sdf3.com']",
            "detail",
        ),  # оба домена не существуют и одинаковые
        (
            "auto_test_resource",
            [{"url": f"1{os.getenv('do_not_touch_resource')}"}],
            "auto_test_resource",
            [{"url": f"2{os.getenv('do_not_touch_resource')}"}],
            201,
            "",
            "detail",
        ),  # оба домена валидные и разные
        (
            "auto_test_resource",
            [{"url": "sdf2.com"}],
            "auto_test_resource",
            [{"url": ""}],
            400,
            "Input should be a valid dictionary or object to extract fields from",
            "msg",
        ),  # пустой домен
        (
            "auto_test_resource",
            [{"url": "sdf2.com"}],
            "auto_test_resource",
            [],
            400,
            "Input should be a valid dictionary or object to extract fields from",
            "msg",
        ),  # пустой объект
    ],
)
def test_createLotsresource(
    host,
    common_token,
    create_resource,
    name_1,
    domains_1,
    name_2,
    domains_2,
    status_code,
    expected_result,
    response_place,
):
    resource = Resource(host, common_token["access_token"])
    response = resource.PostCreateResource(
        body=[
            {"name": name_1, "domains": domains_1},
            {"name": name_2, "domains": domains_2},
        ]
    )
    resource.Check(response, status_code, expected_result)
    if response.status_code == 201:
        id_1 = response.json()[0]["id"]
        id_2 = response.json()[1]["id"]
        response = resource.PostCreateResource(
            body=[
                {"name": name_1, "domains": domains_1},
                {"name": name_2, "domains": domains_2},
            ]
        )
        assert response.status_code == 400, (
            "Ошибка в статус коде, пришло - "
            + str(response.status_code)
            + str(dump.dump_all(response).decode("utf-8"))
            + " ожидалось -"
            + str(status_code)
        )
        # assert "Domains already exists:" in response.json()["detail"], "Ошибка в detail, пришло - " + str(response.json()["detail"])
        # assert domains_1 in response.json()["detail"]
        # assert domains_2 in response.json()["detail"]
        resource = Resource(host, common_token["access_token"], resource_id=id_1)
        response = resource.DeleteResource()
        assert response.status_code == 204
        resource = Resource(host, common_token["access_token"], resource_id=id_2)
        response = resource.DeleteResource()
        assert response.status_code == 204
