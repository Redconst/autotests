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


def test_addTariffPositive(admin_host, admin_token, create_user):
    user_uuid = create_user(admin_host, admin_token)

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=user_uuid,
        tariff_id="61e95fcb-3fd0-4689-b754-ef3a6375d6f0",
    )
    # навешиваем демо
    response = payment.PostSubscribeToTariff(
        params={"schedule": False, "no_charge": True}
    )  # Demo-tarif-AntiDDoS
    assert response.status_code == 200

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
    assert response.status_code == 200

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=user_uuid,
        tariff_id="5c8cd2b7-72cf-484d-b1ea-9dc476265068",
    )
    # добавляем сабсервис 1
    response = payment.PostSubscribeToTariff(
        params={"schedule": False, "no_charge": True}
    )  # Защита веб-сайтов «Стандарт» в составе WEB AntiDDoS+WEB Antibot за 5 Мбит/с
    assert response.status_code == 200

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=user_uuid,
        tariff_id="e0a0acfe-c681-4a25-a04a-bb9765fd7f92",
    )
    # добавляем сабсервис 2
    response = payment.PostSubscribeToTariff(
        params={"schedule": False, "no_charge": True}
    )  # Защита веб-сайтов «Стандарт» в составе WEB AntiDDoS+WEB Antibot+WAF Lite за 5 Мбит/с и 5 RPS
    assert response.status_code == 200

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=user_uuid,
        tariff_id="ef23fe5b-b4cc-4885-a7db-81a5811f59a3",
    )
    # планируем тариф платный
    response = payment.PostSubscribeToTariff(
        params={"schedule": True, "no_charge": True}
    )  # Защита веб-сайтов «Стандарт» в составе WEB AntiDDoS+WEB Antibot+WAF Lite за 5 Мбит/с и 70 RPS
    assert response.status_code == 200


def test_addTariffDemo(admin_host, admin_token, create_user):
    user_uuid = create_user(admin_host, admin_token)

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=user_uuid,
        tariff_id="61e95fcb-3fd0-4689-b754-ef3a6375d6f0",
    )
    # навешиваем демо
    response = payment.PostSubscribeToTariff(
        params={"schedule": False, "no_charge": True}
    )  # Demo-tarif-AntiDDoS
    assert response.status_code == 200

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=user_uuid,
        tariff_id="c4d35d32-fd18-4397-bc24-0df847e8feca",
    )
    # навешиваем другой демо
    response = payment.PostSubscribeToTariff(
        params={"schedule": False, "no_charge": True}
    )  # Demo-tarif-AntiBot
    assert response.status_code == 200

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=user_uuid,
        tariff_id="dcec45ce-64d4-42bd-a679-4fefe976ca48",
    )
    # планируем демо
    response = payment.PostSubscribeToTariff(
        params={"schedule": True, "no_charge": True}
    )  # Demo-tarif-Antibot+WAF
    assert response.status_code == 200

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=user_uuid,
        tariff_id="0a0dd6cb-0476-474d-ba25-b81bea45aed8",
    )
    # планируем платный
    response = payment.PostSubscribeToTariff(
        params={"schedule": True, "no_charge": True}
    )  # Защита веб-сайтов «Стандарт» в составе WEB AntiDDoS за 5 Мбит/с
    assert response.status_code == 200


def test_addTariffNegativeDemo(admin_host, admin_token, create_user):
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
    assert response.status_code == 200

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=user_uuid,
        tariff_id="61e95fcb-3fd0-4689-b754-ef3a6375d6f0",
    )
    # пытаемся навешивать демо
    response = payment.PostSubscribeToTariff(
        params={"schedule": False, "no_charge": True}
    )  # Demo-tarif-AntiDDoS
    assert response.status_code == 400

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=user_uuid,
        tariff_id="61e95fcb-3fd0-4689-b754-ef3a6375d6f0",
    )
    # планируем демо
    response = payment.PostSubscribeToTariff(
        params={"schedule": True, "no_charge": True}
    )  # Demo-tarif-AntiDDoS
    assert response.status_code == 200


@pytest.mark.parametrize(
    "schedule,status_code,expected_result,response_place",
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
def test_addTariffNegativeSchedule(
    admin_host,
    admin_token,
    create_user,
    schedule,
    status_code,
    expected_result,
    response_place,
):
    user_uuid = create_user(admin_host, admin_token)

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=user_uuid,
        tariff_id="0a0dd6cb-0476-474d-ba25-b81bea45aed8",
    )
    # навешиваем платный
    response = payment.PostSubscribeToTariff(
        params={"schedule": schedule, "no_charge": True}
    )  # Защита веб-сайтов «Стандарт» в составе WEB AntiDDoS за 5 Мбит/с

    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize(
    "no_charge,status_code,expected_result,response_place",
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
def test_addTariffNegativeNo_charge(
    admin_host,
    admin_token,
    create_user,
    no_charge,
    status_code,
    expected_result,
    response_place,
):
    user_uuid = create_user(admin_host, admin_token)

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=user_uuid,
        tariff_id="0a0dd6cb-0476-474d-ba25-b81bea45aed8",
    )  # Защита веб-сайтов «Стандарт» в составе WEB AntiDDoS за 5 Мбит/с
    # навешиваем платный
    response = payment.PostSubscribeToTariff(
        params={"schedule": True, "no_charge": no_charge}
    )

    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


def test_addTariffNegativePayment(admin_host, admin_token, create_user):
    user_uuid = create_user(admin_host, admin_token)

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=user_uuid,
        tariff_id="0a0dd6cb-0476-474d-ba25-b81bea45aed8",
    )
    # навешиваем платный c нулем в балансе
    response = payment.PostSubscribeToTariff(
        params={"schedule": False, "no_charge": False}
    )  # Защита веб-сайтов «Стандарт» в составе WEB AntiDDoS за 5 Мбит/с
    assert response.status_code == 400

    response = payment.PostAddWallet(body={"amount": 3600})

    # навешиваем платный c балансом
    response = payment.PostSubscribeToTariff(
        params={"schedule": False, "no_charge": False}
    )  # Защита веб-сайтов «Стандарт» в составе WEB AntiDDoS за 5 Мбит/с
    assert response.status_code == 200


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
def test_addToWalletNegativeWithTokens(
    admin_host, token, admin_user_uuid, status_code, expected_result
):
    payment = Payment(
        admin_host,
        access_token=token,
        user_uuid=admin_user_uuid,
        tariff_id="61e95fcb-3fd0-4689-b754-ef3a6375d6f0",
    )

    # добавляем деньги
    response = payment.PostSubscribeToTariff(
        params={"schedule": False, "no_charge": True}
    )
    assert response.status_code == status_code
    assert response.json()["detail"] == expected_result
