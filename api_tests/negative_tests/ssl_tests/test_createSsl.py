import requests
import pytest
from requests_toolbelt.utils import dump
import requests
from negative_tests.constants import COMMON_USER as common_user
from negative_tests.constants import CERT as cert
from negative_tests.constants import PRIVATE as private
from negative_tests.constants import OLD_CERT as old_cert
from negative_tests.constants import OLD_PRIVATE as old_private
from negative_tests.constants import (
    STABLE_RES_ID as stable_res_id,
)
from negative_tests.constants import (
    STABLE_DOM_ID as stable_dom_id,
)
from negative_tests.api_requests.resource import Resource
from negative_tests.api_requests.web_protection import (
    WebProtection,
)
from negative_tests.api_requests.ssl import Ssl
from negative_tests.api_requests.usefull_methods import (
    Usefull_methods,
)


# добавить кастомную просрочку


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
        (9999999, 404, "is not found.", "detail"),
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
        ),
        (0, 404, "is not found.", "detail"),
    ],
)
def test_createSslNegativeResource(
    host, common_token, res_id, status_code, expected_result, response_place
):
    ssl = Ssl(host, common_token["access_token"], resource_id=res_id)
    response = ssl.PostCreateSsl(body={"domain_id": 123, "ssl_type": "letsencrypt"})

    assert response.status_code == status_code
    r = response.json()

    if status_code in [400, 404]:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert expected_result in r["detail"]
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
        (9999999, 404, "is not found.", "detail"),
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
        ),
        (0, 404, "is not found.", "detail"),
    ],
)
def test_createSslNegativeResourceBody(
    host,
    create_resource,
    common_token,
    res_id,
    status_code,
    expected_result,
    response_place,
):
    resource_id = create_resource

    resource = Resource(host, common_token["access_token"], resource_id=resource_id)
    response = resource.GetResource()
    domain_id = response.json()["domains"][0]["id"]

    ssl = Ssl(host, common_token["access_token"], resource_id=res_id)
    response = ssl.PostCreateSsl(
        body={"resource_id": res_id, "domain_id": domain_id, "ssl_type": "letsencrypt"}
    )

    assert response.status_code == status_code
    r = response.json()

    ssl = Ssl(
        host, common_token["access_token"], resource_id=resource_id, domain_id=domain_id
    )
    response = ssl.DeleteSsl()

    if status_code in [400, 404]:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert expected_result in r["detail"]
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
        (9999999, 404, "wp_protecteddomain(9999999) is not found.", "detail"),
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
            404,
            "wp_protecteddomain(0) is not found.",
            "detail",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # приходит 200
    ],
)
def test_createSslNegativeDomain(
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

    ssl = Ssl(host, common_token["access_token"], resource_id=resource_id)
    response = ssl.PostCreateSsl(
        body={"domain_id": domain_id, "ssl_type": "letsencrypt"}
    )

    assert response.status_code == status_code
    r = response.json()

    ssl = Ssl(
        host, common_token["access_token"], resource_id=resource_id, domain_id=domain_id
    )
    response = ssl.DeleteSsl()

    if status_code in [400, 404]:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert r["detail"] == expected_result
        elif response_place == "msg":
            assert r["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
@pytest.mark.parametrize(
    "ssl_type,certificate,private_key,status_code,expected_result,response_place",
    [
        (
            "",
            cert,
            private,
            400,
            "Input should be 'letsencrypt', 'custom' or 'missing'",
            "msg",
        ),
        (
            "sdf",
            cert,
            private,
            400,
            "Input should be 'letsencrypt', 'custom' or 'missing'",
            "msg",
        ),
        (
            None,
            cert,
            private,
            400,
            "Input should be 'letsencrypt', 'custom' or 'missing'",
            "msg",
        ),
        (
            9999999,
            cert,
            private,
            400,
            "Input should be 'letsencrypt', 'custom' or 'missing'",
            "msg",
        ),
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            cert,
            private,
            400,
            "Input should be 'letsencrypt', 'custom' or 'missing'",
            "msg",
        ),
        (
            123.2,
            cert,
            private,
            400,
            "Input should be 'letsencrypt', 'custom' or 'missing'",
            "msg",
        ),
        pytest.param(
            "custom",
            0,
            private,
            500,
            "",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # приходит 500
        ("custom", "", private, 400, "Invalid certificate", "msg"),
        ("custom", "sdf", private, 400, "Invalid certificate", "msg"),
        (
            "custom",
            None,
            private,
            400,
            "You must provide a certificate and key pair",
            "msg",
        ),
        pytest.param(
            "custom",
            9999999,
            private,
            500,
            "Invalid certificate",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # приходит 500
        pytest.param(
            "custom",
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            private,
            500,
            "Invalid certificate",
            "detail",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # приходит 500
        pytest.param(
            "custom",
            123.2,
            private,
            500,
            "Invalid certificate",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # приходит 500
        pytest.param(
            "custom",
            0,
            private,
            500,
            "Invalid certificate",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # приходит 500
        pytest.param(
            "custom",
            cert,
            0,
            500,
            "",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # приходит 500
        (
            "custom",
            cert,
            "",
            400,
            "Value error, ",
            "msg",
        ),  # залупа ???????? [{'ctx': {'error': {}}, 'loc': ['body', 'private_key'], 'msg': 'Value error, ', 'type': 'value_error'}]
        ("custom", cert, "sdf", 400, "Value error, ", "msg"),  # залупа ????????
        (
            "custom",
            cert,
            None,
            400,
            "You must provide a certificate and key pair",
            "msg",
        ),
        pytest.param(
            "custom",
            cert,
            9999999,
            500,
            "Value error, ",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # приходит 500
        pytest.param(
            "custom",
            cert,
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            500,
            "Value error, ",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # приходит 500
        ("custom", cert, 123.2, 400, "Argument must be a string or a bytes.", "msg"),
        ("custom", cert, 0, 400, "Argument must be a string or a bytes.", "msg"),
    ],
)
def test_createSslNegative(
    host,
    create_resource,
    common_token,
    ssl_type,
    certificate,
    private_key,
    status_code,
    expected_result,
    response_place,
):
    resource_id = create_resource

    resource = Resource(host, common_token["access_token"], resource_id=resource_id)
    response = resource.GetResource()
    domain_id = response.json()["domains"][0]["id"]

    ssl = Ssl(host, common_token["access_token"], resource_id=resource_id)
    response = ssl.PostCreateSsl(
        body={
            "domain_id": domain_id,
            "ssl_type": ssl_type,
            "certificate": certificate,
            "private_key": private_key,
        }
    )

    assert response.status_code == status_code
    r = response.json()

    ssl = Ssl(
        host, common_token["access_token"], resource_id=resource_id, domain_id=domain_id
    )
    response = ssl.DeleteSsl()

    if status_code in [400, 404]:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert r["detail"] == expected_result
        elif response_place == "msg":
            assert r["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
def test_createSslCustom(host, create_resource, common_token):
    resource_id = create_resource
    resource = Resource(host, common_token["access_token"], resource_id=resource_id)
    response = resource.GetResource()
    domain_id = response.json()["domains"][0]["id"]

    ssl = Ssl(host, common_token["access_token"], resource_id=resource_id)
    response = ssl.PostCreateSsl(
        body={
            "domain_id": domain_id,
            "ssl_type": "custom",
            "certificate": cert,
            "private_key": private,
        }
    )
    assert response.status_code == 200
    assert response.json()["detail"] == "Certificate is uploaded"
    assert response.json()["code"] == "CRT04"

    ssl = Ssl(
        host, common_token["access_token"], resource_id=resource_id, domain_id=domain_id
    )
    response = ssl.DeleteSsl()


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
def test_createSslLENotVerified(host, create_resource, common_token):
    resource_id = create_resource
    resource = Resource(host, common_token["access_token"], resource_id=resource_id)

    response = resource.GetResource()
    domain_id = response.json()["domains"][0]["id"]
    domain = response.json()["domains"][0]["url"]

    ssl = Ssl(host, common_token["access_token"], resource_id=resource_id)
    response = ssl.PostCreateSsl(
        body={"domain_id": domain_id, "ssl_type": "letsencrypt"}
    )
    assert response.status_code == 400, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(400)
    )
    assert response.json()["detail"] == f"{domain} (id:{domain_id}) is not verified."
    assert response.json()["code"] == "CRT01"

    ssl = Ssl(
        host, common_token["access_token"], resource_id=resource_id, domain_id=domain_id
    )
    response = ssl.DeleteSsl()


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
def test_createSslLE(host, common_token):
    resource_id = stable_res_id

    ssl = Ssl(host, common_token["access_token"], resource_id=resource_id)

    resource = Resource(host, common_token["access_token"], resource_id=resource_id)
    response = resource.GetResource()
    domain = response.json()["domains"][0]["url"]
    domain_id = stable_dom_id

    body = {"domain_id": domain_id, "ssl_type": "letsencrypt"}

    response = ssl.PostCreateSsl(body=body)
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(200)
    )

    assert response.json()["detail"] == "Task added to queue."
    assert response.json()["code"] == "CRT05"

    response = ssl.PostCreateSsl(body=body)
    assert response.status_code == 400, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(200)
    )
    assert response.json()["detail"] == f"{domain} LE already in process."
    assert response.json()["code"] == "CRT02"

    protection = WebProtection(
        host, common_token["access_token"], resource_id=resource_id
    )
    response = protection.GetProtection()
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(200)
    )
    assert response.json()["domains"][0]["verified_status"] == "success"
    assert response.json()["domains"][0]["ssl_type"] == "letsencrypt"

    ssl = Ssl(
        host,
        common_token["access_token"],
        resource_id=resource_id,
        domain_id=stable_dom_id,
    )
    response = ssl.DeleteSsl()


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
def test_createSslCustomOld(host, create_resource, common_token):
    resource_id = create_resource
    resource = Resource(host, common_token["access_token"], resource_id=resource_id)
    response = resource.GetResource()
    domain_id = response.json()["domains"][0]["id"]

    ssl = Ssl(host, common_token["access_token"], resource_id=resource_id)
    response = ssl.PostCreateSsl(
        body={
            "domain_id": domain_id,
            "ssl_type": "custom",
            "certificate": old_cert,
            "private_key": old_private,
        }
    )
    assert response.status_code == 400, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(400)
    )
    assert (
        response.json()["detail"][0]["msg"]
        == "The validity period of the certificate is not valid"
    )
    assert response.json()["detail"][0]["ctx"]["code"] == "CRT08"

    ssl = Ssl(
        host, common_token["access_token"], resource_id=resource_id, domain_id=domain_id
    )
    response = ssl.DeleteSsl()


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
def test_createSslWithTokens(host, token, status_code, expected_result):
    ssl = Ssl(host, token, resource_id=123)
    response = ssl.PostCreateSsl()
    assert response.status_code == status_code
    assert response.json()["detail"] == expected_result
