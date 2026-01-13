import requests
import pytest
from requests_toolbelt.utils import dump
from api_autotest.api_tests.negative_tests.constants import USER as User
from api_autotest.api_tests.negative_tests.api_requests.resource import Resource
from api_autotest.api_tests.admin_tests.api_requests.payment import Payment
from api_autotest.api_tests.admin_tests.api_requests.iam import Iam
from dotenv import load_dotenv
import os
import random
import datetime


def formatTimeToSeconds(time):
    return datetime.datetime.strftime(
        datetime.datetime.fromisoformat(str(time)), "%Y-%m-%d %H:%M:%S"
    )


@pytest.mark.parametrize(
    "user_uuid,status_code,expected_result,response_place",
    [
        (-1, 400, "", "msg"),
        (0.1, 400, "", "msg"),
        (
            "111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111",
            400,
            "",
            "msg",
        ),
        (1, 400, "", "msg"),
        ("132", 400, "", "msg"),
        (None, 400, "", "msg"),
    ],
)
def test_updateTariffNegativeuser_uuid(
    admin_host,
    admin_token,
    admin_user_uuid,
    user_uuid,
    status_code,
    expected_result,
    response_place,
):
    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=admin_user_uuid,
        tariff_id="61e95fcb-3fd0-4689-b754-ef3a6375d6f0",
    )
    # навешиваем демо
    response = payment.PostSubscribeToTariff(
        params={"schedule": False, "no_charge": True}
    )  # Demo-tarif-AntiDDoS
    assert response.status_code == 200

    payment = Payment(
        admin_host, access_token=admin_token["access_token"], user_uuid=user_uuid
    )

    response = payment.PutUpdateUserTariff(
        params={"end_date": "2025-09-10T12:54:11.104Z"}
    )
    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize(
    "end_date,status_code,expected_result,response_place",
    [
        (-1, 400, "", "msg"),
        (0.1, 400, "", "msg"),
        (
            "111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111",
            400,
            "",
            "msg",
        ),
        (1, 400, "", "msg"),
        ("132", 400, "", "msg"),
        (None, 400, "", "msg"),
    ],
)
def test_updateTariffNegativeend_date(
    admin_host,
    admin_token,
    admin_user_uuid,
    end_date,
    status_code,
    expected_result,
    response_place,
):
    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=admin_user_uuid,
        tariff_id="61e95fcb-3fd0-4689-b754-ef3a6375d6f0",
    )
    # навешиваем демо
    response = payment.PostSubscribeToTariff(
        params={"schedule": False, "no_charge": True}
    )  # Demo-tarif-AntiDDoS
    assert response.status_code == 200

    payment = Payment(
        admin_host, access_token=admin_token["access_token"], user_uuid=admin_user_uuid
    )

    response = payment.PutUpdateUserTariff(params={"end_date": end_date})
    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


def test_updateTariffNegative(admin_host, admin_token, create_user, admin_user_uuid):
    user_uuid = create_user(admin_host, admin_token)

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=user_uuid,
        tariff_id="0a0dd6cb-0476-474d-ba25-b81bea45aed8",
    )
    # навешиваем платный
    response = payment.PostSubscribeToTariff(
        params={"schedule": False, "no_charge": True}
    )  # Защита веб-сайтов «Стандарт» в составе WEB AntiDDoS за 5 Мбит/с
    assert response.status_code == 400

    payment = Payment(
        admin_host, access_token=admin_token["access_token"], user_uuid=admin_user_uuid
    )

    response = payment.PutUpdateUserTariff(
        params={"end_date": formatTimeToSeconds(datetime.datetime.now())}
    )
    assert response.status_code == 400


def test_updateTariffNegativeDemo(
    admin_host, admin_token, create_user, admin_user_uuid
):
    user_uuid = create_user(admin_host, admin_token)

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=admin_user_uuid,
        tariff_id="61e95fcb-3fd0-4689-b754-ef3a6375d6f0",
    )
    # навешиваем демо
    response = payment.PostSubscribeToTariff(
        params={"schedule": False, "no_charge": True}
    )  # Demo-tarif-AntiDDoS
    assert response.status_code == 200

    payment = Payment(
        admin_host, access_token=admin_token["access_token"], user_uuid=admin_user_uuid
    )

    response = payment.PutUpdateUserTariff(
        params={"end_date": formatTimeToSeconds(datetime.datetime.now())}
    )
    assert response.status_code == 400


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
def test_updateTariffNegativeWithTokens(
    admin_host, token, admin_user_uuid, status_code, expected_result
):
    payment = Payment(admin_host, access_token=token, user_uuid=admin_user_uuid)

    response = payment.DeleteUserTariff(params={"user_uuid ": admin_user_uuid})
    assert response.status_code == status_code
    assert response.json()["detail"] == expected_result
