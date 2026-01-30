import requests
import pytest
from requests_toolbelt.utils import dump
import requests
from negative_tests.constants import COMMON_USER as common_user
from negative_tests.api_requests.resource import Resource
from negative_tests.api_requests.web_protection import (
    WebProtection,
)
from negative_tests.api_requests.usefull_methods import (
    Usefull_methods,
)
from negative_tests.api_requests.internal import Internal
from negative_tests.constants import (
    STABLE_RES_ID as stable_res_id,
)
from negative_tests.constants import (
    STABLE_DOM_ID as stable_dom_id,
)


@pytest.mark.parametrize(
    "vhost_id,status_code,expected_result,response_place",
    [
        ("", 400, "Input should be a valid list", "msg"),
        ("sdf", 400, "Input should be a valid list", "msg"),
        (None, 400, "Input should be a valid list", "msg"),
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Input should be a valid list",
            "msg",
        ),
        (123.2, 400, "Input should be a valid list", "msg"),
        (
            [""],
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (
            ["sdf"],
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        ([None], 400, "Input should be a valid integer", "msg"),
        ([9999999], 400, "Input should be a valid integer", "msg"),  # 200
        (
            [
                9999999999999999999999999999999999999999999999999999999999999999999999999999999999
            ],
            400,
            "Undefined error occurred.",
            "detail",
        ),
        (
            [123.2],
            400,
            "Input should be a valid integer, got a number with a fractional part",
            "msg",
        ),
        ([0], 400, "Input should be a valid datetime", "msg"),  # 200
    ],
)
def test_PostGetVhostCustomNegativeVhost_id(
    host, vhost_id, status_code, expected_result, response_place
):
    internal = Internal(host)
    response = internal.PostGetVhostCustom(
        body={"vhost_id": vhost_id, "config": "string"}
    )
    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize(
    "config,status_code,expected_result,response_place",
    [
        ("", 400, "Input should be a valid list", "msg"),
        ("sdf", 400, "Input should be a valid list", "msg"),
        (None, 400, "Input should be a valid list", "msg"),
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Input should be a valid list",
            "msg",
        ),
        (123.2, 400, "Input should be a valid list", "msg"),
        (
            [""],
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (
            ["sdf"],
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        ([None], 400, "Input should be a valid integer", "msg"),
        ([9999999], 400, "Input should be a valid integer", "msg"),  # 200
        (
            [
                9999999999999999999999999999999999999999999999999999999999999999999999999999999999
            ],
            400,
            "Undefined error occurred.",
            "detail",
        ),
        (
            [123.2],
            400,
            "Input should be a valid integer, got a number with a fractional part",
            "msg",
        ),
        ([0], 400, "Input should be a valid datetime", "msg"),  # 200
    ],
)
def test_PostGetVhostCustomNegativeConfig(
    host, config, status_code, expected_result, response_place
):
    internal = Internal(host)
    response = internal.PostGetVhostCustom(body={"vhost_id": 0, "config": config})
    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize(
    "vhost_id,status_code,expected_result,response_place",
    [
        ("", 400, "Input should be a valid list", "msg"),
        ("sdf", 400, "Input should be a valid list", "msg"),
        (None, 400, "Input should be a valid list", "msg"),
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Input should be a valid list",
            "msg",
        ),
        (123.2, 400, "Input should be a valid list", "msg"),
        (
            [""],
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (
            ["sdf"],
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        ([None], 400, "Input should be a valid integer", "msg"),
        ([9999999], 400, "Input should be a valid integer", "msg"),  # 200
        (
            [
                9999999999999999999999999999999999999999999999999999999999999999999999999999999999
            ],
            400,
            "Undefined error occurred.",
            "detail",
        ),
        (
            [123.2],
            400,
            "Input should be a valid integer, got a number with a fractional part",
            "msg",
        ),
        ([0], 400, "Input should be a valid datetime", "msg"),  # 200
    ],
)
def test_getVhostCustomVhost_id(
    host, vhost_id, status_code, expected_result, response_place
):
    internal = Internal(host)
    response = internal.GetVhostCustom(
        vhost_id=vhost_id,
    )
    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
def test_getVhostCustom(host, common_token):
    # создали ресурс и получили id его домена
    user = Usefull_methods(host, common_token["access_token"])
    resource_id = user.Create_user()

    resource = Resource(host, common_token["access_token"], resource_id=resource_id)
    response = resource.GetResource()
    domain_id = response.json()["domains"][0]["id"]

    # чекаем свежесозданный домен
    internal = Internal(host)
    response = internal.GetVhostMap(params={"vhost": "костян6.spaceqa.space"})
    assert response.status_code == 200
    assert response.json()["костян6.spaceqa.space"] == domain_id

    # чекаем 2 домена
    response = internal.GetVhostMap(
        params={"vhost": "костян6.spaceqa.space", "vhost": "www.anti-malware.ru"}
    )
    assert response.status_code == 200
    assert response.json()["костян6.spaceqa.space"] == domain_id
    assert response.json()["www.anti-malware.ru"] == 1763

    # чекаем свежесозданный домен и невалидный
    response = internal.GetVhostMap(
        params={"vhost": "костян6.spaceqa.space", "vhost": "sdfsd"}
    )
    assert response.status_code == 200
    assert response.json() == {"костян6.spaceqa.space": domain_id}

    # закидываем конфиг на домен
    response = internal.PostGetVhostCustom(
        body={"vhost_id": domain_id, "config": "string"}
    )
    assert response.status_code == 204

    # чекаем конфиг
    response = internal.GetVhostCustom(vhost_id=domain_id)
    assert response.status_code == 200
    assert response == "string"

    # удаляем конфиг
    response = internal.PostGetVhostCustom(body={"vhost_id": domain_id, "config": ""})
    assert response.status_code == 204

    # удаляем ресурс
    resource = Resource(host, common_token["access_token"], resource_id=resource_id)
    response = resource.DeleteResource()
