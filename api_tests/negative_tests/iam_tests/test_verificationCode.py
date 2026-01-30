import requests
import pytest
from requests_toolbelt.utils import dump
import requests
from negative_tests.constants import USER as User
import time


@pytest.mark.skip("skip")
@pytest.mark.parametrize(
    "client_id,dest,type,method,captchaId,captchaResult,status_code,expected_result",
    [
        (
            "SolarCloud",
            "1" + User["login"],
            "email",
            "signup",
            "",
            "27957",
            400,
            "Validate error",
        ),  # пустая капча
        (
            "SolarCloud",
            "1" + User["login"],
            "email",
            "signup",
            None,
            "27957",
            400,
            "Validate error",
        ),  # None капча
        (
            "SolarCloud",
            "1" + User["login"],
            "email",
            "signup",
            "выаыв2",
            "27957",
            400,
            "Turing test failed.",
        ),  # кривая капча
        (
            "SolarCloud",
            "1" + User["login"],
            "email",
            "signup",
            "WVZvUfcOGJykowwUZ7D6",
            "",
            400,
            "Validate error",
        ),  # пустой captchaResult
        (
            "SolarCloud",
            "1" + User["login"],
            "email",
            "signup",
            "WVZvUfcOGJykowwUZ7D6",
            None,
            400,
            "Validate error",
        ),  # None captchaResult
        (
            "SolarCloud",
            "1" + User["login"],
            "email",
            "signup",
            "WVZvUfcOGJykowwUZ7D6",
            "2fsпл",
            400,
            "Turing test failed.",
        ),  # кривой captchaResult
        (
            "",
            "1" + User["login"],
            "email",
            "signup",
            "WVZvUfcOGJykowwUZ7D6",
            "27957",
            400,
            "expected_result",
        ),  # пустой client_id??? - приходит html
        (
            None,
            "1" + User["login"],
            "email",
            "signup",
            "WVZvUfcOGJykowwUZ7D6",
            "27957",
            400,
            "expected_result",
        ),  # None client_id??? - приходит html
        (
            "Solar",
            "1" + User["login"],
            "email",
            "signup",
            "WVZvUfcOGJykowwUZ7D6",
            "27957",
            400,
            "expected_result",
        ),  # кривой client_id??? - приходит html
        (
            "SolarCloud",
            User["login"],
            "email",
            "signup",
            "WVZvUfcOGJykowwUZ7D6",
            "27957",
            400,
            "Turing test failed.",
        ),  # уже существующий email(dest)
        (
            "SolarCloud",
            "авыа@d.d",
            "email",
            "signup",
            "WVZvUfcOGJykowwUZ7D6",
            "27957",
            400,
            "Turing test failed.",
        ),  # кривой email(dest)
    ],
)
def test_verificationLong(
    iam_url,
    client_id,
    dest,
    type,
    method,
    captchaId,
    captchaResult,
    status_code,
    expected_result,
):
    response = requests.post(
        iam_url + "/api/send-verification-code",
        {},
        {
            "client_id": client_id,
            "dest": dest,
            "type": type,
            "method": method,
            "captchaId": captchaId,
            "captchaResult": captchaResult,
        },
    )

    assert response.status_code == status_code, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(status_code)
    )
    assert response.json()["msg"] == expected_result
    time.sleep(61)


@pytest.mark.parametrize(
    "client_id,dest,type,method,captchaId,captchaResult,status_code,expected_result",
    [
        (
            "SolarCloud",
            "1" + User["login"],
            "email",
            "signup",
            "WVZvUfcOGJykowwUZ7D6",
            "27957",
            400,
            "Turing test failed.",
        ),  # пожилая капча
        (
            "SolarCloud",
            "",
            "email",
            "signup",
            "WVZvUfcOGJykowwUZ7D6",
            "27957",
            400,
            "Validate error",
        ),  # пустой email(dest)
        (
            "SolarCloud",
            None,
            "email",
            "signup",
            "WVZvUfcOGJykowwUZ7D6",
            "27957",
            400,
            "Validate error",
        ),  # None email(dest)
        (
            "SolarCloud",
            "1" + User["login"],
            "ema",
            "signup",
            "WVZvUfcOGJykowwUZ7D6",
            "27957",
            400,
            "Validate error",
        ),  # кривой type
        (
            "SolarCloud",
            "1" + User["login"],
            "",
            "signup",
            "WVZvUfcOGJykowwUZ7D6",
            "27957",
            400,
            "Validate error",
        ),  # пустой type
        (
            "SolarCloud",
            "1" + User["login"],
            None,
            "signup",
            "WVZvUfcOGJykowwUZ7D6",
            "27957",
            400,
            "Validate error",
        ),  # None type
        (
            "SolarCloud",
            "1" + User["login"],
            "email",
            "",
            "WVZvUfcOGJykowwUZ7D6",
            "27957",
            400,
            "Validate error",
        ),  # пустой method
        (
            "SolarCloud",
            "1" + User["login"],
            "email",
            None,
            "WVZvUfcOGJykowwUZ7D6",
            "27957",
            400,
            "Validate error",
        ),  # None method
        (
            "SolarCloud",
            "1" + User["login"],
            "email",
            "sign",
            "WVZvUfcOGJykowwUZ7D6",
            "27957",
            400,
            "Validate error",
        ),  # кривой method
    ],
)
def test_verification(
    iam_url,
    client_id,
    dest,
    type,
    method,
    captchaId,
    captchaResult,
    status_code,
    expected_result,
):
    response = requests.post(
        iam_url + "/api/send-verification-code",
        {},
        {
            "client_id": client_id,
            "dest": dest,
            "type": type,
            "method": method,
            "captchaId": captchaId,
            "captchaResult": captchaResult,
        },
    )

    assert response.status_code == status_code, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(status_code)
    )
    assert response.json()["msg"] == expected_result
    time.sleep(4)
