import requests
import pytest
from requests_toolbelt.utils import dump
import requests
from negative_tests.constants import USER as User


@pytest.mark.parametrize(
    "clientId,status_code,expected_result",
    [
        (
            "",
            400,
            'Translate error: the error text doesn\'t contain ":", errorText = clientId or applicationId is.',
        ),  # пустой client_id
        ("Solar", 400, "clientId is invalid."),  # кривой client_id
        (
            None,
            400,
            'Translate error: the error text doesn\'t contain ":", errorText = clientId or applicationId is.',
        ),  # None client_id
        ("SolarCloud", 200, ""),  # нормальный client_id
    ],
)
def test_captcha(iam_url, clientId, status_code, expected_result):
    response = requests.get(iam_url + "/api/get-captcha", params={"clientId": clientId})

    assert response.status_code == status_code, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(status_code)
    )
    if status_code == 400:
        assert response.json()["msg"] == expected_result
    elif status_code == 200:
        assert response.json()["status"] == "ok"
        assert response.json()["data"]["captchaImage"] != None
        assert response.json()["data"]["captchaId"] != None
        assert response.json()["data"]["captchaImage"] != ""
        assert response.json()["data"]["captchaId"] != ""
