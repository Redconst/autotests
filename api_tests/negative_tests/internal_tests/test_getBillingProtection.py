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
    "group_by,status_code,expected_result,response_place",
    [
        pytest.param(
            "",
            400,
            "Not Found",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # 200 - багло
        ("sdf", 400, "Input should be 'all', 'user' or 'all'", "msg"),
        (None, 400, "Input should be 'all', 'user' or 'all'", "msg"),
        (9999999, 400, "Input should be 'all', 'user' or 'all'", "msg"),
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Input should be 'all', 'user' or 'all'",
            "msg",
        ),
        (123.2, 400, "Input should be 'all', 'user' or 'all'", "msg"),
        (0, 400, "Input should be 'all', 'user' or 'all'", "msg"),
        ([""], 400, "Input should be 'all', 'user' or 'all'", "msg"),
        (["all"], 400, "Input should be 'all', 'user' or 'all'", "msg"),
        ([None], 400, "", ""),
        ([9999999], 400, "Input should be 'all', 'user' or 'all'", "msg"),
        (
            [
                9999999999999999999999999999999999999999999999999999999999999999999999999999999999
            ],
            400,
            "Input should be 'all', 'user' or 'all'",
            "msg",
        ),
        ([123.2], 400, "Input should be 'all', 'user' or 'all'", "msg"),
        ([0], 400, "Input should be 'all', 'user' or 'all'", "msg"),
    ],
)
def test_GetBillingNegativeGroup_by(
    host, group_by, status_code, expected_result, response_place
):
    internal = Internal(host)
    response = internal.PostGetBilling(
        body={
            "group_by": group_by,
            "metrics": ["bandwidth_95ptl"],
            "date_start": "2024-12-03T14:21:37.746Z",
            "date_end": "2025-01-03T14:21:37.746Z",
            "user_uuids": ["3fa85f64-5717-4562-b3fc-2c963f66afa6"],
        }
    )
    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize(
    "metrics,status_code,expected_result,response_place",
    [
        ("", 400, "Not Found", "msg"),
        ("sdf", 400, "Input should be 'all', 'user' or 'all'", "msg"),
        (None, 400, "", "msg"),
        (9999999, 400, "Input should be 'all', 'user' or 'all'", "msg"),
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Input should be 'all', 'user' or 'all'",
            "msg",
        ),
        (123.2, 400, "Input should be 'all', 'user' or 'all'", "msg"),
        (0, 400, "Input should be 'all', 'user' or 'all'", "msg"),
        ([""], 400, "Input should be 'all', 'user' or 'all'", "msg"),
        (["all"], 400, "Input should be 'all', 'user' or 'all'", "msg"),
        ([None], 400, "", "msg"),
        ([9999999], 400, "Input should be 'all', 'user' or 'all'", "msg"),
        (
            [
                9999999999999999999999999999999999999999999999999999999999999999999999999999999999
            ],
            400,
            "Input should be 'all', 'user' or 'all'",
            "msg",
        ),
        ([123.2], 400, "Input should be 'all', 'user' or 'all'", "msg"),
        ([0], 400, "Input should be 'all', 'user' or 'all'", "msg"),
    ],
)
def test_GetBillingNegativeMetrics(
    host, metrics, status_code, expected_result, response_place
):
    internal = Internal(host)
    response = internal.PostGetBilling(
        body={
            "group_by": "all",
            "metrics": metrics,
            "date_start": "2024-12-03T14:21:37.746Z",
            "date_end": "2025-01-03T14:21:37.746Z",
            "user_uuids": ["3fa85f64-5717-4562-b3fc-2c963f66afa6"],
        }
    )
    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize(
    "date_start,status_code,expected_result,response_place",
    [
        (
            "",
            400,
            "Input should be a valid datetime or date, input is too short",
            "msg",
        ),
        (
            "sdf",
            400,
            "Input should be a valid datetime or date, input is too short",
            "msg",
        ),
        (None, 400, "Input should be a valid datetime", "msg"),
        pytest.param(
            9999999,
            400,
            "Input should be a valid list",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # 200
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Input should be a valid datetime, dates after 9999 are not supported as unix timestamps",
            "msg",
        ),
        pytest.param(
            123.2,
            400,
            "Input should be a valid list",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # 200
        pytest.param(
            0,
            400,
            "Input should be a valid list",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # 200
        ([""], 400, "Input should be a valid datetime", "msg"),
        (["sdf"], 400, "Input should be a valid datetime", "msg"),
        ([None], 400, "Input should be a valid datetime", "msg"),
        ([9999999], 400, "Input should be a valid datetime", "msg"),
        (
            [
                9999999999999999999999999999999999999999999999999999999999999999999999999999999999
            ],
            400,
            "Input should be a valid datetime",
            "msg",
        ),
        ([123.2], 400, "Input should be a valid datetime", "msg"),
        ([0], 400, "Input should be a valid datetime", "msg"),
    ],
)
def test_GetBillingNegativeDate_start(
    host, date_start, status_code, expected_result, response_place
):
    internal = Internal(host)
    response = internal.PostGetBilling(
        body={
            "group_by": "all",
            "metrics": ["rps"],
            "date_start": date_start,
            "date_end": "2025-01-03T14:21:37.746Z",
            "user_uuids": ["3fa85f64-5717-4562-b3fc-2c963f66afa6"],
        }
    )
    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize(
    "date_end,status_code,expected_result,response_place",
    [
        (
            "",
            400,
            "Input should be a valid datetime or date, input is too short",
            "msg",
        ),
        (
            "sdf",
            400,
            "Input should be a valid datetime or date, input is too short",
            "msg",
        ),
        (None, 400, "Input should be a valid datetime", "msg"),
        pytest.param(
            9999999,
            400,
            "Input should be a valid list",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # 200
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Input should be a valid datetime, dates after 9999 are not supported as unix timestamps",
            "msg",
        ),
        pytest.param(
            123.2,
            400,
            "Input should be a valid list",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # 200
        pytest.param(
            0,
            400,
            "Input should be a valid list",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # 200
        ([""], 400, "Input should be a valid datetime", "msg"),
        (["sdf"], 400, "Input should be a valid datetime", "msg"),
        ([None], 400, "Input should be a valid datetime", "msg"),
        ([9999999], 400, "Input should be a valid datetime", "msg"),
        (
            [
                9999999999999999999999999999999999999999999999999999999999999999999999999999999999
            ],
            400,
            "Input should be a valid datetime",
            "msg",
        ),
        ([123.2], 400, "Input should be a valid datetime", "msg"),
        ([0], 400, "Input should be a valid datetime", "msg"),
    ],
)
def test_GetBillingNegativeDate_end(
    host, date_end, status_code, expected_result, response_place
):
    internal = Internal(host)
    response = internal.PostGetBilling(
        body={
            "group_by": "all",
            "metrics": ["rps"],
            "date_start": "2024-12-03T14:21:37.746Z",
            "date_end": date_end,
            "user_uuids": ["3fa85f64-5717-4562-b3fc-2c963f66afa6"],
        }
    )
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
        (None, 400, "Input should be a valid list", "msg"),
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
def test_GetBillingNegativeMetrics(
    host, user_uuids, status_code, expected_result, response_place
):
    internal = Internal(host)
    response = internal.PostGetBilling(
        body={
            "group_by": "all",
            "metrics": ["rps"],
            "date_start": "2024-12-03T14:21:37.746Z",
            "date_end": "2025-01-03T14:21:37.746Z",
            "user_uuids": user_uuids,
        }
    )
    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize("group_by", ["all", "user"])
@pytest.mark.parametrize("metrics", ["bandwidth_95ptl", "rps"])
@pytest.mark.parametrize("date_start", ["2024-12-03T14:21:37.746Z"])
@pytest.mark.parametrize("date_end", ["2025-01-03T14:21:37.746Z"])
@pytest.mark.parametrize("user_uuids", ["6bc1b0b0-4377-45ca-976e-434c77ee8f6e"])
def test_GetBillingPositiveFilters(
    host, group_by, metrics, date_start, date_end, user_uuids
):
    internal = Internal(host)
    response = internal.PostGetBilling(
        body={
            "group_by": group_by,
            "metrics": [metrics],
            "date_start": date_start,
            "date_end": date_end,
            "user_uuids": [user_uuids],
        }
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(200)
    )
