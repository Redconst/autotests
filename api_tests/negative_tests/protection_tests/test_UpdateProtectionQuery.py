import requests
import pytest
from requests_toolbelt.utils import dump
import requests
from negative_tests.constants import COMMON_USER as common_user
from negative_tests.api_requests.web_protection import (
    WebProtection,
)
from negative_tests.api_requests.usefull_methods import (
    Usefull_methods,
)
from negative_tests.api_requests.resource import Resource


def auth(bearer_token):
    return {"Authorization": f"Bearer {bearer_token}", "Cache-Control": "no-store"}


@pytest.mark.skip(reason="не работает")
@pytest.mark.parametrize("common_token", [common_user], indirect=True)
@pytest.mark.parametrize(
    "geoip_mode,redirect_to_https_enabled,redirect_from_www_enabled,iphash_enabled,upstream_scheme,is_enabled,status_code,expected_result",
    [
        ("disabled", True, True, True, "http", True, 200, ""),
        ("allow_except", True, True, True, "http", True, 200, ""),
        ("allow_except", False, True, True, "http", True, 200, ""),
        ("deny_except", True, False, True, "http", True, 200, ""),
        ("allow_except", True, True, False, "http", True, 200, ""),
        ("deny_except", False, False, True, "http", True, 200, ""),
        ("disabled", True, False, False, "http", True, 200, ""),
        ("deny_except", False, True, False, "http", True, 200, ""),
        ("disabled", False, False, False, "http", True, 200, ""),
        ("disabled", False, False, False, "https", True, 200, ""),
        ("disabled", False, False, False, "https", False, 200, ""),
        (
            "",
            False,
            True,
            False,
            "http",
            True,
            400,
            "Input should be 'disabled', 'allow_except' or 'deny_except'",
        ),
        (
            "xcvxc",
            False,
            True,
            False,
            "http",
            True,
            400,
            "Input should be 'disabled', 'allow_except' or 'deny_except'",
        ),
        (
            None,
            False,
            True,
            False,
            "http",
            True,
            400,
            "Input should be 'disabled', 'allow_except' or 'deny_except'",
        ),
        (
            "disabled",
            "",
            True,
            False,
            "http",
            True,
            400,
            "Input should be a valid boolean, unable to interpret input",
        ),
        (
            "disabled",
            "sdf",
            True,
            False,
            "http",
            True,
            400,
            "Input should be a valid boolean, unable to interpret input",
        ),
        (
            "disabled",
            None,
            True,
            False,
            "http",
            True,
            400,
            "Input should be a valid boolean",
        ),
        (
            "disabled",
            True,
            "",
            False,
            "http",
            True,
            400,
            "Input should be a valid boolean, unable to interpret input",
        ),
        (
            "disabled",
            True,
            "fds",
            False,
            "http",
            True,
            400,
            "Input should be a valid boolean, unable to interpret input",
        ),
        (
            "disabled",
            True,
            None,
            False,
            "http",
            True,
            400,
            "Input should be a valid boolean",
        ),
        (
            "disabled",
            False,
            False,
            "fds",
            "https",
            False,
            400,
            "Input should be a valid boolean, unable to interpret input",
        ),
        (
            "disabled",
            False,
            False,
            None,
            "https",
            False,
            400,
            "Input should be a valid boolean",
        ),
        (
            "disabled",
            False,
            False,
            "",
            "https",
            False,
            400,
            "Input should be a valid boolean, unable to interpret input",
        ),
        (
            "disabled",
            False,
            False,
            False,
            "",
            True,
            400,
            "Input should be 'https' or 'http'",
        ),
        (
            "disabled",
            False,
            False,
            False,
            "sdf",
            True,
            400,
            "Input should be 'https' or 'http'",
        ),
        (
            "disabled",
            False,
            False,
            False,
            None,
            True,
            400,
            "Input should be 'https' or 'http'",
        ),
        (
            "disabled",
            False,
            False,
            False,
            "https",
            None,
            400,
            "Input should be a valid boolean",
        ),
        (
            "disabled",
            False,
            False,
            False,
            "https",
            "sdf",
            400,
            "Input should be a valid boolean, unable to interpret input",
        ),
        (
            "disabled",
            False,
            False,
            False,
            "https",
            "",
            400,
            "Input should be a valid boolean, unable to interpret input",
        ),
    ],
)
def test_UpdateProtection(
    host,
    geoip_mode,
    redirect_to_https_enabled,
    redirect_from_www_enabled,
    iphash_enabled,
    upstream_scheme,
    is_enabled,
    common_token,
    status_code,
    expected_result,
):
    user = Usefull_methods(host, common_token["access_token"])
    resource_id = user.Create_user()

    protection = WebProtection(
        host, common_token["access_token"], resource_id=resource_id
    )
    response = protection.PutUpdateProtectionQuery(
        body={
            "geoip_mode": geoip_mode,
            "redirect_to_https_enabled": redirect_to_https_enabled,
            "redirect_from_www_enabled": redirect_from_www_enabled,
            "iphash_enabled": iphash_enabled,
            "upstream_scheme": upstream_scheme,
            "is_enabled": is_enabled,
        }
    )
    assert response.status_code == status_code, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(status_code)
    )

    if status_code == 400:
        assert response.json()["detail"][0]["msg"] == expected_result

    resource = Resource(host, common_token["access_token"], resource_id=resource_id)
    response = resource.DeleteResource()

    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(200)
    )


@pytest.mark.skip(reason="не работает")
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
def test_UpdateProtectionWithTokens(host, token, status_code, expected_result):
    protection = WebProtection(host, token, resource_id=1234)
    response = protection.PutUpdateProtectionQuery(
        body={
            "geoip_mode": "disabled",
            "redirect_to_https_enabled": True,
            "redirect_from_www_enabled": True,
            "iphash_enabled": True,
            "upstream_scheme": "https",
            "is_enabled": True,
        }
    )
    assert response.status_code == status_code, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(status_code)
    )
    assert response.json()["detail"] == expected_result
