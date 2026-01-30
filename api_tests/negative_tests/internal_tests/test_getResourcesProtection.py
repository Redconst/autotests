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
    "order,limit,offset,status_code,expected_result,response_place",
    [
        (
            "",
            10,
            0,
            400,
            "Input should be 'domain', '-domain', 'status', '-status', 'domain_status', '-domain_status', 'name', '-name', 'created_at' or '-created_at'",
            "msg",
        ),
        (
            "sdf",
            10,
            0,
            400,
            "Input should be 'domain', '-domain', 'status', '-status', 'domain_status', '-domain_status', 'name', '-name', 'created_at' or '-created_at'",
            "msg",
        ),
        (None, 10, 0, 400, "", ""),
        (
            9999999,
            10,
            0,
            400,
            "Input should be 'domain', '-domain', 'status', '-status', 'domain_status', '-domain_status', 'name', '-name', 'created_at' or '-created_at'",
            "msg",
        ),
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            10,
            0,
            400,
            "Input should be 'domain', '-domain', 'status', '-status', 'domain_status', '-domain_status', 'name', '-name', 'created_at' or '-created_at'",
            "msg",
        ),
        (
            123.2,
            10,
            0,
            400,
            "Input should be 'domain', '-domain', 'status', '-status', 'domain_status', '-domain_status', 'name', '-name', 'created_at' or '-created_at'",
            "msg",
        ),
        (
            0,
            10,
            0,
            400,
            "Input should be 'domain', '-domain', 'status', '-status', 'domain_status', '-domain_status', 'name', '-name', 'created_at' or '-created_at'",
            "msg",
        ),
        (
            "domain",
            "",
            0,
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (
            "domain",
            "sdf",
            0,
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        ("domain", None, 0, 400, "Input should be a valid integer", "msg"),
        ("domain", 9999999, 0, 400, "Input should be less than or equal to 100", "msg"),
        (
            "domain",
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            0,
            400,
            "Input should be less than or equal to 100",
            "msg",
        ),
        (
            "domain",
            123.2,
            0,
            400,
            "Input should be a valid integer, got a number with a fractional part",
            "msg",
        ),
        ("domain", 0, 0, 400, "Input should be greater than 0", "msg"),
        (
            "domain",
            10,
            "",
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (
            "domain",
            10,
            "sdf",
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        ("domain", 10, None, 400, "Input should be a valid integer", "msg"),
        pytest.param(
            "domain",
            10,
            9999999,
            200,
            "",
            "",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # ?????? поч 200
        (
            "domain",
            10,
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Undefined error occurred.",
            "detail",
        ),
        (
            "domain",
            10,
            123.2,
            400,
            "Input should be a valid integer, got a number with a fractional part",
            "msg",
        ),
        ("domain", 10, 0, 200, "", ""),
    ],
)
def test_GetResourcesNegative(
    host, order, limit, offset, status_code, expected_result, response_place
):
    internal = Internal(host)
    response = internal.PostGetProtections(
        body={"order": [order], "limit": limit, "offset": offset}
    )
    assert response.status_code == status_code, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(status_code)
    )

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize("domain", [None, "s-k-test.ru"])
@pytest.mark.parametrize(
    "status", [["enabled", "disabled"], ["enabled"], ["disabled"]]
)  # почему то нельзя None
@pytest.mark.parametrize(
    "domain_status",
    [
        ["success", "awaited", "invalid"],
        ["success"],
        ["awaited"],
        ["invalid"],
        ["success", "awaited"],
        ["success", "invalid"],
        ["awaited", "invalid"],
    ],
)
@pytest.mark.parametrize(
    "idomain_status",
    [
        ["success", "awaited", "invalid"],
        ["success"],
        ["awaited"],
        ["invalid"],
        ["success", "awaited"],
        ["success", "invalid"],
        ["awaited", "invalid"],
    ],
)
@pytest.mark.parametrize("name", [None, "s-k-test.ru"])
@pytest.mark.parametrize("rname", [None, "s-k-test.ru"])
@pytest.mark.parametrize("user_uuids", ["6bc1b0b0-4377-45ca-976e-434c77ee8f6e"])
def test_GetResourcesPositiveFilters(
    host, domain, status, domain_status, idomain_status, name, rname, user_uuids
):
    internal = Internal(host)
    response = internal.PostGetProtections(
        body={
            "filters": {
                "domain": domain,
                "status": status,
                "domain_status": domain_status,
                "idomain_status": idomain_status,
                "name": name,
                "rname": rname,
                "user_uuids": [user_uuids],
            }
        }
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(200)
    )


@pytest.mark.parametrize(
    "domain,status_code,expected_result,response_place",
    [
        ("", 404, "Not Found", "detail"),
        (
            "sdf",
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (None, 400, "", ""),
        (9999999, 404, "Resource(9999999) is not found.", "detail"),
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Undefined error occurred.",
            "detail",
        ),
        (
            123.2,
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (0, 404, "Resource(0) is not found.", "detail"),
        ([""], 404, "Not Found", "detail"),
        (
            ["sdf"],
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        ([None], 400, "", ""),
        ([9999999], 400, "Resource(9999999) is not found.", "msg"),
        (
            [
                9999999999999999999999999999999999999999999999999999999999999999999999999999999999
            ],
            400,
            "Undefined error occurred.",
            "msg",
        ),
        (
            [123.2],
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        ([0], 400, "Resource(0) is not found.", "msg"),
    ],
)
def test_GetResourcesNegativeDomain(
    host, domain, status_code, expected_result, response_place
):
    internal = Internal(host)
    response = internal.PostGetProtections(body={"filters": {"domain": domain}})
    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize(
    "status,status_code,expected_result,response_place",
    [
        ("", 400, "Input should be a valid list", "msg"),
        ("sdf", 400, "Input should be a valid list", "msg"),
        pytest.param(
            None, 400, "", "", marks=pytest.mark.xfail(reason="expected to fail")
        ),  # 500
        (9999999, 400, "Input should be a valid list", "msg"),
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Input should be a valid list",
            "msg",
        ),
        (123.2, 400, "Input should be a valid list", "msg"),
        (0, 400, "Input should be a valid list", "msg"),
        ([""], 400, "Input should be 'enabled' or 'disabled'", "msg"),
        (["sdf"], 400, "Input should be 'enabled' or 'disabled'", "msg"),
        ([None], 400, "Input should be 'enabled' or 'disabled'", "msg"),
        ([9999999], 400, "Input should be 'enabled' or 'disabled'", "msg"),
        (
            [
                9999999999999999999999999999999999999999999999999999999999999999999999999999999999
            ],
            400,
            "Input should be 'enabled' or 'disabled'",
            "msg",
        ),
        ([123.2], 400, "Input should be 'enabled' or 'disabled'", "msg"),
        ([0], 400, "Input should be 'enabled' or 'disabled'", "msg"),
    ],
)
def test_GetResourcesNegativeDomain(
    host, status, status_code, expected_result, response_place
):
    internal = Internal(host)
    response = internal.PostGetProtections(body={"filters": {"status": status}})
    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize(
    "domain_status,status_code,expected_result,response_place",
    [
        ("", 400, "Input should be a valid list", "msg"),
        ("sdf", 400, "Input should be a valid list", "msg"),
        pytest.param(
            None, 400, "", "", marks=pytest.mark.xfail(reason="expected to fail")
        ),  # 500
        (9999999, 400, "Input should be a valid list", "msg"),
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Input should be a valid list",
            "msg",
        ),
        (123.2, 400, "Input should be a valid list", "msg"),
        (0, 400, "Input should be a valid list", "msg"),
        ([""], 400, "Input should be 'invalid', 'awaited' or 'success'", "msg"),
        (["sdf"], 400, "Input should be 'invalid', 'awaited' or 'success'", "msg"),
        ([None], 400, "Input should be 'invalid', 'awaited' or 'success'", "msg"),
        ([9999999], 400, "Input should be 'invalid', 'awaited' or 'success'", "msg"),
        (
            [
                9999999999999999999999999999999999999999999999999999999999999999999999999999999999
            ],
            400,
            "Input should be 'invalid', 'awaited' or 'success'",
            "msg",
        ),
        ([123.2], 400, "Input should be 'invalid', 'awaited' or 'success'", "msg"),
        ([0], 400, "Input should be 'invalid', 'awaited' or 'success'", "msg"),
    ],
)
def test_GetResourcesNegativeDomain_status(
    host, domain_status, status_code, expected_result, response_place
):
    internal = Internal(host)
    response = internal.PostGetProtections(
        body={"filters": {"domain_status": domain_status}}
    )
    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize(
    "idomain_status,status_code,expected_result,response_place",
    [
        ("", 400, "Input should be a valid list", "msg"),
        ("sdf", 400, "Input should be a valid list", "msg"),
        pytest.param(
            None, 400, "", "", marks=pytest.mark.xfail(reason="expected to fail")
        ),  # 500
        (9999999, 400, "Input should be a valid list", "msg"),
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Input should be a valid list",
            "msg",
        ),
        (123.2, 400, "Input should be a valid list", "msg"),
        (0, 400, "Input should be a valid list", "msg"),
        ([""], 400, "Input should be 'invalid', 'awaited' or 'success'", "msg"),
        (["sdf"], 400, "Input should be 'invalid', 'awaited' or 'success'", "msg"),
        ([None], 400, "Input should be 'invalid', 'awaited' or 'success'", "msg"),
        ([9999999], 400, "Input should be 'invalid', 'awaited' or 'success'", "msg"),
        (
            [
                9999999999999999999999999999999999999999999999999999999999999999999999999999999999
            ],
            400,
            "Input should be 'invalid', 'awaited' or 'success'",
            "msg",
        ),
        ([123.2], 400, "Input should be 'invalid', 'awaited' or 'success'", "msg"),
        ([0], 400, "Input should be 'invalid', 'awaited' or 'success'", "msg"),
    ],
)
def test_GetResourcesNegativeIdomain_status(
    host, idomain_status, status_code, expected_result, response_place
):
    internal = Internal(host)
    response = internal.PostGetProtections(
        body={"filters": {"idomain_status": idomain_status}}
    )
    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize(
    "name,status_code,expected_result,response_place",
    [
        pytest.param(
            "",
            400,
            "Input should be a valid list",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # 500
        pytest.param(
            "sdf",
            400,
            "Input should be a valid list",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # 500
        pytest.param(
            None, 400, "", "", marks=pytest.mark.xfail(reason="expected to fail")
        ),  # 500
        (9999999, 400, "Input should be a valid string", "msg"),
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Input should be a valid string",
            "msg",
        ),
        (123.2, 400, "Input should be a valid string", "msg"),
        (0, 400, "Input should be a valid string", "msg"),
        ([""], 400, "Input should be a valid string", "msg"),
        (["sdf"], 400, "Input should be a valid string", "msg"),
        ([None], 400, "Input should be a valid string", "msg"),
        ([9999999], 400, "Input should be a valid string", "msg"),
        (
            [
                9999999999999999999999999999999999999999999999999999999999999999999999999999999999
            ],
            400,
            "Input should be a valid string",
            "msg",
        ),
        ([123.2], 400, "Input should be a valid string", "msg"),
        ([0], 400, "Input should be a valid string", "msg"),
    ],
)
def test_GetResourcesNegativeName(
    host, name, status_code, expected_result, response_place
):
    internal = Internal(host)
    response = internal.PostGetProtections(body={"filters": {"name": name}})
    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize(
    "rname,status_code,expected_result,response_place",
    [
        pytest.param(
            "",
            400,
            "Input should be a valid list",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # 500
        pytest.param(
            "sdf",
            400,
            "Input should be a valid list",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # 500
        pytest.param(
            None, 400, "", "", marks=pytest.mark.xfail(reason="expected to fail")
        ),  # 500
        (9999999, 400, "Input should be a valid string", "msg"),
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Input should be a valid string",
            "msg",
        ),
        (123.2, 400, "Input should be a valid string", "msg"),
        (0, 400, "Input should be a valid string", "msg"),
        ([""], 400, "Input should be a valid string", "msg"),
        (["sdf"], 400, "Input should be a valid string", "msg"),
        ([None], 400, "Input should be a valid string", "msg"),
        ([9999999], 400, "Input should be a valid string", "msg"),
        (
            [
                9999999999999999999999999999999999999999999999999999999999999999999999999999999999
            ],
            400,
            "Input should be a valid string",
            "msg",
        ),
        ([123.2], 400, "Input should be a valid string", "msg"),
        ([0], 400, "Input should be a valid string", "msg"),
    ],
)
def test_GetResourcesNegativeRname(
    host, rname, status_code, expected_result, response_place
):
    internal = Internal(host)
    response = internal.PostGetProtections(body={"filters": {"rname": rname}})
    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize(
    "user_uuids,status_code,expected_result,response_place",
    [
        ("", 400, "Input should be a valid list", "msg"),
        ("sdf", 400, "Input should be a valid list", "msg"),
        pytest.param(
            None, 400, "", "", marks=pytest.mark.xfail(reason="expected to fail")
        ),  # 500
        (9999999, 400, "Input should be a valid list", "msg"),
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Input should be a valid list",
            "msg",
        ),
        (123.2, 400, "Input should be a valid list", "msg"),
        (0, 400, "Input should be a valid list", "msg"),
        (
            [""],
            400,
            "Input should be a valid UUID, invalid length: expected length 32 for simple format, found 0",
            "msg",
        ),
        (
            ["sdf"],
            400,
            "Input should be a valid UUID, invalid character: expected an optional prefix of `urn:uuid:` followed by [0-9a-fA-F-], found `s` at 1",
            "msg",
        ),
        ([None], 400, "UUID input should be a string, bytes or UUID object", "msg"),
        ([9999999], 400, "UUID input should be a string, bytes or UUID object", "msg"),
        (
            [
                9999999999999999999999999999999999999999999999999999999999999999999999999999999999
            ],
            400,
            "UUID input should be a string, bytes or UUID object",
            "msg",
        ),
        ([123.2], 400, "UUID input should be a string, bytes or UUID object", "msg"),
        ([0], 400, "UUID input should be a string, bytes or UUID object", "msg"),
    ],
)
def test_GetResourcesNegativeUser_uuids(
    host, user_uuids, status_code, expected_result, response_place
):
    internal = Internal(host)
    response = internal.PostGetProtections(body={"filters": {"user_uuids": user_uuids}})
    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
def test_GetResourcesPositive(host, create_resource, common_token):
    resource_id = create_resource

    protection = WebProtection(
        host, common_token["access_token"], resource_id=resource_id
    )
    r = protection.GetProtection()

    internal = Internal(host)
    response = internal.PostGetProtections(
        body={
            "filters": {
                "domain": "string",
                "status": ["enabled"],
                "domain_status": ["invalid"],
                "idomain_status": ["invalid"],
                "name": "string",
                "rname": "string",
                "user_uuids": ["3fa85f64-5717-4562-b3fc-2c963f66afa6"],
                "resource_ids": [0],
            },
            "order": ["domain"],
            "limit": 100,
            "offset": 0,
        }
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(200)
    )

    # данные отличаются
    # assert r.json() in response.json()["items"]
    # total_count и кол-во итемов не совпадают
    # assert response.json()["total_count"] == len(response.json()["items"])
