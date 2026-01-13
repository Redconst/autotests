import requests
import pytest
from requests_toolbelt.utils import dump
from api_autotest.api_tests.negative_tests.constants import USER as User
from api_autotest.api_tests.negative_tests.api_requests.resource import Resource
from api_autotest.api_tests.admin_tests.api_requests.payment import Payment
from dotenv import load_dotenv
import os
import random


def test_addToWalletPositive(admin_host, admin_token, admin_user_uuid):
    payment = Payment(
        admin_host, access_token=admin_token["access_token"], user_uuid=admin_user_uuid
    )
    # запрашиваем первичный баланс
    response = payment.GetBalance(params={"user_uuid": admin_user_uuid})
    assert response.status_code == 200
    balance = float(response.json()["balance"])

    cash = random.random(1, 100)
    # добавляем деньги
    response = payment.PostAddWallet(body={"amount": cash})
    assert response.status_code == 200
    assert response.json()["id"] != None
    assert response.json()["status"] == "running"
    assert response.json()["error"] == ""

    # запрашиваем баланс после добавления денег
    response = payment.GetBalance(params={"user_uuid": admin_user_uuid})
    assert response.status_code == 200

    assert float(response.json()["balance"]) - float(cash) == balance


@pytest.mark.parametrize(
    "amount,status_code,expected_result,response_place",
    [
        (0, 400, "", "msg"),
        (-2, 400, "", "msg"),
        ("123", 400, "", "msg"),
        (100.1, 400, "", "msg"),
        (0.1, 400, "", "msg"),
        (True, 400, "", "msg"),
        (None, 400, "", "msg"),
    ],
)
def test_addToWalletNegativeAmount(
    admin_host,
    admin_token,
    admin_user_uuid,
    amount,
    status_code,
    expected_result,
    response_place,
):
    payment = Payment(
        admin_host, access_token=admin_token["access_token"], user_uuid=admin_user_uuid
    )

    # запрашиваем первичный баланс
    response = payment.GetBalance(params={"user_uuid": admin_user_uuid})
    assert response.status_code == 200
    balance = float(response.json()["balance"])

    # добавляем деньги
    response = payment.PostAddWallet(body={"amount": amount})
    assert response.status_code == status_code
    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result

    # запрашиваем баланс после попытки добавления
    response = payment.GetBalance(params={"user_uuid": admin_user_uuid})
    assert response.status_code == 200
    assert float(response.json()["balance"]) == balance


@pytest.mark.parametrize(
    "user_uuid,status_code,expected_result,response_place",
    [
        ("ebf8a2b5-e4ff-4750-9b10-7cd76ff0911d", 400, "", "msg"),  # deleted uuid
        ("123", 400, "", "msg"),
        (100.1, 400, "", "msg"),
        (0.1, 400, "", "msg"),
        (True, 400, "", "msg"),
        (None, 400, "", "msg"),
        ("ac6888e7-6adb-4b29-8dfa-b0776f29727aa", 400, "", "msg"),  # broken uuid
    ],
)
def test_addToWalletNegativeUser_uuid(
    admin_host,
    admin_token,
    user_uuid,
    admin_user_uuid,
    status_code,
    expected_result,
    response_place,
):
    payment = Payment(
        admin_host, access_token=admin_token["access_token"], user_uuid=admin_user_uuid
    )
    # запрашиваем первичный баланс
    response = payment.GetBalance(params={"user_uuid": admin_user_uuid})
    assert response.status_code == 200
    balance = float(response.json()["balance"])

    payment = Payment(
        admin_host, access_token=admin_token["access_token"], user_uuid=user_uuid
    )
    # добавляем деньги
    response = payment.PostAddWallet(body={"amount": 1})
    assert response.status_code == status_code
    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result

    payment = Payment(
        admin_host, access_token=admin_token["access_token"], user_uuid=admin_user_uuid
    )
    # запрашиваем баланс после попытки добавления
    response = payment.GetBalance(params={"user_uuid": admin_user_uuid})
    assert response.status_code == 200
    assert float(response.json()["balance"]) == balance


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
    payment = Payment(admin_host, access_token=token, user_uuid=admin_user_uuid)

    # добавляем деньги
    response = payment.PostAddWallet(body={"amount": 1})
    assert response.status_code == status_code
    assert response.json()["detail"] == expected_result
