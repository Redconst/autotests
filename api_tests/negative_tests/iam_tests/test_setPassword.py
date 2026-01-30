import requests
import pytest
from requests_toolbelt.utils import dump
import requests
from negative_tests.constants import USER as User
import time


def auth(bearer_token):
    return {"Authorization": f"Bearer {bearer_token}", "Cache-Control": "no-store"}


@pytest.mark.parametrize("side_token", [User], indirect=True)
@pytest.mark.parametrize(
    "oldPassword,newPassword,status_code,expected_result",
    [
        (User["password"], User["password"], 200, ""),  # меняем на текущий пароль
        (
            User["password"] + "1",
            User["password"],
            400,
            "Password or code is incorrect, you have 4 remaining chances",
        ),  # неправильный old password
        (User["password"], User["password"] + "1", 200, ""),  # меняем на новый пароль
        (
            "2/2",
            User["password"],
            400,
            "Password or code is incorrect, you have 4 remaining chances",
        ),  # кривой oldPassword
        (
            "",
            User["password"],
            400,
            "Password or code is incorrect, you have 4 remaining chances",
        ),  # пустой oldPassword
        (
            None,
            User["password"],
            400,
            "Password or code is incorrect, you have 4 remaining chances",
        ),  # None oldPassword
        (
            User["password"],
            "2.2",
            400,
            "The password does not meet the required criteria",
        ),  # кривой newPassword
        (
            User["password"],
            "",
            400,
            "The password does not meet the required criteria",
        ),  # пустой newPassword
        (
            User["password"],
            None,
            400,
            "The password does not meet the required criteria",
        ),  # пустой newPassword
    ],
)
def test_changePassword(
    iam_url, side_token, oldPassword, newPassword, status_code, expected_result
):
    response = requests.post(
        iam_url + "/api/set-password",
        {},
        {"oldPassword": oldPassword, "newPassword": newPassword},
        headers=auth(side_token["access_token"]),
    )
    assert response.status_code == status_code
    if status_code == 200:
        assert response.json()["status"] == "ok"
    elif status_code == 400:
        assert response.json()["msg"] == expected_result

    time.sleep(1)

    response = requests.post(
        iam_url + "/api/set-password",
        {},
        {"oldPassword": newPassword, "newPassword": User["password"]},
        headers=auth(side_token["access_token"]),
    )

    time.sleep(1)


@pytest.mark.parametrize(
    "email,newPassword,code,status_code,expected_result",
    [
        (
            User["login"],
            User["password"],
            "sdasd",
            400,
            "The verification code has not been sent yet, or has already been used!",
        ),  # меняем на текущий пароль
        (
            "fds@",
            User["password"],
            "sdasd",
            400,
            "The user: fds@ doesn't exist",
        ),  # кривой логин
        (
            "",
            User["password"],
            "sdasd",
            400,
            "The user:  doesn't exist",
        ),  # пустой логин
        (
            None,
            User["password"],
            "sdasd",
            400,
            "The user:  doesn't exist",
        ),  # пустой логин
        (
            User["login"],
            "12",
            "sdasd",
            400,
            "The verification code has not been sent yet, or has already been used!",
        ),  # кривой пароль
        (
            User["login"],
            "",
            "sdasd",
            400,
            "The verification code has not been sent yet, or has already been used!",
        ),  # пустой пароль
        (
            User["login"],
            None,
            "sdasd",
            400,
            "The verification code has not been sent yet, or has already been used!",
        ),  # меняем на текущий пароль
    ],
)
def test_forgotPassword(
    iam_url, email, newPassword, code, status_code, expected_result
):
    response = requests.post(
        iam_url + "/api/set-password",
        {},
        {"email": email, "newPassword": newPassword, "code": code},
    )
    assert response.status_code == status_code
    assert response.json()["msg"] == expected_result

    time.sleep(1)


@pytest.mark.parametrize(
    "token,status_code,expected_result",
    [
        ("dfssdf", 400, "Error while finding access token in database."),  # не токен
        (
            "",
            400,
            "The verification code has not been sent yet, or has already been used!",
        ),  # пустой токен
        (
            "eyJhbGciOiJSUzI1NiIsImtpZCI6IkpXVC1Tb2xhckNsb3VkIiwidHlwIjoiSldUIn0.eyJhdWQiOlsiU29sYXJDbG91ZCJdLCJlbWFpbCI6InRlc3QtdXNlckBleGFtcGxlLmNvbSIsImV4cCI6MTczNDU5ODU2MCwiZmlyc3ROYW1lIjoiIiwiaWF0IjoxNzM0NTk3NjYwLCJpZCI6IjZiYzFiMGIwLTQzNzctNDVjYS05NzZlLTQzNGM3N2VlOGY2ZSIsImlzQWRtaW4iOmZhbHNlLCJpc0RlbGV0ZWQiOmZhbHNlLCJpc1VzZXJUeXBlQWNjZXB0ZWQiOnRydWUsImlzcyI6Imh0dHBzOi8vaWFtLnAucnRzbC5vbmwiLCJqdGkiOiJhZG1pbi8wYjNmOGFkNy02OWI0LTQ5OTUtYmVlZS0zZWQzMDcxNTNkMmIiLCJsYXN0TmFtZSI6IiIsIm5iZiI6MTczNDU5NzY2MCwibm9uY2UiOiIiLCJzY29wZSI6IiIsInNlcnZpY2VzIjp7IkFudGlERG9TIjp7ImlzRGlzYWJsZWQiOmZhbHNlfSwiQm90U2hpZWxkIjp7ImlzRGlzYWJsZWQiOmZhbHNlfSwiV0FGIjp7ImlzRGlzYWJsZWQiOmZhbHNlfX0sInN1YiI6IjZiYzFiMGIwLTQzNzctNDVjYS05NzZlLTQzNGM3N2VlOGY2ZSIsInRhZyI6IiIsInRva2VuVHlwZSI6ImFjY2Vzcy10b2tlbiIsInVzZXJUeXBlIjoiaW5kaXZpZHVhbCJ9.LeQEreLfEwJF8Iu8fDmoRyMvK74GpuYYLdP8yhVJBAMUEBV1TxiSSDJpUbCDcu5rQF-MT7A8cuOdaaJR6ibfbqIaO8GhSgc-TiKWtr5qJEdT6dEGhu1iclb1uu9MU5Fr0GUT4Hk8rZxPY5IRK33LjbUNKRRzHsjgikJL436S7PqtPOFoYoVnXePS0zz1kKga-ALt7hCot6dJmdLpUrtxGnC1RG3KgHJGYXE6zZmrv4tYCBNSfM8B4wIXfBFgPqHEsuRiMMMwhwhCw7MliT0ywkdMeombAWP_ogYutqtZLg9mpRcr8EGZdTAieV4GBQZrpDZNXGCHxtbFM2wD9WP1sQ",
            400,
            "Error while finding access token in database.",
        ),  # протухший токен
        (
            "eyJhbGciOiJSUzI1NiIsImtpZCI6IkpXVC1Tb2xhckNsb3VkIiwidHlwIjoiSldUIn0.eyJhdWQiOlsiU29sYXJDbG91ZCJdLCJlbWFpbCI6InFhZG1pbkBleGFtcGxlLmNvbSIsImV4cCI6MTczODE2MTAyNCwiZmlyc3ROYW1lIjoiIiwiaWF0IjoxNzM4MTYwMTI0LCJpZCI6Ijg0M2I1ZDVhLWJiM2UtNDQ1Yy05ZTFiLTNhNDc4OWNjZDNlZSIsImlzQWRtaW4iOnRydWUsImlzRGVsZXRlZCI6ZmFsc2UsImlzVXNlclR5cGVBY2NlcHRlZCI6ZmFsc2UsImlzcyI6Imh0dHBzOi8vaWFtLnNvbGFyc3BhY2UucHJvIiwianRpIjoiYWRtaW4vZjM5Y2QyNzAtNGE1Zi00MmYzLWJjYjAtOTYxNjMyOGI5NTYxIiwibGFzdE5hbWUiOiIiLCJuYmYiOjE3MzgxNjAxMjQsIm5vbmNlIjoiIiwic2NvcGUiOiIiLCJzZXJ2aWNlcyI6e30sInN1YiI6Ijg0M2I1ZDVhLWJiM2UtNDQ1Yy05ZTFiLTNhNDc4OWNjZDNlZSIsInRhZyI6InN0YWZmIiwidG9rZW5UeXBlIjoiYWNjZXNzLXRva2VuIiwidXNlclR5cGUiOiIifQ.ZlGKmpNLN72cip8dFBLStvnHW5NuZ7KUu7xGUPxZgHo73T7Ykia3lEGOCjfWytsTcR6Ups2uJkaXehZVZbPWdLh4Ws4sgiq3DxmhKsqadSRqbH5O-Q-hB9-zQJHZEnUNAF2sGd1r1JdtiRRbdSWhcou72U814w3NavUBM8mYdFROV_6b4JmAcF3YEzIOud8CbTjHfgGb7_X06pcxHfvlx2Jto15vGXf2qquaECg2arxqdN-umkGfoX8jLH6OGf9Ylu2iBN_UZxyPJ9Y9GcMF9KOo413KE9bQOfCeBkeYIUImCYvzmxcZYgVdTHI7qfxf_nJA2o4_xmvuZM-VF4OhZg",
            400,
            "Error while finding access token in database.",
        ),  # админский токен
    ],
)
def test_changePasswordWithTokens(iam_url, token, status_code, expected_result):
    response = requests.post(
        iam_url + "/api/set-password",
        {},
        {"email": User["login"], "newPassword": User["password"], "code": "dfdf"},
        headers=auth(token),
    )
    assert response.status_code == status_code
    assert response.json()["msg"] == expected_result

    time.sleep(1)
