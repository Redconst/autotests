import requests
import pytest
from api_autotest.api_tests.admin_tests.api_requests.organization import Organization


def test_updateOrganizationPositive(iam_url, admin_token):
    organization = Organization(iam_url, access_token=admin_token["access_token"])
    response = organization.PostCreateOrganization(
        body={
            "name": "test_org_kost",
            "displayName": "test_org_kost",
            "PlatformUrls": [],
        }
    )

    assert response.status_code == 200
    r = response.json()
    org_id = r["data"]["id"]

    organization = Organization(
        iam_url, access_token=admin_token["access_token"], organization_id=org_id
    )

    body = ["https://pupupu.ru"]
    response = organization.PutUpdateOrganization(body={"platformUrls": body})
    assert response.status_code == 200

    response = organization.GetOrganization()
    assert response.json()["data"]["platformUrls"] == body

    body = ["https://пупупу.рф", "https://abyrvalg.рф"]
    response = organization.PutUpdateOrganization(body={"platformUrls": body})
    assert response.status_code == 200

    response = organization.GetOrganization()
    assert response.json()["data"]["platformUrls"] == body

    response = organization.DeleteOrganization()


def test_updateOrganizationWhitelabel(iam_url, admin_token):
    organization = Organization(iam_url, access_token=admin_token["access_token"])
    response = organization.PostCreateOrganization(
        body={
            "name": "test_org_kost",
            "displayName": "test_org_kost",
            "PlatformUrls": [],
        }
    )

    assert response.status_code == 200
    r = response.json()
    org_id = r["data"]["id"]

    organization = Organization(
        iam_url,
        access_token=admin_token["access_token"],
        organization_id="3b81f9b6-802a-4dc8-8589-02d474cd6c57",
    )

    response = organization.GetOrganization()
    built_in_whiteLabel = response.json()["data"]["whiteLabel"]

    organization = Organization(
        iam_url, access_token=admin_token["access_token"], organization_id=org_id
    )

    response = organization.GetOrganization()
    whiteLabel = response.json()["data"]["whiteLabel"]

    body = ["https://pupupu.ru"]
    response = organization.PutUpdateOrganization(body={"platformUrls": body})
    assert response.status_code == 200

    response = organization.GetOrganization()
    assert response.json()["data"]["platformUrls"] == body
    assert response.json()["data"]["whiteLabel"] == whiteLabel

    response = organization.PutUpdateOrganization(
        body={"whiteLabel": built_in_whiteLabel}
    )
    assert response.status_code == 200

    response = organization.GetOrganization()
    assert response.json()["data"]["platformUrls"] == body
    assert response.json()["data"]["whiteLabel"] == built_in_whiteLabel

    response = organization.DeleteOrganization()


def test_updateOrganizationNegativeDuplicate(iam_url, admin_token):
    organization = Organization(iam_url, access_token=admin_token["access_token"])
    response = organization.PostCreateOrganization(
        body={
            "name": "test_org_kost",
            "displayName": "test_org_kost",
            "PlatformUrls": [],
        }
    )

    assert response.status_code == 200
    r = response.json()
    org_id = r["data"]["id"]

    organization = Organization(
        iam_url, access_token=admin_token["access_token"], organization_id=org_id
    )

    body = ["https://pupupu.ru"]
    response = organization.PutUpdateOrganization(body={"platformUrls": body})
    assert response.status_code == 200

    response = organization.GetOrganization()
    assert response.json()["data"]["platformUrls"] == body

    response = organization.PutUpdateOrganization(body={"platformUrls": body + body})
    assert response.status_code == 400

    response = organization.GetOrganization()
    assert response.json()["data"]["platformUrls"] == body

    response = organization.DeleteOrganization()


@pytest.mark.parametrize(
    "org_id,status_code,expected_result,response_place",
    [
        (123.2, 400, "", "msg"),
        (
            "111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111133",
            400,
            "",
            "msg",
        ),  # превышение максимального количества символов
        (True, 400, "", "msg"),
        (None, 400, "", "msg"),
    ],
)
def test_updateOrganizationNegativeID(
    iam_url, admin_token, org_id, status_code, expected_result, response_place
):
    organization = Organization(
        iam_url, access_token=admin_token["access_token"], organization_id=org_id
    )

    body = ["https://pupupu.ru"]
    response = organization.PutUpdateOrganization(body={"platformUrls": body})
    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize(
    "body,status_code,expected_result,response_place",
    [
        (123.2, 400, "", "msg"),
        (
            "111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111133",
            400,
            "",
            "msg",
        ),  # превышение максимального количества символов
        (True, 400, "", "msg"),
        (None, 400, "", "msg"),
        ([123.2], 400, "", "msg"),
        (
            [
                "111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111133"
            ],
            400,
            "",
            "msg",
        ),  # превышение максимального количества символов
        ([True], 400, "", "msg"),
        ([None], 400, "", "msg"),
    ],
)
def test_updateOrganizationNegativebody(
    iam_url, admin_token, body, status_code, expected_result, response_place
):
    organization = Organization(
        iam_url,
        access_token=admin_token["access_token"],
        organization_id="87272524-d0a5-4f42-b9cf-678b70036911",
    )

    response = organization.PutUpdateOrganization(body={"platformUrls": body})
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
        ),  # админский протухший токен
    ],
)
def test_UpdateOrganizationNegativeWithTokens(
    iam_url, token, status_code, expected_result
):
    organization = Organization(iam_url, access_token=token)
    response = organization.PutUpdateOrganization()

    assert response.status_code == status_code
    assert response.json()["detail"] == expected_result
