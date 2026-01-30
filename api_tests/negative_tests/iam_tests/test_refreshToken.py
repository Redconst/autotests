import requests
import pytest
import jwt
from requests_toolbelt.utils import dump
import requests
from negative_tests.constants import USER as User


def auth(bearer_token):
    return {"Authorization": f"Bearer {bearer_token}", "Cache-Control": "no-store"}


@pytest.mark.parametrize("common_token", [User], indirect=True)
@pytest.mark.parametrize(
    "grant_type,client_id,status_code,error_description",
    [
        (
            "",
            "SolarCloud",
            400,
            "grant_type should be refresh_token",
        ),  # пустой grant_type
        (
            "123",
            "SolarCloud",
            400,
            "grant_type should be refresh_token",
        ),  # кривой grant_type
        (
            "password",
            "SolarCloud",
            400,
            "grant_type should be refresh_token",
        ),  # другой валидный grant_type
        ("refresh_token", "", 401, "client_id is invalid"),  # пустой client_id
        ("refresh_token", "123", 401, "client_id is invalid"),  # кривой client_id
        ("refresh_token", "SolarCloud", 200, ""),  # все по кайфу
    ],
)
def test_refreshToken(
    iam_url, common_token, grant_type, client_id, status_code, error_description
):
    response = requests.post(
        iam_url + "/api/login/oauth/refresh_token",
        {},
        {
            "grant_type": grant_type,
            "client_id": client_id,
            "refresh_token": common_token["refresh_token"],
        },
    )
    assert response.status_code == status_code, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(status_code)
    )
    if status_code != 200:
        assert response.json()["error_description"] == error_description
    elif status_code == 200:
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
        token = response.json()["refresh_token"]
        decoded_header = jwt.get_unverified_header(token)
        assert decoded_header["typ"] == "JWT", (
            "Ошибка в typ токена, пришло - "
            + decoded_header["typ"]
            + "  ожидалось - 'JWT'"
        )
        # assert decoded_header["kid"] =='JWT-SolarCloud', "Ошибка в kid токена, пришло - " + decoded_header["typ"] + "  ожидалось - 'JWT-SolarCloud'"


@pytest.mark.parametrize(
    "token",
    [
        ("123"),  # не токен
        (""),  # пустой токен
        # старый рефреш
        (
            "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJhdWQiOlsiU29sYXJDbG91ZCJdLCJlbWFpbCI6InRlc3QtdXNlckBleGFtcGxlLmNvbSIsImV4cCI6MTczODA1NzE3NywiZmlyc3ROYW1lIjoiIiwiaWF0IjoxNzM3NDUyMzc3LCJpZCI6IjZiYzFiMGIwLTQzNzctNDVjYS05NzZlLTQzNGM3N2VlOGY2ZSIsImlzQWRtaW4iOmZhbHNlLCJpc0RlbGV0ZWQiOmZhbHNlLCJpc1VzZXJUeXBlQWNjZXB0ZWQiOnRydWUsImlzcyI6Imh0dHBzOi8vaWFtLnAucnRzbC5vbmwiLCJqdGkiOiJhZG1pbi83ZTRlODU4Yi00ZjZhLTQ2NGUtOThlOS02NzE3ZDI0MjkxOTEiLCJsYXN0TmFtZSI6IiIsIm5iZiI6MTczNzQ1MjM3Nywibm9uY2UiOiIiLCJzY29wZSI6IiIsInNlcnZpY2VzIjp7IkFudGlERG9TIjp7ImlzRGlzYWJsZWQiOmZhbHNlfSwiQm90U2hpZWxkIjp7ImlzRGlzYWJsZWQiOmZhbHNlfSwiV0FGIjp7ImlzRGlzYWJsZWQiOmZhbHNlfX0sInN1YiI6IjZiYzFiMGIwLTQzNzctNDVjYS05NzZlLTQzNGM3N2VlOGY2ZSIsInRhZyI6IiIsInRva2VuVHlwZSI6InJlZnJlc2gtdG9rZW4iLCJ1c2VyVHlwZSI6ImluZGl2aWR1YWwifQ.YT_tFFp-XBYszXy0ivypyWQ1_R52jIlP1MZqrOBp7-t6qi1c-jGAxsptuiBvyzPwp7nXFgwtGcDS_Wfj5Y-5t4UjUP1B4cr_UrTjRxwmzVFHQ9fHE-PO2m5-wLRZhQLaJ63d6wWlZC1Sl81fIbuur7dDpG0x00a81B0kddv29q9ZLsNbkWn41EHZG24qiVDGWnSi7rXvDNXY4n6lNXXjDIPCessOrVQAo14Y_qbo_e877m7ku9Js3OnMJFREuBfutdeNRfvUxi_GORprTf4StR5ljQ26u-LgMelFOk4sXMfyNxwA3vG2_D0Wa7din3xEIhDEkGp5w837gmm1odvkyg"
        ),
        # ломаный рефреш
        (
            "OlsiU29sYXJDbG91ZCJdLCJlbWFpbCI6InRlc3QtdXNlckBleGFtcGxlLmNvbSIsImV4cCI6MTczODA1NzE3NywiZmlyc3ROYW1lIjoiIiwiaWF0IjoxNzM3NDUyMzc3LCJpZCI6IjZiYzFiMGIwLTQzNzctNDVjYS05NzZlLTQzNGM3N2VlOGY2ZSIsImlzQWRtaW4iOmZhbHNlLCJpc0RlbGV0ZWQiOmZhbHNlLCJpc1VzZXJUeXBlQWNjZXB0ZWQiOnRydWUsImlzcyI6Imh0dHBzOi8vaWFtLnAucnRzbC5vbmwiLCJqdGkiOiJhZG1pbi83ZTRlODU4Yi00ZjZhLTQ2NGUtOThlOS02NzE3ZDI0MjkxOTEiLCJsYXN0TmFtZSI6IiIsIm5iZiI6MTczNzQ1MjM3Nywibm9uY2UiOiIiLCJzY29wZSI6IiIsInNlcnZpY2VzIjp7IkFudGlERG9TIjp7ImlzRGlzYWJsZWQiOmZhbHNlfSwiQm90U2hpZWxkIjp7ImlzRGlzYWJsZWQiOmZhbHNlfSwiV0FGIjp7ImlzRGlzYWJsZWQiOmZhbHNlfX0sInN1YiI6IjZiYzFiMGIwLTQzNzctNDVjYS05NzZlLTQzNGM3N2VlOGY2ZSIsInRhZyI6IiIsInRva2VuVHlwZSI6InJlZnJlc2gtdG9rZW4iLCJ1c2VyVHlwZSI6ImluZGl2aWR1YWwifQ.YT_tFFp-XBYszXy0ivypyWQ1_R52jIlP1MZqrOBp7-t6qi1c-jGAxsptuiBvyzPwp7nXFgwtGcDS_Wfj5Y-5t4UjUP1B4cr_UrTjRxwmzVFHQ9fHE-PO2m5-wLRZhQLaJ63d6wWlZC1Sl81fIbuur7dDpG0x00a81B0kddv29q9ZLsNbkWn41EHZG24qiVDGWnSi7rXvDNXY4n6lNXXjDIPCessOrVQAo14Y_qbo_e877m7ku9Js3OnMJFREuBfutdeNRfvUxi_GORprTf4StR5ljQ26u-LgMelFOk4sXMfyNxwA3vG2_D0Wa7din3xEIhDEkGp5w837gmm1odvkyg"
        ),
    ],
)
def test_refreshTokenWithTokens(iam_url, token):
    response = requests.post(
        iam_url + "/api/login/oauth/refresh_token",
        {},
        {
            "grant_type": "refresh_token",
            "client_id": "SolarCloud",
            "refresh_token": token,
        },
    )
    assert response.status_code == 400, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 400"
    )
    assert (
        response.json()["error_description"]
        == "refresh token is invalid, expired or revoked"
    )
