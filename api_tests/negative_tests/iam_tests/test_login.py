import requests
import pytest
import jwt
from requests_toolbelt.utils import dump
import requests
from negative_tests.constants import USER as User
from negative_tests.constants import COMMON_USER as common_user
from negative_tests.api_requests.resource import Resource
from negative_tests.api_requests.request_main import (
    Requests_main,
)
from bs4 import BeautifulSoup

deleted_user = {
    "login": "9nehpp21px@osxofulk.com",
    "password": "ztcMq2/ru5g2WWXVh}8{",
}  # сюда надо удаленного юзера


@pytest.mark.parametrize(
    "username,password,grant_type,client_id,expected_msg,expected_status",
    [
        (
            User["login"],
            "",
            "password",
            "SolarCloud",
            "Password or code is incorrect, you have",
            400,
        ),  # пустой пароль
        (
            User["login"],
            User["password"] + "1",
            "password",
            "SolarCloud",
            "Password or code is incorrect, you have",
            400,
        ),  # не тот пароль
        (
            "",
            User["login"],
            "password",
            "SolarCloud",
            "The user does not exist",
            400,
        ),  # пустой логин
        (
            "",
            "",
            "password",
            "SolarCloud",
            "The user does not exist",
            400,
        ),  # оба пустые
        (
            User["login"],
            "/.",
            "password",
            "SolarCloud",
            "Password or code is incorrect, you have",
            400,
        ),  # корявый пароль
        (
            User["login"],
            User["password"],
            "",
            "SolarCloud",
            "grant_type:  is not supported in this application",
            400,
        ),  # пустой grant_type
        (
            User["login"],
            User["password"],
            "123",
            "SolarCloud",
            "grant_type: 123 is not supported in this application",
            400,
        ),  # корявый grant_type
        (
            User["login"],
            User["password"],
            "password",
            "123",
            "client_id is invalid.",
            400,
        ),  # корявый client_id
        (
            User["login"],
            User["password"],
            "password",
            "",
            "client_id is invalid.",
            400,
        ),  # пустой client_id
        (
            User["login"],
            User["password"],
            "password",
            "SolarCloud",
            "",
            200,
        ),  # все по кайфу
        (
            deleted_user["login"],
            deleted_user["password"],
            "password",
            "SolarCloud",
            "The user does not exist",
            400,
        ),  # юзер удален
        (
            User["login"],
            User["password"],
            "refresh_token",
            "SolarCloud",
            "grant_type: refresh_token is not supported in this application",
            400,
        ),  # валидный но не тот grant_type
    ],
)
def test_login(
    iam_url, username, password, grant_type, client_id, expected_msg, expected_status
):
    response = requests.post(
        iam_url + "/api/login/oauth/access_token",
        {},
        {
            "grant_type": grant_type,
            "client_id": client_id,
            "username": username,
            "password": password,
        },
    )
    assert response.status_code == expected_status, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 400"
    )

    if expected_status != 200:
        assert response.json()["status"] == "error"
        assert expected_msg in response.json()["msg"]
    elif expected_status == 200:
        token = response.json()["access_token"]
        decoded_header = jwt.get_unverified_header(token)
        assert decoded_header["typ"] == "JWT", (
            "Ошибка в typ токена, пришло - "
            + decoded_header["typ"]
            + "  ожидалось - 'JWT'"
        )
        assert decoded_header["kid"] == "JWT-SolarCloud", (
            "Ошибка в kid токена, пришло - "
            + decoded_header["typ"]
            + "  ожидалось - 'JWT-SolarCloud'"
        )


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
def test_authString(frontend_host, common_token):
    request = Requests_main()
    response = request.Get(
        frontend_host,
        "/auth/sign-in",
        params={
            "accessToken": common_token["access_token"],
            "refreshToken": common_token["refresh_token"],
        },
    )

    # assert response.status_code == response.json()
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(200)
    )

    page = BeautifulSoup(response.content, "html.parser")
    if frontend_host == "https://control-panel.p.rtsl.onl":
        assert page.title.string == "Control Panel", (
            "Ошибка в заголовке страницы, пришло - "
            + page.title.string
            + "  ожидалось - 'Control Panel'"
        )
    else:
        assert page.title.string == "Solar Space", (
            "Ошибка в заголовке страницы, пришло - "
            + page.title.string
            + "  ожидалось - 'Solar Space'"
        )
