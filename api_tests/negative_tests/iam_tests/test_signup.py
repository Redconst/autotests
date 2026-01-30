import requests
import pytest
from requests_toolbelt.utils import dump
import requests
import time
from negative_tests.constants import USER as User


@pytest.mark.parametrize(
    "client_id,email,password,agreement,emailCode,expected_status,expected_result",
    [
        (
            "SolarCloud",
            User["login"],
            "",
            True,
            "260100",
            400,
            "Validate error",
        ),  # пустой пароль
        (
            "SolarCloud",
            User["login"],
            "123",
            True,
            "260100",
            400,
            "Validate error",
        ),  # кривой пароль
        (
            "",
            User["login"],
            User["password"] + "Asaddasd",
            True,
            "260100",
            400,
            "Validate error",
        ),  # пустой client_id
        (
            "Solar",
            User["login"],
            User["password"] + "Asaddasd",
            True,
            "260100",
            400,
            "The application with client_id: Solar does not exist",
        ),  # кривой client_id
        (
            "SolarCloud",
            "",
            User["password"],
            True,
            "260100",
            400,
            "Validate error",
        ),  # пустой логин
        (
            "SolarCloud",
            "вввв.с\\",
            User["password"],
            True,
            "260100",
            400,
            "Validate error",
        ),  # кривой логин
        (
            "SolarCloud",
            User["login"],
            User["password"],
            None,
            "260100",
            400,
            "Validate error",
        ),  # null agreement
        (
            "SolarCloud",
            User["login"],
            User["password"],
            False,
            "260100",
            400,
            "Validate error",
        ),  # false agreement
        # ("SolarCloud",User["login"],User["password"],True,"выа9",400,"expected_result"),#кривой emailCode!!!!
        (
            "SolarCloud",
            User["login"],
            User["password"],
            True,
            "",
            400,
            "Validate error",
        ),  # пустой emailCode
        (
            "SolarCloud",
            "f" + User["login"],
            User["password"] + "Asaddasd",
            True,
            "260100",
            400,
            "The verification code has not been sent yet, or has already been used!",
        ),  # все ок
        (
            "SolarCloud",
            User["login"],
            User["password"] + "Asaddasd",
            True,
            "260100",
            400,
            "The verification code has not been sent yet, or has already been used!",
        ),  # существующий юзер
        (
            "SolarCloud",
            "qasolar+a20@yandex.ru",
            User["password"] + "Asaddasd",
            True,
            "260100",
            400,
            "The verification code has not been sent yet, or has already been used!",
        ),  # существующий юзер в другой организации
    ],
)
def test_signup(
    iam_url,
    client_id,
    email,
    password,
    agreement,
    emailCode,
    expected_status,
    expected_result,
):
    response = requests.post(
        iam_url + "/api/signup",
        {},
        {
            "client_id": client_id,
            "email": email,
            "password": password,
            "agreement": agreement,
            "emailCode": emailCode,
        },
    )
    assert response.status_code == expected_status, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(expected_status)
    )
    # assert response.json() == 0
    assert response.json()["msg"] == expected_result
    time.sleep(1)
